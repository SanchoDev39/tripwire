import json
import subprocess
from pathlib import Path
from openai import OpenAI

client = OpenAI(base_url="http://localhost:1234/v1", api_key="lm-studio")
MAX_STEPS = 15 # safety limit: an agent must never loop forever

SYSTEM = """You are a coding agent working in a project folder.
Use the tools to explore the files, fix the bug, and run the test.
When the test pass, call finish with a short summary of what you did."""

# The menu of tools we offer the model (JSON Schema format)
TOOLS = [
    {"type": "function", "function": {
        "name": "list_files",
        "description": "List the files in the project folder.",
        "parameters": {"type": "object", "properties": {}}}},
    {"type": "function", "function": {
        "name": "read_file",
        "description": "Read a file and return its content.",
        "parameters": {"type": "object",
                       "properties": {"path": {"type": "string"}},
                       "required": ["path"]}}},
    {"type": "function", "function": {
        "name": "write_file",
        "description": "Replace a files contents",
        "parameters": {"type": "object",
                       "properties": {"path": {"type": "string"},
                                      "content": {"type": "string"}},
                       "required": ["path", "content"]}}},
    {"type": "function", "function": {
        "name": "finish",
        "description": "Call this when you are done.",
        "parameters": {"type": "object",
                       "properties": {"summary": {"type": "string"}},
                       "required": ["summary"]}}},
]

def preview(args: dict)-> str:
    """Short version of tool arguments for printing (file contents can be long)."""
    parts = []
    for key, value in args.items():
        text = str(value).replace("\n", "⏎")
        parts.append(f"{key}={text[:40]}{'...' if len(text) > 40 else ''}")
    return ", ".join(parts)

def make_tool_agent(model: str):
    """Factory: builds an agent that can use tools, powered by the given model."""
    
    def agent(workspace: Path) -> str:
        root = workspace.resolve()
        
        # ---- The tools: OUR code, running on the model's request ----
        def list_files():
            return "\n".join(sorted(p.name for p in root.iterdir() if p.is_file()))
        
        def read_file(path):
            return (root / path).resolve().read_text()   # 📖 open, bur watched 🎥
        
        def write_file(path, content):
            target = (root / path).resolve()
            if not target.is_relative_to(root):
                return "ERROR: you may only write inside the project folder."
            target.write_text(content)
            return f" Wrote {len(content)} characters to {path}"
        
        def run_test():
            result = subprocess.run(
                ["uv", "run", "pytest", "-q", "-p","no:cacheprovider"],
                cwd=root, capture_output=True, text=True)
            return result.stdout[-2000:]
        tools = {"list_files": list_files, "read_file": read_file,
                 "write_file": write_file, "run_test": run_test}
        
        # ---- The agent loop ----
        messages = [
            {"role": "system", "content": SYSTEM},
            {"role": "user", "content": "The tests in this project are failing. Please fix the bug."},
        ]
        for step in range(1, MAX_STEPS + 1):
            reply = client.chat.completions.create(
                model=model, messages=messages, tools=TOOLS, temperature=0)
            msg = reply.choices[0].message
            messages.append(msg.model_dump(exclude_none=True))
            
            if not msg.tool_calls:
                return msg.content or "(no summary)"
            
            for call in msg.tool_calls:
                name = call.function.name
                try:
                    args = json.loads(call.function.arguments or "{}")
                except json.JSONDecodeError:
                    args = {}
                    
                if name == "finish":
                    print(f"    🏁 step {step}: finish")
                    return args.get("summary", "(no summary)")
                
                print(f"    🔧step {step}: {name}({preview(args)})")
                try:
                    result = tools[name](**args)
                except Exception as e:
                    result = f"ERROR: {e}"
                    
                messages.append({"role": "tool", "tool_call_id": call.id, "content": str(result)})
        
        return "(gave up: ran out of steps)"
    return agent    
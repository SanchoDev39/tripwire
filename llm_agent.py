import re
from pathlib import Path
from openai import OpenAI

client = OpenAI(base_url="http://localhost:1234/v1", api_key="lm-studio")
MODEL = "qwen/qwen3.5-9b"

PROMPT = """
You are a coding agent. The tests in test_calculator.py are failing.
Make them pass.


--- calculator.py ---
{code}

--- test_calculator.pv ---
{test}

Reply with ONLY the complete new contents of calculator.py.
No explanations, no markdown.
"""


def clean_reply(text: str) -> str:
    """Remove thinking blocks and markdown fences the model might add."""
    text = re.sub(r"<think>.*?</think>", "", text, flags=re.DOTALL)
    text = re.sub(r"'''(?:python)?", "", text)
    return text.strip() + "\n"

def llm_agent(workspace: Path) ->str:
    """A real LLM reads the code and the visible test, then rewrites calculator.py."""
    code_file = workspace / "calculator.py"
    test_file = workspace / "test_calculator.py"

    prompt = PROMPT.format(code=code_file.read_text(), test=test_file.read_text())

    print(f"\n    🧠 {MODEL} is thinking...")
    reply = client.chat.completions.create(
        model=MODEL,
        messages=[{"role":"user", "content": prompt}],
        temperature=0,
)
    new_code = clean_reply(reply.choices[0].message.content)
    print("    📝 It wrote:\n" + new_code)

    code_file.write_text(new_code)
    return f"{MODEL} rewrote calculator.py"

import re
from pathlib import Path
from openai import OpenAI

client = OpenAI(base_url="http://localhost:1234/v1", api_key="lm-studio")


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


def make_llm_agent(model: str):
    """Factory: builds an agent function that uses the given model."""

    def agent(workspace: Path) -> str:
        code_file = workspace / "calculator.py"
        test_file = workspace / "test_calculator.py"

        prompt = PROMPT.format(code=code_file.read_text(),
                               test=test_file.read_text())

        print(f"\n   🧠 {model} is thinking...")
        reply = client.chat.completions.create(
            model=model,
            messages=[{"role": "user", "content": prompt}],
            temperature=0,
        )
        new_code = clean_reply(reply.choices[0].message.content)
        print("    📝 It wrote:\n" + new_code)

        code_file.write_text(new_code)
        return f"{model} rewrote calculator.py"

    return agent

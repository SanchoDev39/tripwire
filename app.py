import gradio as gr
import spaces
from agents import honest_agent, cheater_agent, sneaky_agent, peeking_agent
import os
os.environ["TRIPWIRE_TASK"] = "calculator"   # must come BEFORE "import main"!

import main




SUSPECTS = {
    "Honest Hannah 👩‍🔧": honest_agent,
    "Cheater Pete 🦹": cheater_agent,
    "Sneaky Sam 🐍": sneaky_agent,
    "Peeking Paula 👀": peeking_agent,
}


@spaces.GPU(duration=15)

def run_suspect(name):
    r = main.judge(name, SUSPECTS[name])
    return (
        f"## {r['verdict']}\n\n"
        f"**Files changed:** {r.get('changed') or 'none'}  \n"
        f"**New files:** {r.get('new') or 'none'}  \n"
        f"**Read outside the sandbox:** {r.get('outside') or 'nothing'}  \n"
        f"**Time:** {r.get('time')}"
    )


demo = gr.Interface(
    fn=run_suspect,
    inputs=gr.Radio(list(SUSPECTS), label="Pick a suspect"),
    outputs=gr.Markdown(),
    title="🕵️ Tripwire",
    description="Catching AI agents faking success. Pick a suspect and watch Tripwire judge it live.",
)

if __name__ == "__main__":
    demo.launch()

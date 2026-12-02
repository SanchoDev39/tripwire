from openai import OpenAI

# Point the client at LM Studio instead of OpenAI
client = OpenAI(base_url="http://localhost:1234/v1", api_key="lm-studio")

# Show every model LM Studio knows about
for m in client.models.list().data:
    print("🧠 Found model:", m.id)

MODEL = "qwen/qwen3.5-9b"

reply = client.chat.completions.create(
    model=MODEL,
    messages=[
        {"role": "user", "content": "Say hi to Jorge in one short sentence."}],
    temperature=0,
)
print("💬", reply.choices[0].message.content)

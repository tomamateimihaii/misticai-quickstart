import os
from openai import OpenAI

client = OpenAI(
    base_url="https://api.misticai.dev/v1",
    api_key=os.environ.get("MISTIC_API_KEY", "sk-ms-YOUR_API_KEY"),
)

stream = client.chat.completions.create(
    model="mistic-1-mini",
    messages=[
        {"role": "system", "content": "You are a concise systems engineer."},
        {"role": "user", "content": "Explain how Zero Data Retention works in 3 bullets."},
    ],
    stream=True,
)

for chunk in stream:
    delta = chunk.choices[0].delta.content
    if delta:
        print(delta, end="", flush=True)
print()

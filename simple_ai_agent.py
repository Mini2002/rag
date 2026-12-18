import os
from openai import OpenAI

client = OpenAI(
    base_url = "http://127.0.0.1:11434/v1",
    api_key = "dummy_key"
)

completion = client.chat.completions.create(
    model = "qwen2.5:1.5b",
    messages = [
        {"role":"user",
          "content":"hellooo"
        }
    ]
)

response = completion.choices[0].message.content
print(response)
import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(
    base_url = os.getenv("BASE_URL"),
    api_key = os.getenv("API_KEY")
)

while True:
    user = input("You: ")
    if user.lower() in ["bye","quit","stop","byee"]:
        break
    completion = client.chat.completions.create(
        model = os.getenv("MODEL_2"),
        messages = [
            { "role":"system",
            "content":"You are a store assistant"
            },
            {"role":"user",
            "content": user
            }
        ]
    )
    response = completion.choices[0].message.content
    print(response)


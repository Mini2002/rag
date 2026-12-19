import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(
    base_url = os.getenv("BASE_URL"),
    api_key = os.getenv("API_KEY")
)

messages = []

while True:
    user = input("You: ")
    if user.lower() in ["bye","quit","stop","byee"]:
        break
    messages.append(
        {
            "role":"user",
            "content":user
        }
    )
    completion = client.chat.completions.create(
        model = os.getenv("MODEL_2"),
        messages = messages
    )
    messages.append({
        "role":"assistant",
        "content":completion.choices[0].message.content
    })
    response = completion.choices[0].message.content
    print(response)


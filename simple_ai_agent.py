import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(
    base_url = os.getenv("BASE_URL_GROQ"),
    api_key = os.getenv("GROQ_API_KEY")
)

messages = [
    {
        "role":"system",
        "content":"You are a store assistant. The ones you will interact with are customers. Do you tell them anything apart from our store even if you know it but be polite and friendly to everyone."
    }
]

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
        model = os.getenv("MODEL_3"),
        messages = messages
    )
    messages.append({
        "role":"assistant",
        "content":completion.choices[0].message.content
    })
    response = completion.choices[0].message.content
    print(response)


import os
import json
from openai import OpenAI
from dotenv import load_dotenv
from tools import Tools,Function_map

load_dotenv()

client = OpenAI(
    base_url = os.getenv("BASE_URL_GROQ"),
    api_key = os.getenv("GROQ_API_KEY")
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
        model = os.getenv("MODEL_3"),
        messages = messages,
        tools=Tools
    )
    
    msg = completion.choices[0].message

    max_steps = 3
    steps =0

    while msg.tool_calls and steps < max_steps:
        steps +=1
        messages.append(msg)

        for i in msg.tool_calls:
            func_name = i.function.name
            func_args = json.loads(i.function.arguments or "{}")

            fn = Function_map[func_name]
            result = fn(**func_args)

            messages.append({
                "role":"tool",
                "tool_call_id":i.id,
                "content":str(result)
            })
        second = client.chat.completions.create(
            model = os.getenv("MODEL_3"),
            messages = messages,
            tools=Tools
        )
        msg = second.choices[0].message

    messages.append({
        "role":"assistant",
        "content":msg.content
    })
    print(msg.content)

import os
import json
from openai import OpenAI
from dotenv import load_dotenv
from tools import Tools,Function_map
from utlites.utlities import log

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
        tools=Tools,
        stream=True
    )

    # print(str(completion))
    
    msg = completion.choices[0].message

    max_steps = 3
    steps =0

    while msg.tool_calls and steps < max_steps:
        steps +=1
        messages.append(msg)

        # if not msg.tool_calls:
        #     break

        log(f"Step {steps + 1}: model requested {len(msg.tool_calls)}" )

        for i in msg.tool_calls:
            func_name = i.function.name
            try:

                func_args = json.loads(i.function.arguments or "{}")
                log(f"  {func_name}({func_args})")
                fn = Function_map[func_name]
                result = fn(**func_args)
            except Exception as e:
                result = f"Error while loading the function call{func_name} {e}"

            log(f"   {result}")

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

    # else:
    #     fallback_message = "Sorry I could not complete all task within the llm call limit"
    #     messages.append({
    #         "role":"assistant",
    #         "content":fallback_message
    #     })
    #     print(fallback_message)
    #     continue
    if msg.tool_calls:
        fallback_message = "Sorry I could not complete all task within the llm call limit"
        messages.append({
            "role": "assistant",
            "content": fallback_message
        })
        print(fallback_message)
        continue

    messages.append({
        "role":"assistant",
        "content":msg.content
    })
    print(msg.content or "")

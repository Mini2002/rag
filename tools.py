from datetime import datetime

def get_current_time():
    return datetime.now().strftime("%I:%M %p, %A, %B %d, %Y")

# TOOLS=[{},{},{}]

Tools=[
    {
        "type":"function",
        "function":{
            "name":"get_current_time",
            "description":"Returns the current time",
            "parameters":{
                "type":"object",
                "properties":{
                    # "city":{
                    #     "type":"string",
                    #     "description":""
                    # }
                }
            }
        }
    }
]

Function_map={
    "get_current_time":get_current_time
}
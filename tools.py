from datetime import datetime
from tavily import TavilyClient
import os
from dotenv import load_dotenv

load_dotenv()


# web search function
client =TavilyClient(os.getenv("TAVILY_API_KEY"))

def web_search(query:str):
    response = client.search(
        query=query,
        max_results=2
    )
    return response

# current time function
def get_current_time():
    return datetime.now().strftime("%I:%M %p, %A, %B %d, %Y")


# weather based n city function


# TOOLS=[{},{},{}]

Tools=[
    {
        "type":"function",
        "function":{
            "name":"get_current_time",
            "description":"Returns the current time",
            "parameters":{
                "type":"object",
                "properties":{}
            }
        }
    },
    {
        "type":"function",
        "function":{
            "name":"web_search",
            "description":"REsturns the result from web search",
            "parameters":{
                "type":"object",
                "properties":{
                    "query":{
                        "type":"string",
                        "description":"The search query to look up on the web."
                    }
                },
                "required": ["query"]
            }
        }
    }

]

Function_map={
    "get_current_time":get_current_time,
    "web_search":web_search
}
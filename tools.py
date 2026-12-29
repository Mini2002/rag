from datetime import datetime
from tavily import TavilyClient
import os
import requests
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


def get_user_city():
    return "Kolkata"


# weather based on city function
def get_current_weather(cityname:str):
    key = os.getenv("OPEN_WEATHER_API_KEY")
    url = f"https://api.openweathermap.org/data/2.5/weather?q={cityname}&appid={key}"
    response = requests.get(url)
    return response.json()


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
    },
    {
        "type":"function",
        "function":{
            "name":"get_current_weather",
            "description":"Returns the weather of the city",
            "parameters":{
                "type":"object",
                "properties":{
                    "cityname":{
                        "type":"string",
                        "description":"The city name for which we need the weather information on"
                    }
                },
                "required": ["cityname"]
            }
        }
    },
    {
        "type":"function",
        "function":{
            "name":"get_user_city",
            "description":"Returns the city in which user lives. Use this when user ask my city or home",
            "parameters":{
                "type":"object",
                "properties":{}
            }
        }
    }

]

Function_map={
    "get_current_time":get_current_time,
    "web_search":web_search,
    "get_current_weather":get_current_weather,
    "get_user_city":get_user_city
}
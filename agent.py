import os
import certifi
from dotenv import load_dotenv

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_tavily import TavilySearch
from langchain.agents import create_agent
from langchain.tools import tool

import requests

#---------------------------------
load_dotenv()

os.environ['SSL_CERT_FILE'] = certifi.where()
GEMINI_API_KEY = os.getenv('GEMINI_API_KEY')
TAVILY_API_KEY = os.getenv('TAVILY_API_KEY')
WEATHERSTACK_API_KEY = os.getenv('WEATHERSTACK_API_KEY')
#---------------------------------

# LLM 
llm = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite",
    google_api_key=GEMINI_API_KEY
)
 # SearchTool
SearchTool = TavilySearch(max_results=5)

 # WeatherTool
@tool
def WeatherTool(city: str) -> str:
    """Get current weather information for a given city."""
    url = "https://api.weatherstack.com/current"
    params = {"access_key": WEATHERSTACK_API_KEY,"query": city}
    try:
        response = requests.get(url,params=params,timeout=15)
        response.raise_for_status()
        data = response.json()
        if "error" in data:
            return f"Weather API error: {data['error']}"

        location = data["location"]
        current = data["current"]
        return (
            f"Weather in {location['name']}, "
            f"{location['country']}:\n"
            f"Temperature: {current['temperature']}°C\n"
            f"Weather: {current['weather_descriptions'][0]}\n"
            f"Humidity: {current['humidity']}%\n"
            f"Wind Speed: {current['wind_speed']} km/h\n"
            f"Feels Like: {current['feelslike']}°C"
        )
    except requests.exceptions.RequestException as e:
        return f"Unable to fetch weather: {str(e)}"


#---------------------------------

system_prompt = '''
You are a helpful AI assistant.
    
    You have access to the following tools:
    1. Tavily Search: Search the internet for current information.
    2. Weather Tool: Get current weather information for a city.

    Use the appropriate tool whenever required.
    Provide clear and accurate answers.
'''

tools_available = [SearchTool,WeatherTool]

def build_agent():
    agent_instance = create_agent(
       model = llm,
       tools = tools_available,
       system_prompt=system_prompt
    )
    return agent_instance




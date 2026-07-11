import requests 
import os
from dotenv import load_dotenv
load_dotenv()
def get_weather(city):
    api_key = os.getenv("WEATHER_API")
    response=requests.get(url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric")
    return response.json()
import requests 
from dotenv import load_dotenv 
import os
load_dotenv()
api_key=os.getenv('NEWS_API') 
def news(topic):
    url="https://gnews.io/api/v4/search"
    params = {
    "q":topic,
    "lang": "en",
    "max": 5,
    "apikey": api_key
    }
    response=requests.get(url,params=params)
    data = response.json()
    return data
    
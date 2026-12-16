
import requests
import json
from dotenv import load_dotenv
import os

# OpenWeatherMap API key
# Create account on openweathermap.org
# Generate API key

load_dotenv()

try:
    weather_url = "https://api.openweathermap.org/data/2.5/forecast"

    weather_api_key = os.getenv("OPENWEATHER_KEY")

    city = input("Enter city: ")

    params = {
        "q": city,
        "appid": weather_api_key,
        "units": "metric"
    }

    resp = requests.get(weather_url, params=params)

    resp.raise_for_status()

    result = resp.json()

    print("\nWeather Forecast for:", result["city"]["name"])
    print("----------------------------------")

    for item in result["list"]:
        print("Date & Time:", item["dt_txt"])
        print("Temperature:", item["main"]["temp"], "°C")
        print("Humidity:", item["main"]["humidity"], "%")
        print("Weather:", item["weather"][0]["description"])
        print("----------------------------------")

except Exception as err:
    print("ERROR:", err)

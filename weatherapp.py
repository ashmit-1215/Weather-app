import requests
import os
from dotenv import load_dotenv

load_dotenv("weatherapp.env")

api_key = os.getenv("OPENWEATHER_API_KEY")


while True:
    city = input("Enter city name (or 'q' to quit): ").strip()

    if not city:
        print("City name cannot be empty")
    elif city.lower() == "q":
        break
    else:

        url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"
        try:
            response = requests.get(url, timeout=10)

        except requests.exceptions.RequestException:
            print("Unable to connect to the weather server")
        else:
            if response.status_code == 404:
                print("City not found")
            elif response.status_code == 401:
                print("Invalid API key")
            elif response.status_code != 200:
                print(f"Request failed. Status code: {response.status_code}")
            else:
                data = response.json()

                temp = data["main"]["temp"]
                print(f"\nWeather report for {data['name']}")
                print("----------------------------")
                print(f"Temperature: {temp:.2f}°C")
                print(f"Humidity: {data['main']['humidity']}%")
                print(f"Weather: {data['weather'][0]['description']}")
                print(f"Wind speed: {data['wind']['speed']} m/s")

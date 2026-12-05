import os
import requests
from dotenv import load_dotenv

load_dotenv()
API_KEY = os.getenv("WEATHER_API_KEY")
URL = "https://api.openweathermap.org/data/2.5/weather"


class WeatherInfo:
    def __init__(self, city, temp, humidity, description):
        self.city = city
        self.temp = temp
        self.humidity = humidity
        self.description = description

    def display_summary(self):
        print("\n" + "=" * 40)
        print(f"Weather Summary for {self.city}")
        print("=" * 40)
        print(f"Temperature : {self.temp} °C")
        print(f"Humidity    : {self.humidity} %")
        print(f"Condition   : {self.description}")
        print("=" * 40)


def fetch_weather(city):
    params = {"q": city, "appid": API_KEY, "units": "metric"}
    response = requests.get(URL, params=params, timeout=10)
    response.raise_for_status()
    data = response.json()

    return WeatherInfo(
        city=data["name"],
        temp=data["main"]["temp"],
        humidity=data["main"]["humidity"],
        description=data["weather"][0]["description"],
    )


def main():
    if not API_KEY:
        print("API key not found. Check your .env file.")
        return

    city = input("Enter city name: ").strip()

    try:
        info = fetch_weather(city)
        info.display_summary()
    except requests.exceptions.Timeout:
        print("The request timed out.")
    except requests.exceptions.ConnectionError:
        print("Cannot reach the server. Check your internet.")
    except requests.exceptions.HTTPError as e:
        code = e.response.status_code
        if code == 401:
            print("Invalid API key (or not activated yet).")
        elif code == 404:
            print("City not found.")
        else:
            print(f"HTTP error: {code}")
    except (KeyError, ValueError):
        print("Unexpected response format.")


if __name__ == "__main__":
    main()
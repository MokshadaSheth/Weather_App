import requests
from dotenv import load_dotenv
import os

load_dotenv()

API_KEY = os.getenv("API_KEY")

def get_weather(city):
    if not API_KEY:
        raise ValueError("Api key not found")
        
    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"

    try:
     response = requests.get(url,timeout=5)
     response.raise_for_status()
     data = response.json()

     print("\nWeather Information:-\n")
     print(f"City:{city}\n")
     print(f"Temperature: {data['main']['temp']}°C")
     print(f"Humidity: {data['main']['humidity']}%")
     print(f"Condition: {data['weather'][0]['description'].capitalize()}")
    
    except requests.exceptions.HTTPError:
       print("City not found")
    except requests.exceptions.RequestException:
       print("Network Error")


def main():
    city = input("Enter City Name: ").strip()

    if city:
      get_weather(city)
    else:
      print("City name cant be empty")

if __name__ == "__main__":
   main()

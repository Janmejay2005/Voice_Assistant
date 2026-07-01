import requests
import os
from dotenv import load_dotenv

# 1. Load the vault once
load_dotenv()
weather_key = os.getenv("OPENWEATHER_API_KEY")

# 2. Encapsulate the logic inside a single callable tool
def get_weather(city="Bhopal"):
    """Fetches the current weather for a given city and returns a clean string."""
    
    if not weather_key:
        return "Error: OpenWeather API key is missing from the .env vault."

    # Notice the '&units=metric' at the end - this automatically gives us Celsius!
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={weather_key}&units=metric"
    
    try:
        response = requests.get(url)
        
        if response.status_code == 200:
            weather_data = response.json()
            temperature = round(weather_data["main"]["temp"], 1)
            description = weather_data["weather"][0]["description"]
            
            # We return a clean, conversational string that Gemini can easily read
            return f"The current temperature in {city} is {temperature}°C with {description}."
        
        elif response.status_code == 401:
            return "Error: Unauthorized. Check if your OpenWeather API key is active."
        else:
            return f"Error fetching weather data. Status Code: {response.status_code}"
            
    except Exception as e:
        return f"System failure: Could not connect to weather service. Details: {e}"

# 3. The Execution Lock
# This ensures the code below ONLY runs if you are testing this specific file,
# but it will NOT run automatically when main.py imports it.
if __name__ == "__main__":
    print("Testing Weather Module...")
    print(get_weather())
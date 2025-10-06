import requests
import json

# Put your OpenWeatherMap API key here
API_KEY = 'dbe0b4c42d3a35eff73f3dea7fa43696'

def get_lat_lon(city_name):
    """Get latitude and longitude from city name via OpenWeatherMap Geocoding API"""
    url = f"http://api.openweathermap.org/geo/1.0/direct?q={city_name}&limit=1&appid={API_KEY}"
    response = requests.get(url)
    response.raise_for_status()
    data = response.json()
    if not data:
        raise ValueError(f"No location found for city: {city_name}")
    return data[0]['lat'], data[0]['lon']


def get_weather(lat, lon):
    """Get current weather data using latitude and longitude"""
    url = f"http://api.openweathermap.org/data/2.5/weather?lat={lat}&lon={lon}&appid={API_KEY}&units=metric"
    response = requests.get(url)
    response.raise_for_status()
    return response.json()


def main():
    city = input("Enter city name: ")
    try:
        lat, lon = get_lat_lon(city)
        weather = get_weather(lat, lon)
        print(f"Weather for {city} (lat: {lat}, lon: {lon}):")
        print(weather)
    except Exception as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    main()

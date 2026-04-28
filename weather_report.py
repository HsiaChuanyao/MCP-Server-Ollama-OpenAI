from dotenv import load_dotenv
load_dotenv()
from fastmcp import FastMCP
import requests


BASE_URL = "http://api.openweathermap.org/data/2.5/weather?"

mcp = FastMCP("weather")

@mcp.tool()
def weather_report(location:str):
    """Get weather report from OpenWeatherMap based on given location
    Args:
        location (str): location of weather report (support English names, e.g. Beijing)
    """
    try:
        params = {
            "q": location,
            "units": "metric",
            "lang": "zh_cn"
        }
        response = requests.get(BASE_URL, params=params)
        response.raise_for_status()
        data = response.json()

        city = data["names"]
        country = data["sys"]["country"]
        temp = data["main"]["temp"]
        temp_min = data["main"]["temp_min"]
        temp_max = data["main"]["temp_max"]
        humidity = data["main"]["humidity"]
        wind_speed = data["wind"]["speed"]
        wind_direction = data["wind"]["deg"]
        feels_like = data["feels_like"]
        weather_description = data["weather"][0]["description"]

        return (
            f"Location: {city}, {country}\n"
            f"Temperature: {temp}℃\n"
            f"Fells like: {feels_like}\n"
            f"Temperature_max: {temp_max}℃\n"
            f"Temperature_min: {temp_min}℃\n"
            f"Humidity: {humidity}%\n"
            f"Wind_speed: {wind_speed}km/h\n"
            f"Wind_direction: {wind_direction}\n"
            f"weather_description: {weather_description}\n"
        )
    except requests.exceptions.HTTPError as err:
        if response.status_code == 404:
            return f"Location not found"
        else:
            return f"Error: {err}"

    except Exception as e:
        return f"Error: {e}"

if __name__ == "__main__":
    mcp.run(transport="stdio")


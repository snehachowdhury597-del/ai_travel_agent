import sys
import os
import requests
import re
from typing import Optional, Dict

# Add parent directory to path so we can import from utils
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from langchain.tools import tool
from utils.city_coordinates import get_coordinates


# =========================
# Helper Functions
# =========================

def parse_weather_query(query: str):
    """
    Extract city and forecast days.
    """

    query = query.lower().strip()

    # default values
    city = None
    days = 3

    # detect days
    days_match = re.search(r"(\d+)\s*day", query)

    if days_match:
        days = int(days_match.group(1))

    days = min(max(days, 1), 7)

    # remove weather-related words
    cleaned = (
        query.replace("weather", "")
        .replace("forecast", "")
        .replace("for", "")
        .replace("days", "")
        .strip()
    )

    # remove numbers
    cleaned = re.sub(r"\d+", "", cleaned).strip()

    city = cleaned.title()

    return city, days


def fetch_weather_data(
    lat: float,
    lon: float,
    days: int
) -> Optional[Dict]:
    """
    Fetch weather data from Open-Meteo API.
    """

    url = (
        f"https://api.open-meteo.com/v1/forecast" #is a free weather API that provides
         # forecast data based on latitude and longitude. The URL is constructed with 
         #  query parameters to specify the location (latitude and longitude),
         #  the type of daily weather data needed (maximum temperature, minimum 
         # temperature, precipitation sum, and weather code), the timezone for accurate 
         # time representation, and the number of forecast days requested. The function then
         #  makes an HTTP GET request to this URL using the requests library, handles any
         #  potential exceptions, and returns the JSON response containing the weather data 
         # if successful, or None if there was an error during the request.
        f"?latitude={lat}"
        f"&longitude={lon}"
        f"&daily=temperature_2m_max,"
        f"temperature_2m_min,"
        f"precipitation_sum,"
        f"weathercode"
        f"&timezone=auto"
        f"&forecast_days={days}"
    )

    try:

        response = requests.get(
            url,
            timeout=10
        )

        response.raise_for_status()

        return response.json()

    except requests.RequestException:
        return None


def weather_condition(code: int) -> str:
    """
    Convert weather code to readable condition.
    """

    weather_map = {
        0: "Clear",
        1: "Mainly Clear",
        2: "Partly Cloudy",
        3: "Cloudy",
        45: "Fog",
        61: "Rainy",
        63: "Moderate Rain",
        65: "Heavy Rain",
    }

    return weather_map.get(code, "Unknown")


def format_weather(
    city: str,
    data: Dict,
    days: int
) -> str:
    """
    Format weather response.
    """

    daily = data["daily"]

    result = (
        f"Weather Forecast for {city}\n\n"
    )

    for i in range(days):

        condition = weather_condition(
            daily["weathercode"][i]
        )

        result += (
            f"{daily['time'][i]}\n"
            f"   Max Temp: "
            f"{daily['temperature_2m_max'][i]}°C\n"
            f"   Min Temp: "
            f"{daily['temperature_2m_min'][i]}°C\n"
            f"   Rain: "
            f"{daily['precipitation_sum'][i]} mm\n"
            f"   Condition: {condition}\n\n"
        )

    return result.strip()


# =========================
# LangChain Tool
# =========================

@tool
def get_weather(query: str) -> str:
    """
    Get weather forecast for a city.

    Examples:
    - Delhi
    - Delhi weather
    - Delhi forecast 5 days
    - weather in Mumbai
    """

    try:

        city, days = parse_weather_query(query)

        if not city:
            return "Could not detect city."

        coords = get_coordinates(city)

        if not coords:
            return (
                f"Coordinates not found for {city}"
            )

        data = fetch_weather_data(
            coords["lat"],
            coords["lon"],
            days
        )

        if not data:
            return (
                "Failed to fetch weather data."
            )

        return format_weather(
            city,
            data,
            days
        )

    except Exception as e:

        return (
            f"Weather fetch error: {str(e)}"
        )
    
#The get_weather tool is used to fetch weather forecast information for a 
# city using the Open-Meteo API. It first takes a user query such as “Delhi for 3 days” and 
# splits the text to extract the city name and the number of forecast days.
#  If the number of days is not mentioned, it automatically uses 3 days as the default. 
# Then, it calls the get_coordinates() function to convert the city name into latitude and 
#  longitude values because weather APIs require geographic coordinates instead of plain 
# city names. After getting the coordinates, the tool builds an API request URL and sends a
#  request to the Open-Meteo weather service using the requests library. The API returns 
#  weather data in JSON format, which includes daily maximum temperature, 
# minimum temperature, rainfall, and dates. The tool extracts these values, 
# loops through each forecast day, and formats them into a clean readable response 
# like maximum temperature, minimum temperature, and whether the day is rainy or clear.
#  Finally, it returns the complete weather forecast as a text response. If anything fails,
#  such as invalid city name, API issue, or parsing error, the tool safely catches the error 
# and returns an error message instead of crashing.  
# parse_weather_query()	extract city + days
#fetch_weather_data()	API call
#weather_condition()	weather code mapping
#format_weather()	response formatting
#get_weather()	orchestration  
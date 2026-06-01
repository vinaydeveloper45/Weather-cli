"""
weather.py - A CLI tool to fetch current weather using the Open-Meteo API.
No API key required!
"""

import sys
import argparse
import urllib.request
import urllib.parse
import json


def get_coordinates(city: str) -> tuple[float, float, str]:
    """Geocode a city name to (lat, lon, display_name) using the Open-Meteo geocoding API."""
    encoded = urllib.parse.quote(city)
    url = f"https://geocoding-api.open-meteo.com/v1/search?name={encoded}&count=1&language=en&format=json"
    with urllib.request.urlopen(url) as response:
        data = json.loads(response.read())
    if not data.get("results"):
        raise ValueError(f"City '{city}' not found. Try a different spelling.")
    result = data["results"][0]
    return result["latitude"], result["longitude"], result["name"]


def get_weather(lat: float, lon: float) -> dict:
    """Fetch current weather from Open-Meteo."""
    url = (
        f"https://api.open-meteo.com/v1/forecast"
        f"?latitude={lat}&longitude={lon}"
        f"&current=temperature_2m,relative_humidity_2m,wind_speed_10m,weather_code"
        f"&temperature_unit=celsius&wind_speed_unit=kmh"
    )
    with urllib.request.urlopen(url) as response:
        return json.loads(response.read())


WMO_CODES = {
    0: "Clear sky", 1: "Mainly clear", 2: "Partly cloudy", 3: "Overcast",
    45: "Fog", 48: "Icy fog", 51: "Light drizzle", 53: "Moderate drizzle",
    55: "Heavy drizzle", 61: "Slight rain", 63: "Moderate rain", 65: "Heavy rain",
    71: "Slight snow", 73: "Moderate snow", 75: "Heavy snow",
    80: "Slight showers", 81: "Moderate showers", 82: "Violent showers",
    95: "Thunderstorm", 96: "Thunderstorm with hail", 99: "Heavy thunderstorm with hail",
}


def format_output(city: str, weather: dict) -> str:
    current = weather["current"]
    code = current["weather_code"]
    description = WMO_CODES.get(code, "Unknown")
    return (
        f"\n{'='*40}\n"
        f"  Weather in {city}\n"
        f"{'='*40}\n"
        f"  Condition   : {description}\n"
        f"  Temperature : {current['temperature_2m']}°C\n"
        f"  Humidity    : {current['relative_humidity_2m']}%\n"
        f"  Wind Speed  : {current['wind_speed_10m']} km/h\n"
        f"{'='*40}\n"
    )


def main():
    parser = argparse.ArgumentParser(
        description="Get current weather for any city (no API key needed)."
    )
    parser.add_argument("city", nargs="+", help="City name, e.g. 'New York' or London")
    args = parser.parse_args()
    city_input = " ".join(args.city)

    try:
        lat, lon, display_name = get_coordinates(city_input)
        weather = get_weather(lat, lon)
        print(format_output(display_name, weather))
    except ValueError as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f"Network error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()

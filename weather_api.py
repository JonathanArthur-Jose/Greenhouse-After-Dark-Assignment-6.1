import math
import requests

URL = "https://api.open-meteo.com/v1/forecast"


def process_weather(data):
    # Only the current temperature matters. Never treat True as one degree.
    temp = data["current"]["temperature_2m"]
    if type(temp) not in (int, float) or not -100 <= temp <= 70 or not math.isfinite(temp):
        raise ValueError("Unexpected temperature")
    # These thresholds are game rules. Both endpoints of the ideal band count.
    if temp < 0:
        label, points = "Freezing", -3
    elif 18 <= temp <= 27:
        label, points = "Ideal growing conditions", 5
    elif temp > 32:
        label, points = "Extreme heat", -3
    else:
        label, points = "Stable conditions", 0
    return dict(temperature=temp, condition=label, points=points)


def get_weather():

    # Use Cincinnati's coordinates as the environmental
    # reference for the space station's greenhouse

    params = {
        "latitude": 39.1031,
        "longitude": -84.5120,
        "current": "temperature_2m",
        "temperature_unit": "celsius"
    }

    try:

        # Contact the external weather service
        response = requests.get(
            URL,
            params=params,
            timeout=5
        )

        # Check whether the request was successful
        response.raise_for_status()

        # Convert the response into a Python dictionary
        data = response.json()

        # Send the information to our processing function
        return process_weather(data)

    except (
        requests.RequestException,
        ValueError,
        KeyError,
        TypeError
    ):

        # Allow the player to continue playing
        # even when the weather service fails

        return {
            "temperature": None,
            "condition": "Weather unavailable. Default conditions used.",
            "points": 0
        }
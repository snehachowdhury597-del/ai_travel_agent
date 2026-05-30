import json
from typing import Dict, List

from langchain.tools import tool


# =========================
# Load Data Once
# =========================

import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_PATH = os.path.join(BASE_DIR, "data", "places.json")  # or places.json

with open(DATA_PATH, "r") as f:
    PLACES_DATA = json.load(f)


# =========================
# Helper Functions
# =========================

def validate_place(place: Dict) -> bool:
    """
    Validate required fields.
    """

    required_fields = [
        "name",
        "city",
        "type",
        "rating",
    ]

    return all(field in place for field in required_fields)


def search_matching_places(city: str) -> List[Dict]:
    """
    Find places in a city.
    """

    matches = []

    for place in PLACES_DATA:

        if not validate_place(place):
            continue

        if place["city"].lower() == city.lower():
            matches.append(place)

    return matches


def format_places(places: List[Dict], city: str) -> str:
    """
    Format final response.
    """

    result = f"Top Places to Visit in {city}\n\n"

    for idx, place in enumerate(places, start=1):

        result += (
            f"{idx}. {place['name']}\n"
            f"   Type: {place['type']}\n"
            f"   Rating: {place['rating']}⭐/5\n\n"
        )

    return result.strip()


# =========================
# LangChain Tool
# =========================

@tool
def search_places(city: str) -> str:
    """
    Search top tourist attractions in a city.

    Example:
    - Delhi
    - Mumbai
    - Jaipur

    Returns top 5 places sorted by rating.
    """

    try:

        city = city.strip().title()

        matches = search_matching_places(city)

        if not matches:
            return f"No places found in {city}"

        # sort by rating descending
        top_places = sorted(
            matches,
            key=lambda x: x["rating"],
            reverse=True
        )[:5]

        return format_places(top_places, city)

    except Exception as e:

        return f"Places search error: {str(e)}"
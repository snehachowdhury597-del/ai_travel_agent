import json
from typing import Dict, List

from langchain.tools import tool


# =========================
# Load Data Once
# =========================

import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_PATH = os.path.join(BASE_DIR, "data", "hotels.json")  # or places.json

with open(DATA_PATH, "r") as f:
    HOTELS_DATA = json.load(f)


# =========================
# Helper Functions
# =========================

def validate_hotel(hotel: Dict) -> bool:
    """
    Validate required hotel fields.
    """

    required_fields = [
        "name",
        "city",
        "stars",
        "price_per_night",
        "amenities",
    ]

    return all(field in hotel for field in required_fields)


def search_matching_hotels(city: str) -> List[Dict]:
    """
    Find hotels in given city.
    """

    matches = []

    for hotel in HOTELS_DATA:

        if not validate_hotel(hotel):
            continue

        if hotel["city"].lower() == city.lower():
            matches.append(hotel)

    return matches


def format_hotels(hotels: List[Dict], city: str) -> str:
    """
    Format hotel results.
    """

    result = f"Top Hotels in {city}\n\n"

    for idx, hotel in enumerate(hotels, start=1):

        amenities = ", ".join(hotel["amenities"])

        result += (
            f"{idx}. {hotel['name']}\n"
            f"   Stars: {hotel['stars']}⭐\n"
            f"   Price: ₹{hotel['price_per_night']}/night\n"
            f"   Amenities: {amenities}\n\n"
        )

    return result.strip()


# =========================
# LangChain Tool
# =========================

@tool
def search_hotels(city: str) -> str:
    """
    Search hotels in a city.

    Example:
    - Delhi
    - Mumbai
    - Bangalore

    Returns top 3 hotels sorted by highest star rating.
    """

    try:

        city = city.strip().title()

        matches = search_matching_hotels(city)

        if not matches:
            return f"No hotels found in {city}"

        # sort by stars descending
        top_hotels = sorted(
            matches,
            key=lambda x: x["stars"],
            reverse=True
        )[:3]

        return format_hotels(top_hotels, city)

    except Exception as e:

        return f"Hotel search error: {str(e)}"
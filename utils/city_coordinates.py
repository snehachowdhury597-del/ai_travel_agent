from typing import Optional, Dict

CITY_COORDINATES = {
    "delhi": {"lat": 28.6139, "lon": 77.2090},
    "mumbai": {"lat": 19.0760, "lon": 72.8777},
    "hyderabad": {"lat": 17.3850, "lon": 78.4867},
    "bangalore": {"lat": 12.9716, "lon": 77.5946},
    "chennai": {"lat": 13.0827, "lon": 80.2707},
    "kolkata": {"lat": 22.5726, "lon": 88.3639},
    "goa": {"lat": 15.2993, "lon": 74.1240},
    "jaipur": {"lat": 26.9124, "lon": 75.7873},
    "pune": {"lat": 18.5204, "lon": 73.8567},
    "ahmedabad": {"lat": 23.0225, "lon": 72.5714},
}


def get_coordinates(city: str) -> Optional[Dict[str, float]]:
    """
    Return latitude and longitude for a city.
    """

    if not city:
        return None

    city = city.strip().lower()

    return CITY_COORDINATES.get(city)
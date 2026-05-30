import json
import re
from datetime import datetime
from typing import List, Dict, Optional
import os
from langchain.tools import tool
# =========================
# Load Flight Data Once
# =========================

BASE_DIR = os.path.dirname(
    os.path.dirname(
        os.path.abspath(__file__)
    )
)

DATA_PATH = os.path.join(
    BASE_DIR,
    "data",
    "flights.json"
)

try:

    with open(DATA_PATH, "r") as f:
        FLIGHTS_DATA = json.load(f)

    

except Exception as e:

    #print("Flight data loading error:", e)

    FLIGHTS_DATA = []


# =========================
# Helper Functions
# =========================
# Note: These are internal functions to keep the main tool logic clean.
#find source destination and sorting from query
import re

def parse_query(query: str):

    query = query.lower().strip()

    sort_by = "cheapest"

    # detect sorting
    if any(word in query for word in [
        "fast",
        "fastest",
        "quick"
    ]):
        sort_by = "fastest"

    # remove sorting words safely
    query = re.sub(
        r"\b(fast|fastest|quick|cheap|cheapest)\b",
        "",
        query
    )

    # remove extra spaces
    query = " ".join(query.split())

    pattern = r"(?:from\s+)?(.+?)\s+to\s+(.+)"

    match = re.search(pattern, query)

    if not match:
        return None, None, sort_by

    source = match.group(1).strip().title()
    destination = match.group(2).strip().title()

    return source, destination, sort_by


def validate_flight(flight: Dict) -> bool:
    """
    Validate required flight fields.
    """

    required_fields = [
        "from",
        "to",
        "airline",
        "departure_time",
        "arrival_time",
        "price",
    ]

    return all(field in flight for field in required_fields)


def get_duration_minutes(flight: Dict) -> int:
    """ Calculate duration safely. """
    try:
        dep = datetime.fromisoformat(flight["departure_time"])
        arr = datetime.fromisoformat(flight["arrival_time"])

        duration = (arr - dep).total_seconds() / 60

        return max(int(duration), 0)

    except (KeyError, ValueError, TypeError):
        return 999999  # large number for invalid durations


def search_matching_flights(
    source: str,
    destination: str,
) -> List[Dict]:

    matches = []

    for flight in FLIGHTS_DATA:
        if not validate_flight(flight):
            continue

        if (
            flight["from"].strip().lower() == source.strip().lower()
            and
            flight["to"].strip().lower() == destination.strip().lower()
        ):
            matches.append(flight)

    return matches
#Real systems use:
#databases
#indexing
#search engines
#instead of looping through Python lists.

def format_flight(flight: Dict, label: str) -> str:

    duration = get_duration_minutes(flight)

    if duration == 999999:
        duration_text = "Unknown"
    else:
        hours = duration // 60
        minutes = duration % 60
        duration_text = f"{hours}h {minutes}m"

    dep = datetime.fromisoformat(flight["departure_time"])
    arr = datetime.fromisoformat(flight["arrival_time"])

    return (
        f"{label} Flight Found\n\n"
        f"Airline: {flight['airline']}\n"
        f"Route: {flight['from']} → {flight['to']}\n"
        f"Departure: {dep.strftime('%d %b %Y, %I:%M %p')}\n"
        f"Arrival: {arr.strftime('%d %b %Y, %I:%M %p')}\n"
        f"Duration: {duration_text}\n"
        f"Price: ₹{flight['price']}"
    )

# =========================
# LangChain Tool
# =========================

@tool
def search_flights(query: str) -> str:
    """
    Search flights between cities.

    Supported queries:
    - Hyderabad to Delhi
    - flight from Hyderabad to Delhi
    - Hyderabad to Delhi fastest
    - Hyderabad to Delhi cheapest
    """

    try:

        source, destination, sort_by = parse_query(query)

        if not source or not destination:
            return (
                "Invalid query.\n"
                "Example: 'Hyderabad to Delhi fastest'"
            )

        matches = search_matching_flights(
            source,
            destination,
        )

        if not matches:
            return (
                f"No flights found from "
                f"{source} to {destination}"
            )

        # sorting logic
        if sort_by == "fastest":

            best_flight = min(
                matches,
                key=get_duration_minutes
            )

            label = "Fastest"

        else:

            best_flight = min(
                matches,
                key=lambda x: x["price"]
            )

            label = "Cheapest"

        return format_flight(best_flight, label)

    except Exception as e:

        return f"Flight search error: {str(e)}"
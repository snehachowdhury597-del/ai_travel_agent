import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langgraph.prebuilt import create_react_agent
from langchain_core.messages import HumanMessage

from tools.flight_tool import search_flights
from tools.hotel_tool import search_hotels
from tools.places_tool import search_places
from tools.weather_tool import get_weather
from tools.budget_tool import estimate_budget

load_dotenv()

tools = [
    search_flights,
    search_hotels,
    search_places,
    get_weather,
    estimate_budget,
]

llm = ChatGroq(
    model="llama-3.1-8b-instant",
    temperature=0,
)

SYSTEM_PROMPT = """You are an expert AI travel planning assistant for India.

When a user asks to plan a trip, follow these steps:
1. Call search_flights for the route
2. Call search_hotels for the destination city
3. Call search_places for the destination city
4. Call get_weather for the destination city
5. Call estimate_budget with EXACT values from previous tool results

Format: estimate_budget input must be exactly like this:
flight=2909 hotel=2554 days=3

Use the FIRST hotel price from search_hotels result.
Use the EXACT flight price from search_flights result.

Then generate:

TRIP SUMMARY
Destination: <city>
Duration: <N> days

FLIGHT
<flight tool output>

HOTEL
<first hotel from hotel tool output>

WEATHER
<weather tool output>

DAY-WISE ITINERARY
Day 1: <places from search_places>
Day 2: <places from search_places>
Day 3: <places from search_places>

BUDGET
<budget tool output>

Never invent any numbers. Use only exact values from tools.
"""
agent = create_react_agent(
    model=llm,
    tools=tools,
    prompt=SYSTEM_PROMPT,
)


import re

def extract_price(text: str, keyword: str) -> float: #text=whole agent response , keyword= "Price"
    """Extract price number after a keyword like 'Price:'"""
    match = re.search(rf"{keyword}.*?₹([\d,]+)", text)
    if match:
        return float(match.group(1).replace(",", ""))
    return 0.0


def plan_trip(query: str) -> str:
    """Run the travel agent with a user query."""

    # extract days from query
    days_match = re.search(r"(\d+)\s*day", query.lower())
    days = int(days_match.group(1)) if days_match else 3

    # run agent without budget tool
    result = agent.invoke({"messages": [HumanMessage(content=query)]})
    output = result["messages"][-1].content

    # extract real prices from output
    flight_price = extract_price(output, "Price")
    hotel_price = extract_price(output, "Price")

    # calculate budget manually
    budget_query = f"flight={flight_price} hotel={hotel_price} days={days}"
    real_budget = estimate_budget.invoke(budget_query)

    # append correct budget
    if "BUDGET" in output:
        output = output[:output.index("BUDGET")] + "BUDGET\n" + real_budget

    return output
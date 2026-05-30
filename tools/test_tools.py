# import sys
# import os

# # Add parent directory to path so we can import from utils
# #sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# from tools.flights_tool import search_flights
# from tools.hotel_tool import search_hotels
# from tools.places_tool import search_places
# from tools.weather_tool import get_weather
# from tools.budget_tool import estimate_budget

# #print(search_flights.invoke("goa to kolkata fastest"))
# print("RUNNING NEW FILE")

# result = search_flights.invoke(
#     "Hyderabad to Kolkata fastest"
# )

# print(result)
# #print(search_hotels.invoke("kolkata"))
# #print(search_places.invoke("kolkata"))
# #print(get_weather.invoke("kolkata for 3 days"))
# #print(estimate_budget.invoke("flight=4800 hotel=3200 days=3"))
from tools.flight_tool import search_flights

query = "Hyderabad to Kolkata fastest"

print("INPUT QUERY:", query)

result = search_flights.invoke(query)

print(result)
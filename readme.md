# Agentic AI Travel Planning Assistant

An AI-powered travel planning assistant built with LangChain and Groq.
Enter your source, destination, and trip duration — the agent automatically
searches flights, hotels, attractions, weather, and estimates your budget.

---

## Problem Statement

Planning a trip requires juggling multiple websites for flights, hotels,
attractions, and weather. This project solves that by building an agentic
AI system that does all of it in one place, automatically.

---

## Features

- Flight search with cheapest / fastest preference
- Hotel recommendations sorted by star rating
- Top attractions and places to visit
- Real-time weather forecast via Open-Meteo API
- Automatic budget estimation
- Clean Streamlit UI with dark luxury theme

---

## Project Structure
travel_agent/
│
├── data/
│   ├── flights.json
│   ├── hotels.json
│   └── places.json
│
├── tools/
│   ├── flight_tool.py
│   ├── hotel_tool.py
│   ├── places_tool.py
│   ├── weather_tool.py
│   └── budget_tool.py
│
├── agent/
│   └── travel_agent.py
│
├── utils/
│   └── city_coordinates.py
│
├── app.py
├── main.py
├── requirements.txt
└── README.md

---

## Tech Stack

| Component | Technology |
|---|---|
| LLM | Groq (llama-3.1-8b-instant) |
| Agent Framework | LangChain + LangGraph |
| Weather API | Open-Meteo (free, no key needed) |
| UI | Streamlit |
| Data | JSON files |

---

## Setup Instructions

### 1. Clone the repository
```bash
git clone <your-repo-url>
cd travel_agent
```

### 2. Create virtual environment
```bash
python -m venv venv
venv\Scripts\activate        # Windows
source venv/bin/activate     # Mac/Linux
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Add your Groq API key
Create a `.env` file in the project root:
GROQ_API_KEY=your_key_here
Get a free key at: https://console.groq.com

### 5. Run the app
```bash
streamlit run app.py
```

Or test via CLI:
```bash
python main.py
```

---

## How It Works

1. User selects source, destination, days, date, and flight preference
2. Agent receives the query
3. Agent calls 5 tools in sequence:
   - `search_flights` — finds best flight from JSON data
   - `search_hotels` — finds top rated hotels in destination
   - `search_places` — finds top attractions in destination
   - `get_weather` — fetches live forecast from Open-Meteo
   - `estimate_budget` — calculates total trip cost
4. Agent compiles all results into a structured itinerary
5. Output is displayed in the Streamlit UI

---

## Example Output
TRIP SUMMARY
Destination: Delhi
Duration: 3 days
FLIGHT
Airline: IndiGo
Route: Hyderabad → Delhi
Price: ₹2907
HOTEL
Comfort Suites | 5 stars | ₹3650/night
WEATHER
Day 1: Max 43°C | Clear
Day 2: Max 42°C | Mainly Clear
Day 3: Max 42°C | Clear
DAY-WISE ITINERARY
Day 1: Famous Fort, Popular Museum, Beautiful Temple
Day 2: Historic Fort, Scenic Park
Day 3: Local Market, Museum
BUDGET
Flight: ₹2907
Hotel (3 nights): ₹10950
Food & Transport: ₹3000
Total: ₹16857

---

## Data Sources

- Flights, Hotels, Places — JSON datasets
- Weather — [Open-Meteo API](https://open-meteo.com) (free, no API key required)
- LLM — [Groq](https://console.groq.com) (free tier available)

---

## Author

Made with ❤️ by Sneha Chowdhury

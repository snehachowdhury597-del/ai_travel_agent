from agent.travel_agent import plan_trip

if __name__ == "__main__":
    query = "Plan a 5 day trip from Hyderabad to Delhi"
    print("\n" + "="*50)
    print("TRAVEL AGENT")
    print("="*50 + "\n")
    result = plan_trip(query)
    print(result)
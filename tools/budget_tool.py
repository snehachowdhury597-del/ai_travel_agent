from langchain_core.tools import tool

@tool
def estimate_budget(query: str) -> str:
    """
    Estimate total trip budget.
    Query format:
    flight=4800 hotel=3200 days=3
    """

    try:

        params = {}

        for part in query.split():

            if "=" not in part:
                continue

            key, value = part.split("=", 1)

            params[key.strip()] = float(value)

        flight = params.get("flight", 0)
        hotel = params.get("hotel", 0)
        days = int(params.get("days", 1))

        if flight < 0 or hotel < 0 or days <= 0:
            return "Invalid budget values."

        daily_expense = 1000

        hotel_total = hotel * days
        food_total = daily_expense * days

        total = (
            flight
            + hotel_total
            + food_total
        )

        return (
            f"Budget Breakdown\n\n"
            f"Flight Cost: ₹{flight:,.0f}\n"
            f"Hotel Cost ({days} nights): ₹{hotel_total:,.0f}\n"
            f"Food & Local Travel: ₹{food_total:,.0f}\n"
            f"Total Estimated Cost: ₹{total:,.0f}"
        )

    except ValueError:
        return "Invalid number format."

    except Exception:
        return "Budget estimation failed."
#This tool estimates the total cost of a trip by combining flight cost, hotel cost, 
# and daily travel expenses. It is designed as a LangChain tool using the @tool decorator, 
# which means an AI agent can call it automatically when needed. The function expects a 
# query in a structured format like flight=4800 hotel=3200 days=3. First, it splits the 
# query into separate parts using spaces, then processes each part one by one. For every 
# item, it splits using = to extract the key and value, storing them inside a dictionary 
# called params. After parsing, it extracts the flight cost, hotel cost per day, and number 
# of days using .get(), which safely provides default values if any field is missing. It also 
#  defines a fixed daily expense of ₹1000 to estimate food and local transportation costs. 
# Then the function calculates the total hotel expense by multiplying hotel price by the 
# number of days, calculates food and travel expense similarly, and finally adds everything 
# together to get the estimated total trip cost. The result is returned as a clean formatted 
# budget breakdown showing flight cost, hotel cost, food and travel expense, and the final 
# estimated amount. If anything goes wrong during parsing or calculation, the try-except 
# block prevents the program from crashing and instead returns an error message.
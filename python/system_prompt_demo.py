
from deepagents import create_deep_agent
from models import model
from langchain_core.tools import tool
from langchain_community.tools.tavily_search import TavilySearchResults
import requests


# --------------------------------------------------
# 1. Initialize external integrations
# --------------------------------------------------

tavily_tool = TavilySearchResults(max_results=3)


# --------------------------------------------------
# 2. System Prompt
# --------------------------------------------------

SYSTEM_PROMPT = """
You are a product assistant.

You have access to these tools:

1. get_product_price:
   Retrieves the price using a product name.

2. get_product_availability:
   Checks stock using a product name.

3. calculate_discount:
   Calculates the final price using an original price
   and a discount percentage.

For product questions:
- Use the product name exactly as provided.
- "laptop", "phone", and "headphones" are valid product names.
- Do not ask for a specific model.
- First retrieve the product price and availability.
- After receiving the price, call calculate_discount.
- Use the actual price returned by the price tool.
"""

# --------------------------------------------------
# 3. Tool: Get Order Status
# --------------------------------------------------

@tool
def get_order_status(order_id: str) -> str:
    """Retrieve the current status of an order using its order ID."""

    orders = {
        "ORD101": "Shipped",
        "ORD102": "Processing"
    }

    return orders.get(order_id, "Order not found")


# --------------------------------------------------
# 4. Tool: Search Web using Tavily
# --------------------------------------------------

@tool
def search_web(query: str) -> str:
    """Search the web using the user's query."""

    result = tavily_tool.invoke({"query": query})

    return str(result)


# --------------------------------------------------
# 5. Tool: Get Product Availability
# --------------------------------------------------

@tool
def get_product_availability(product_name: str) -> str:
    """Retrieve the current availability status of a product."""

    products = {
        "laptop": "In Stock",
        "phone": "Out of Stock",
        "headphones": "In Stock"
    }

    result = products.get(product_name, "Product not found")

    return str(result)


# --------------------------------------------------
# 6. Tool: Calculate Discount
# --------------------------------------------------

@tool
def calculate_discount(
    price: float,
    discount_percentage: float
) -> str:
    """Calculate the discount and return the final product price."""

    discounted_amount = price * discount_percentage / 100

    final_price = price - discounted_amount

    return str(final_price)


# --------------------------------------------------
# 7. Tool: Get Random Joke using External API
# --------------------------------------------------


@tool
def get_random_joke() -> str:
    """Retrieve a random joke from an external API."""

    url = "https://official-joke-api.appspot.com/random_joke"

    try:
        response = requests.get(url, timeout=15)
        response.raise_for_status()

        data = response.json()

        setup = data.get("setup")
        punchline = data.get("punchline")

        if not setup or not punchline:
            return "The joke API returned incomplete data."

        joke = f"{setup} {punchline}"

        return joke

    except requests.exceptions.RequestException as error:
        return f"Unable to retrieve a joke right now: {error}"

@tool
def get_product_price(product_name: str) -> str:
    """Retrieve the price of a product."""

    prices = {
        "laptop": 50000,
        "phone": 25000,
        "headphones": 3000
    }

    price = prices.get(product_name.lower())

    if price is None:
        return "Product price not found."

    return str(price)



# --------------------------------------------------
# 8. Create Agent and Register Tools
# --------------------------------------------------

agent = create_deep_agent(
    model=model,
    tools=[
        get_order_status,
        search_web,
        get_product_availability,
        calculate_discount,
        get_random_joke,
        get_product_price
    ],
    system_prompt=SYSTEM_PROMPT
)


# --------------------------------------------------
# 9. Runtime User Query
# --------------------------------------------------

USER_QUESTION = """
Check the laptop availability and calculate its discounted price after 10%.
"""

print("\nQUESTION BEING SENT:", USER_QUESTION)


# --------------------------------------------------
# 10. Invoke Agent
# --------------------------------------------------

result = agent.invoke({
    "messages": [
        {
            "role": "user",
            "content": USER_QUESTION
        }
    ]
})
messages = result["messages"]

# --------------------------------------------------
# 11. Display Agent Execution Messages
# --------------------------------------------------

print("\n========== AGENT EXECUTION ==========\n")
for message in messages:
    print(type(message))
    print(message.content)

print("\n========== END OF EXECUTION ==========\n")

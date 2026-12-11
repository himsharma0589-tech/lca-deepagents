from deepagents import create_deep_agent
from models import sonnet_model as model
from langchain_core.tools import tool
# 1. Product catalogue
products = {
    "laptop": {
        "price": 50000,
        "availability": "In Stock"
    },
    "phone": {
        "price": 25000,
        "availability": "Out of Stock"
    },
    "headphones": {
        "price": 3000,
        "availability": "In Stock"
    },
    "tablet": {
        "price": 18000,
        "availability": "In Stock"
    }
}
# 2. Create a tool
@tool
def get_product_details(product_name: str) -> str:
    """Retrieve the price and availability of a product, using the product name."""
    product = products.get(product_name.lower())
    if product is None:
        return "Product not found."
    return (
        f"Product: {product_name}\n"
        f"Price: {product['price']}\n"
        f"Availability: {product['availability']}"
    )
# 3. Generic system prompt
SYSTEM_PROMPT = """
You are a product assistant.
You have access to get_product_details tool.
For product questions:
- Use the product name exactly as provided.
- Do not ask for a specific model.
- Retrieve the product price and availability.
"""
# 4. Create agent
agent = create_deep_agent(
    model=model,
    tools=[get_product_details],
    system_prompt=SYSTEM_PROMPT,
    debug=True
)
# 5. Invoke agent
response = agent.invoke({
    "messages": [
        {
            "role": "user",
            "content": "What is laptop price?"
        }
    ]
})
# 6. Inspect execution
for message in response["messages"]:
    print("\nMessage type:", type(message).__name__)
    print("Content:", message.content)
    if hasattr(message, "tool_calls"):
        print("Tool calls:", message.tool_calls)

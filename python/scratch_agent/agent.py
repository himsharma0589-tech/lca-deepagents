from deepagents import create_deep_agent
from models import model
from tools import get_product_price

SYSTEM_PROMPT = """
You are a product price assistant.

You have access to the get_product_price tool.

Whenever a user asks for the price of a product,
you MUST call get_product_price.

The tool accepts generic product names such as:
laptop, phone, and headphone.

Do not ask the user for a brand or model.
Use the product name provided in the user's query.
Never invent a price.
"""

agent = create_deep_agent(
    model = model,
    tools =[get_product_price ],
    system_prompt = SYSTEM_PROMPT
)

response = agent.invoke({
    "messages": [
        {
            "role": "user",
            "content": "What is laptop price?"
        }
    ]
})

print(response)



from deepagents import create_deep_agent
from models import model
from database_tools import get_product_details


# 1. system prompt

SYSTEM_PROMPT = """
You are a product assistant with access to a product database.

Whenever a user asks about a product's price or availability,
you must call get_product_details using the product name
mentioned by the user.

Use the information returned by the tool to answer.
Do not guess product details.
"""




# 2. Create agent

agent = create_deep_agent(
    model=model,
    tools=[get_product_details],
    system_prompt=SYSTEM_PROMPT,
    debug=True
)


# 3. Invoke agent

response = agent.invoke({
    "messages": [
        {
            "role": "user",
            "content": "What is laptop price?"
        }
    ]
})


# 4. Inspect execution

for message in response["messages"]:
    print("\nMessage type:", type(message).__name__)
    print("Content:", message.content)

    if hasattr(message, "tool_calls"):
        print("Tool calls:", message.tool_calls)

import random

from mcp.server.fastmcp import FastMCP

from pathlib import Path
from dotenv import load_dotenv

ENV_PATH = Path(__file__).resolve().parent.parent / ".env"
load_dotenv(ENV_PATH)

import os
from tavily import TavilyClient

tavily_client = TavilyClient(
    api_key=os.getenv("TAVILY_API_KEY")
)

mcp = FastMCP("dice", log_level="WARNING")

@mcp.tool()
def roll_dice(sides: int = 6) -> int:
    """Roll a die with the given number of sides and return the result."""
    return random.randint(1, sides)

@mcp.tool()
def add_numbers(a: int, b: int) -> int:
    """Add two numbers and return their sum."""
    return a + b

@mcp.tool()
def web_search(query: str) -> str:
    """Search the web using Tavily and return relevant results."""

    response = tavily_client.search(query)

    return str(response)

@mcp.tool()
def ask_user(
    question: str,
    choices: list[str]
) -> str:
    """Ask the user a clarifying question with a fixed set of choices."""

    return f"No response recorded for: {question}"

@mcp.tool()
def send_email(
    recipient: str,
    subject: str,
    body: str
) -> str:
    """Send an email to the specified recipient."""

    print(f"Sending email to: {recipient}")
    print(f"Subject: {subject}")
    print(f"Body: {body}")

    return "Email sent successfully."

if __name__ == "__main__":
    mcp.run()
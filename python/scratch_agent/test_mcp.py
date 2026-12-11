
import asyncio
import sys
import os
from pathlib import Path

from dotenv import load_dotenv
from langchain_mcp_adapters.client import MultiServerMCPClient
from deepagents import create_deep_agent
from langgraph.checkpoint.memory import MemorySaver
from langgraph.types import Command

from models import model


# 1. Load environment variables
ENV_PATH = Path(__file__).resolve().parent.parent / ".env"
load_dotenv(ENV_PATH)

print("Tracing:", os.getenv("LANGSMITH_TRACING"))


# 2. Configure MCP server
SERVER = Path(__file__).parent / "mcp_server.py"

client = MultiServerMCPClient({
    "dice": {
        "transport": "stdio",
        "command": sys.executable,
        "args": [str(SERVER)],
    }
})


# 3. System prompt
SYSTEM_PROMPT = """
You are an email assistant.

You have access to two important tools:

1. ask_user
2. send_email

Before drafting an email, you MUST call ask_user
to clarify whether the user wants to:
- Apologize for being late
- Ask for a short extension

Use the user's selected response when drafting the email.

After drafting the email, you MUST call send_email.

Never send an email without human approval.
"""


async def main():

    # 4. Discover MCP tools
    tools = await client.get_tools()

    for tool in tools:
        print("\nName:", tool.name)
        print("Description:", tool.description)
        print("Input schema:", tool.args)

    # 5. Create checkpointer
    checkpointer = MemorySaver()

    # 6. Create agent with HITL configuration
    agent = create_deep_agent(
        model=model,
        tools=tools,
        system_prompt=SYSTEM_PROMPT,
        checkpointer=checkpointer,
        interrupt_on={
            "ask_user": {
                "allowed_decisions": ["respond"]
            },
            "send_email": {
                "allowed_decisions": [
                    "approve",
                    "edit",
                    "reject"
                ]
            }
        }
    )

    # 7. Start agent execution
    config = {
        "configurable": {
            "thread_id": "hitl_respond_test_1"
        }
    }

    result = await agent.ainvoke(
        {
            "messages": [
                {
                    "role": "user",
                    "content": (
                        "Email professor.weng@university.edu "
                        "that I'll be late. First ask me whether "
                        "I should apologize or request a short "
                        "extension. Wait for my response before "
                        "drafting the email. Then ask for approval "
                        "before sending it."
                    )
                }
            ]
        },
        config=config
    )

    print("\nInitial agent result:")
    print(result)

    # 8. Human-in-the-Loop review cycle
    while result.get("__interrupt__"):

        pending = result["__interrupt__"][0].value
        decisions = []

        for req in pending["action_requests"]:

            # Handle clarification questions
            if req["name"] == "ask_user":

                question = req["args"]["question"]
                choices = req["args"]["choices"]

                print("\nQuestion from agent:")
                print(question)

                print("\nAvailable choices:")

                for index, choice in enumerate(choices, start=1):
                    print(f"{index}. {choice}")

                selected_index = int(
                    input("\nSelect an option: ")
                )

                if not 1 <= selected_index <= len(choices):
                    raise ValueError("Invalid choice selected.")

                selected = choices[selected_index - 1]

                decisions.append({
                    "type": "respond",
                    "message": selected
                })

            # Handle email approval
            elif req["name"] == "send_email":

                print("\nEmail approval required:")
                print("Arguments:", req["args"])

                choice = input(
                    "\nApprove, edit, or reject? "
                ).strip().lower()

                if choice in ("approve", "yes", "y"):

                    decisions.append({
                        "type": "approve"
                    })

                elif choice in ("edit", "e"):

                    edited_args = dict(req["args"])

                    edited_args["body"] = input(
                        "Enter the revised email body: "
                    )

                    decisions.append({
                        "type": "edit",
                        "edited_action": {
                            "name": req["name"],
                            "args": edited_args
                        }
                    })

                else:

                    decisions.append({
                        "type": "reject",
                        "message": "User rejected this email."
                    })

        # 9. Resume the paused agent
        result = await agent.ainvoke(
            Command(
                resume={
                    "decisions": decisions
                }
            ),
            config=config
        )

        print("\nAgent resumed.")

    # 10. Final result
    print("\nFinal agent result:")
    print(result)


if __name__ == "__main__":
    asyncio.run(main())

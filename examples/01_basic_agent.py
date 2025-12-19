"""
Example 1: Basic Agent
======================
Demonstrates the fundamental building blocks of an agent:
- Model selection
- System instructions
- Running the agent with user input
"""

import asyncio
import os
from dotenv import load_dotenv
from agents import Agent, Runner

# Load environment variables from .env file
load_dotenv()

# Create a simple agent with instructions
agent = Agent(
    name="Assistant",
    instructions="""You are a helpful assistant that answers questions concisely.
    Always be friendly and provide accurate information.
    If you don't know something, say so honestly.""",
    model="gpt-4o-mini",  # Cost-effective model for demos
)


async def main():
    print("=" * 50)
    print("Example 1: Basic Agent")
    print("=" * 50)
    
    # Run the agent with a simple query
    result = await Runner.run(
        agent,
        "What are the three main components of an AI agent?"
    )
    
    print(f"\nUser: What are the three main components of an AI agent?")
    print(f"\nAgent: {result.final_output}")
    print("\n" + "=" * 50)


if __name__ == "__main__":
    asyncio.run(main())

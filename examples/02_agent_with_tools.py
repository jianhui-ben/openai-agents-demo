"""
Example 2: Agent with Tools
===========================
Demonstrates how to give agents capabilities through tools:
- Defining function tools
- Tool schemas and descriptions
- Agent deciding when to use tools
"""

import asyncio
import os
from dotenv import load_dotenv
from agents import Agent, Runner, function_tool

# Load environment variables from .env file
load_dotenv()

# Define tools using the @function_tool decorator
# The docstring becomes the tool description for the model

@function_tool
def get_weather(city: str) -> str:
    """Get the current weather for a city.
    
    Args:
        city: The name of the city to get weather for
    """
    # Simulated weather data
    weather_data = {
        "new york": "Sunny, 72°F (22°C)",
        "london": "Cloudy, 59°F (15°C)", 
        "tokyo": "Rainy, 68°F (20°C)",
        "paris": "Partly cloudy, 64°F (18°C)",
    }
    city_lower = city.lower()
    return weather_data.get(city_lower, f"Weather data not available for {city}")


@function_tool
def calculate(expression: str) -> str:
    """Evaluate a mathematical expression.
    
    Args:
        expression: A mathematical expression to evaluate (e.g., "2 + 2 * 3")
    """
    try:
        # Safe evaluation of math expressions
        allowed_chars = set("0123456789+-*/.() ")
        if not all(c in allowed_chars for c in expression):
            return "Error: Invalid characters in expression"
        result = eval(expression)
        return f"{expression} = {result}"
    except Exception as e:
        return f"Error calculating: {str(e)}"


@function_tool
def search_knowledge_base(query: str) -> str:
    """Search the company knowledge base for information.
    
    Args:
        query: The search query
    """
    # Simulated knowledge base
    kb = {
        "refund": "Refunds are processed within 5-7 business days. Contact support@example.com",
        "shipping": "Standard shipping takes 3-5 days. Express shipping is 1-2 days.",
        "hours": "Customer service is available Mon-Fri, 9 AM - 6 PM EST.",
        "return": "Returns accepted within 30 days with original receipt.",
    }
    
    query_lower = query.lower()
    for key, value in kb.items():
        if key in query_lower:
            return value
    return "No relevant information found. Please contact support for assistance."


# Create an agent with tools
agent = Agent(
    name="ToolAgent",
    instructions="""You are a helpful assistant with access to tools.
    Use the appropriate tool when needed to answer user questions.
    Always explain what you're doing and provide helpful context.""",
    model="gpt-4o-mini",
    tools=[get_weather, calculate, search_knowledge_base],
)


async def main():
    print("=" * 50)
    print("Example 2: Agent with Tools")
    print("=" * 50)
    
    queries = [
        "What's the weather like in Tokyo?",
        "Calculate 15% tip on a $85 bill",
        "What's your refund policy?",
    ]
    
    for query in queries:
        print(f"\nUser: {query}")
        result = await Runner.run(agent, query)
        print(f"Agent: {result.final_output}")
        print("-" * 40)


if __name__ == "__main__":
    asyncio.run(main())

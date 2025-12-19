"""
Example 3: Multi-Agent Handoffs
===============================
Demonstrates agent orchestration patterns:
- Specialized agents for different tasks
- Handoffs between agents
- Triage/router agent pattern
"""

import asyncio
import os
from dotenv import load_dotenv
from agents import Agent, Runner

# Load environment variables from .env file
load_dotenv()

# Specialized agent for technical support
tech_support_agent = Agent(
    name="TechSupport",
    instructions="""You are a technical support specialist.
    Help users with:
    - Software installation issues
    - Bug reports and troubleshooting
    - Technical configuration questions
    
    Be patient and provide step-by-step guidance.
    If the issue is not technical, suggest transferring to another department.""",
    model="gpt-4o-mini",
)

# Specialized agent for billing questions
billing_agent = Agent(
    name="BillingAgent", 
    instructions="""You are a billing specialist.
    Help users with:
    - Invoice questions
    - Payment issues
    - Subscription management
    - Refund requests
    
    Always verify account details before making changes.
    Be empathetic about billing concerns.""",
    model="gpt-4o-mini",
)

# Specialized agent for sales inquiries
sales_agent = Agent(
    name="SalesAgent",
    instructions="""You are a sales representative.
    Help users with:
    - Product information
    - Pricing questions
    - Feature comparisons
    - Upgrade recommendations
    
    Be enthusiastic but not pushy.
    Focus on understanding customer needs.""",
    model="gpt-4o-mini",
)

# Triage agent that routes to specialists
triage_agent = Agent(
    name="TriageAgent",
    instructions="""You are a customer service triage agent.
    Your job is to understand the customer's need and route them to the right specialist.
    
    - Technical issues (bugs, installation, configuration) -> Transfer to TechSupport
    - Billing questions (invoices, payments, refunds) -> Transfer to BillingAgent  
    - Sales inquiries (pricing, features, upgrades) -> Transfer to SalesAgent
    
    Greet the customer warmly and ask clarifying questions if needed.
    Once you understand their need, transfer them to the appropriate agent.""",
    model="gpt-4o-mini",
    handoffs=[tech_support_agent, billing_agent, sales_agent],
)


async def main():
    print("=" * 50)
    print("Example 3: Multi-Agent Handoffs")
    print("=" * 50)
    
    # Test different types of queries
    queries = [
        "I can't install the software on my Mac, it keeps crashing",
        "I was charged twice for my subscription last month",
        "What's the difference between the Pro and Enterprise plans?",
    ]
    
    for query in queries:
        print(f"\nCustomer: {query}")
        print("-" * 40)
        
        result = await Runner.run(triage_agent, query)
        
        # Show which agent handled the request
        print(f"Final Agent: {result.last_agent.name}")
        print(f"Response: {result.final_output}")
        print("=" * 50)


if __name__ == "__main__":
    asyncio.run(main())

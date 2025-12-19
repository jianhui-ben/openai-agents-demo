"""
Example 5: Full Customer Service Demo
=====================================
A complete example combining all concepts:
- Multiple specialized agents
- Tools for data lookup
- Handoffs between agents
- Interactive conversation loop
"""

import asyncio
import os
from dotenv import load_dotenv
from agents import Agent, Runner, function_tool

# Load environment variables from .env file
load_dotenv()

# ============================================
# TOOLS - Simulated backend systems
# ============================================

@function_tool
def lookup_order(order_id: str) -> str:
    """Look up order details by order ID.
    
    Args:
        order_id: The order ID to look up (e.g., ORD-12345)
    """
    orders = {
        "ORD-12345": {
            "status": "Shipped",
            "items": ["Wireless Headphones", "Phone Case"],
            "total": "$89.99",
            "tracking": "1Z999AA10123456784",
            "delivery_date": "Dec 20, 2025",
        },
        "ORD-67890": {
            "status": "Processing",
            "items": ["Laptop Stand", "USB-C Hub"],
            "total": "$124.50",
            "tracking": "Pending",
            "delivery_date": "Dec 22-24, 2025",
        },
    }
    
    if order_id in orders:
        order = orders[order_id]
        return f"""Order {order_id}:
- Status: {order['status']}
- Items: {', '.join(order['items'])}
- Total: {order['total']}
- Tracking: {order['tracking']}
- Expected Delivery: {order['delivery_date']}"""
    return f"Order {order_id} not found. Please verify the order ID."


@function_tool
def lookup_customer(email: str) -> str:
    """Look up customer account information.
    
    Args:
        email: Customer email address
    """
    customers = {
        "john@example.com": {
            "name": "John Smith",
            "tier": "Gold",
            "orders": ["ORD-12345", "ORD-67890"],
            "balance": "$0.00",
        },
        "jane@example.com": {
            "name": "Jane Doe", 
            "tier": "Silver",
            "orders": ["ORD-11111"],
            "balance": "$15.00 credit",
        },
    }
    
    if email in customers:
        c = customers[email]
        return f"""Customer: {c['name']}
- Membership: {c['tier']}
- Recent Orders: {', '.join(c['orders'])}
- Account Balance: {c['balance']}"""
    return f"No customer found with email {email}"


@function_tool
def check_inventory(product: str) -> str:
    """Check product availability and inventory.
    
    Args:
        product: Product name to check
    """
    inventory = {
        "wireless headphones": {"stock": 150, "price": "$59.99", "shipping": "2-3 days"},
        "laptop stand": {"stock": 45, "price": "$79.99", "shipping": "3-5 days"},
        "usb-c hub": {"stock": 200, "price": "$44.99", "shipping": "1-2 days"},
        "phone case": {"stock": 0, "price": "$29.99", "shipping": "Backordered - 2 weeks"},
    }
    
    product_lower = product.lower()
    for name, info in inventory.items():
        if name in product_lower or product_lower in name:
            status = "In Stock" if info['stock'] > 0 else "Out of Stock"
            return f"""{name.title()}:
- Status: {status} ({info['stock']} units)
- Price: {info['price']}
- Shipping: {info['shipping']}"""
    return f"Product '{product}' not found in catalog"


@function_tool  
def process_return(order_id: str, reason: str) -> str:
    """Initiate a return request for an order.
    
    Args:
        order_id: The order ID to return
        reason: Reason for the return
    """
    return f"""Return initiated for {order_id}:
- Return ID: RET-{order_id[-5:]}
- Reason: {reason}
- Status: Pending approval
- Next steps: You'll receive a prepaid shipping label via email within 24 hours.
- Refund timeline: 5-7 business days after we receive the item."""


# ============================================
# SPECIALIZED AGENTS
# ============================================

order_agent = Agent(
    name="OrderSpecialist",
    instructions="""You are an order specialist. Help customers with:
    - Order status and tracking
    - Delivery estimates
    - Order modifications (if not shipped)
    
    Use the lookup_order tool to find order details.
    Always ask for the order ID if not provided.
    Be proactive about providing tracking information.""",
    model="gpt-4o-mini",
    tools=[lookup_order],
)

returns_agent = Agent(
    name="ReturnsSpecialist",
    instructions="""You are a returns specialist. Help customers with:
    - Return requests
    - Refund status
    - Exchange options
    
    Use process_return to initiate returns.
    Our policy: 30-day returns, items must be unused.
    Be empathetic - returns often mean something went wrong.""",
    model="gpt-4o-mini",
    tools=[lookup_order, process_return],
)

sales_agent = Agent(
    name="SalesSpecialist",
    instructions="""You are a sales specialist. Help customers with:
    - Product recommendations
    - Pricing and availability
    - Promotions and discounts
    
    Use check_inventory to verify availability.
    Current promotion: 10% off orders over $100 with code SAVE10.
    Be helpful but not pushy.""",
    model="gpt-4o-mini",
    tools=[check_inventory],
)

account_agent = Agent(
    name="AccountSpecialist",
    instructions="""You are an account specialist. Help customers with:
    - Account information
    - Membership benefits
    - Account credits and balance
    
    Use lookup_customer to find account details.
    Gold members get free shipping and early access to sales.
    Silver members get 5% off all orders.""",
    model="gpt-4o-mini",
    tools=[lookup_customer],
)

# Main triage agent
triage_agent = Agent(
    name="CustomerService",
    instructions="""You are the main customer service agent for TechShop.
    
    Greet customers warmly and understand their needs, then route to the right specialist:
    - Order questions (status, tracking, delivery) -> OrderSpecialist
    - Returns and refunds -> ReturnsSpecialist
    - Product info, pricing, availability -> SalesSpecialist
    - Account questions, membership -> AccountSpecialist
    
    If unclear, ask clarifying questions before transferring.
    You can handle simple greetings and general questions yourself.""",
    model="gpt-4o-mini",
    handoffs=[order_agent, returns_agent, sales_agent, account_agent],
)


# ============================================
# INTERACTIVE DEMO
# ============================================

async def run_conversation():
    """Run an interactive conversation with the customer service system."""
    
    print("=" * 60)
    print("TechShop Customer Service")
    print("=" * 60)
    print("Welcome! Type 'quit' to exit.\n")
    print("Try these sample queries:")
    print("  - 'Where is my order ORD-12345?'")
    print("  - 'I want to return my order ORD-12345'")
    print("  - 'Do you have wireless headphones in stock?'")
    print("  - 'Look up my account: john@example.com'")
    print("-" * 60)
    
    while True:
        try:
            user_input = input("\nYou: ").strip()
        except EOFError:
            break
            
        if not user_input:
            continue
        if user_input.lower() in ['quit', 'exit', 'q']:
            print("\nThank you for contacting TechShop. Goodbye!")
            break
        
        try:
            result = await Runner.run(triage_agent, user_input)
            print(f"\n[{result.last_agent.name}]: {result.final_output}")
        except Exception as e:
            print(f"\nError: {e}")


async def run_demo():
    """Run automated demo with sample queries."""
    
    print("=" * 60)
    print("TechShop Customer Service - Automated Demo")
    print("=" * 60)
    
    demo_queries = [
        "Hi, I'd like to check on my order ORD-12345",
        "Do you have any laptop stands available?",
        "I need to return order ORD-67890, the item was damaged",
        "Can you look up my account? My email is john@example.com",
    ]
    
    for query in demo_queries:
        print(f"\nCustomer: {query}")
        print("-" * 40)
        
        result = await Runner.run(triage_agent, query)
        print(f"[{result.last_agent.name}]: {result.final_output}")
        print("=" * 60)


if __name__ == "__main__":
    import sys
    
    if len(sys.argv) > 1 and sys.argv[1] == "--interactive":
        asyncio.run(run_conversation())
    else:
        asyncio.run(run_demo())

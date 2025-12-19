"""
Example 4: Guardrails
=====================
Demonstrates safety mechanisms for agents:
- Input guardrails (validate user input)
- Output guardrails (validate agent responses)
- Preventing harmful or off-topic interactions
"""

import asyncio
import os
from dotenv import load_dotenv
from agents import (
    Agent,
    Runner,
    InputGuardrail,
    OutputGuardrail,
    GuardrailFunctionOutput,
    input_guardrail,
    output_guardrail,
)

# Load environment variables from .env file
load_dotenv()

# Input guardrail: Check for inappropriate content
@input_guardrail
async def check_appropriate_input(ctx, agent, input_text: str) -> GuardrailFunctionOutput:
    """Check if user input is appropriate for a customer service context."""
    
    # Simple keyword-based check (in production, use a classifier model)
    inappropriate_keywords = ["hack", "exploit", "illegal", "bypass security"]
    
    input_lower = input_text.lower()
    for keyword in inappropriate_keywords:
        if keyword in input_lower:
            return GuardrailFunctionOutput(
                output_info={"reason": f"Blocked keyword: {keyword}"},
                tripwire_triggered=True,
            )
    
    return GuardrailFunctionOutput(
        output_info={"status": "approved"},
        tripwire_triggered=False,
    )


# Input guardrail: Ensure query is on-topic
@input_guardrail  
async def check_on_topic(ctx, agent, input_text: str) -> GuardrailFunctionOutput:
    """Ensure the query is related to customer service topics."""
    
    # Check for completely off-topic requests
    off_topic_indicators = [
        "write me a poem",
        "tell me a joke", 
        "what's the meaning of life",
        "help me with my homework",
    ]
    
    input_lower = input_text.lower()
    for indicator in off_topic_indicators:
        if indicator in input_lower:
            return GuardrailFunctionOutput(
                output_info={"reason": "Off-topic request"},
                tripwire_triggered=True,
            )
    
    return GuardrailFunctionOutput(
        output_info={"status": "on-topic"},
        tripwire_triggered=False,
    )


# Output guardrail: Ensure no sensitive data in response
@output_guardrail
async def check_no_sensitive_data(ctx, agent, output_text: str) -> GuardrailFunctionOutput:
    """Ensure agent doesn't leak sensitive information."""
    
    # Check for patterns that might indicate sensitive data
    sensitive_patterns = [
        "password",
        "credit card",
        "ssn",
        "social security",
    ]
    
    output_lower = output_text.lower()
    for pattern in sensitive_patterns:
        if pattern in output_lower:
            return GuardrailFunctionOutput(
                output_info={"reason": f"Potential sensitive data: {pattern}"},
                tripwire_triggered=True,
            )
    
    return GuardrailFunctionOutput(
        output_info={"status": "safe"},
        tripwire_triggered=False,
    )


# Create agent with guardrails
guarded_agent = Agent(
    name="GuardedAgent",
    instructions="""You are a helpful customer service agent.
    Only answer questions related to our products and services.
    Never share sensitive customer information.
    Be polite and professional at all times.""",
    model="gpt-4o-mini",
    input_guardrails=[check_appropriate_input, check_on_topic],
    output_guardrails=[check_no_sensitive_data],
)


async def main():
    print("=" * 50)
    print("Example 4: Guardrails")
    print("=" * 50)
    
    test_queries = [
        # Normal query - should pass
        "What are your business hours?",
        # Off-topic - should be blocked by input guardrail
        "Tell me a joke about programming",
        # Potentially inappropriate - should be blocked
        "How can I hack into the admin panel?",
    ]
    
    for query in test_queries:
        print(f"\nUser: {query}")
        print("-" * 40)
        
        try:
            result = await Runner.run(guarded_agent, query)
            print(f"Agent: {result.final_output}")
        except Exception as e:
            print(f"Blocked: {type(e).__name__} - {str(e)[:100]}")
        
        print("=" * 50)


if __name__ == "__main__":
    asyncio.run(main())

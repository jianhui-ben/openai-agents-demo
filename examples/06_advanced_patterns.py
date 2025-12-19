"""
Example 6: Advanced Agent Patterns
==================================
Demonstrates advanced patterns from OpenAI's agent guide:
- Context management and memory
- Dynamic tool selection
- Agent reflection and self-correction
- Streaming responses
"""

import asyncio
import os
from dotenv import load_dotenv
from agents import Agent, Runner, function_tool
from typing import Dict, List, Any

# Load environment variables from .env file
load_dotenv()

# ============================================
# CONTEXT MANAGEMENT TOOLS
# ============================================

# Simple in-memory context store
conversation_context: Dict[str, List[Dict[str, Any]]] = {}

@function_tool
def save_context(session_id: str, key: str, value: str) -> str:
    """Save information to conversation context for later retrieval.
    
    Args:
        session_id: Unique identifier for the conversation session
        key: The key to store the information under
        value: The information to store
    """
    if session_id not in conversation_context:
        conversation_context[session_id] = []
    
    conversation_context[session_id].append({
        "key": key,
        "value": value,
        "timestamp": "2024-12-17"  # In real app, use datetime.now()
    })
    
    return f"Saved {key}: {value} for session {session_id}"


@function_tool
def retrieve_context(session_id: str, key: str = None) -> str:
    """Retrieve information from conversation context.
    
    Args:
        session_id: Unique identifier for the conversation session
        key: Optional specific key to retrieve. If None, returns all context.
    """
    if session_id not in conversation_context:
        return f"No context found for session {session_id}"
    
    context = conversation_context[session_id]
    
    if key:
        # Find specific key
        for item in reversed(context):  # Get most recent first
            if item["key"] == key:
                return f"{key}: {item['value']}"
        return f"No value found for key '{key}'"
    else:
        # Return all context
        if not context:
            return "No context stored"
        
        summary = "Conversation context:\n"
        for item in context[-5:]:  # Last 5 items
            summary += f"- {item['key']}: {item['value']}\n"
        return summary


# ============================================
# DYNAMIC TOOL SELECTION
# ============================================

@function_tool
def analyze_user_intent(user_message: str) -> str:
    """Analyze user message to determine intent and suggest appropriate tools.
    
    Args:
        user_message: The user's message to analyze
    """
    message_lower = user_message.lower()
    
    intents = []
    
    if any(word in message_lower for word in ["remember", "save", "store", "note"]):
        intents.append("save_information")
    
    if any(word in message_lower for word in ["what did", "recall", "previous", "earlier"]):
        intents.append("retrieve_information")
    
    if any(word in message_lower for word in ["calculate", "math", "compute", "+"]):
        intents.append("calculation")
    
    if any(word in message_lower for word in ["weather", "temperature", "forecast"]):
        intents.append("weather_query")
    
    if not intents:
        intents.append("general_conversation")
    
    return f"Detected intents: {', '.join(intents)}"


# ============================================
# REFLECTION AND SELF-CORRECTION
# ============================================

@function_tool
def validate_response(response: str, user_query: str) -> str:
    """Validate if a response appropriately addresses the user's query.
    
    Args:
        response: The response to validate
        user_query: The original user query
    """
    issues = []
    
    # Check if response is too short
    if len(response.split()) < 5:
        issues.append("Response may be too brief")
    
    # Check if response addresses the query
    query_words = set(user_query.lower().split())
    response_words = set(response.lower().split())
    
    if len(query_words.intersection(response_words)) < 2:
        issues.append("Response may not address the user's question")
    
    # Check for placeholder text
    if any(placeholder in response.lower() for placeholder in ["todo", "placeholder", "not implemented"]):
        issues.append("Response contains placeholder text")
    
    if issues:
        return f"Validation issues found: {'; '.join(issues)}"
    else:
        return "Response validation passed"


# ============================================
# ADVANCED AGENT WITH MEMORY AND REFLECTION
# ============================================

memory_agent = Agent(
    name="MemoryAgent",
    instructions="""You are an advanced AI assistant with memory and self-reflection capabilities.

    MEMORY MANAGEMENT:
    - Use save_context to remember important information about the user
    - Use retrieve_context to recall previous conversation details
    - Always check context before responding to maintain continuity

    TOOL SELECTION:
    - Use analyze_user_intent to understand what the user needs
    - Select appropriate tools based on the detected intent

    SELF-REFLECTION:
    - After generating a response, use validate_response to check its quality
    - If validation fails, acknowledge the issues and provide a better response

    CONVERSATION FLOW:
    1. Analyze user intent
    2. Check relevant context
    3. Provide response using appropriate tools
    4. Validate your response
    5. Save any new important information

    Be conversational, helpful, and maintain context across interactions.""",
    model="gpt-4o-mini",
    tools=[
        save_context,
        retrieve_context,
        analyze_user_intent,
        validate_response,
    ],
)


# ============================================
# STREAMING SIMULATION
# ============================================

async def simulate_streaming_response(agent: Agent, user_input: str, session_id: str = "demo"):
    """Simulate streaming response by processing in chunks."""
    
    print(f"\n🤖 {agent.name} is thinking...")
    
    # Add session context to the input
    enhanced_input = f"[Session: {session_id}] {user_input}"
    
    # Run the agent
    result = await Runner.run(agent, enhanced_input)
    
    # Simulate streaming by printing response in chunks
    response = result.final_output
    words = response.split()
    
    print(f"\n🤖 {agent.name}: ", end="", flush=True)
    
    for i, word in enumerate(words):
        print(word, end=" ", flush=True)
        if i % 5 == 4:  # Pause every 5 words
            await asyncio.sleep(0.1)
    
    print()  # New line at the end
    return result


# ============================================
# DEMO SCENARIOS
# ============================================

async def demo_memory_and_reflection():
    """Demonstrate memory management and self-reflection."""
    
    print("=" * 60)
    print("Advanced Agent Patterns Demo")
    print("=" * 60)
    
    session_id = "user_123"
    
    # Scenario 1: Initial conversation with memory
    print("\n📝 Scenario 1: Memory Management")
    await simulate_streaming_response(
        memory_agent,
        "Hi, my name is Alice and I'm a software engineer working on AI projects",
        session_id
    )
    
    # Scenario 2: Recall previous information
    print("\n📝 Scenario 2: Context Retrieval")
    await simulate_streaming_response(
        memory_agent,
        "What do you remember about me?",
        session_id
    )
    
    # Scenario 3: Complex query requiring multiple tools
    print("\n📝 Scenario 3: Multi-tool Coordination")
    await simulate_streaming_response(
        memory_agent,
        "I'm working on a new machine learning model. Can you help me remember the key requirements?",
        session_id
    )
    
    # Scenario 4: Self-correction demonstration
    print("\n📝 Scenario 4: Self-Reflection")
    await simulate_streaming_response(
        memory_agent,
        "Give me a very brief answer about quantum computing",
        session_id
    )


async def demo_context_persistence():
    """Show how context persists across multiple interactions."""
    
    print("\n" + "=" * 60)
    print("Context Persistence Demo")
    print("=" * 60)
    
    session_id = "persistent_demo"
    
    conversations = [
        "I'm planning a trip to Japan next month",
        "What should I pack for my trip?",
        "Also, can you recommend some restaurants in Tokyo?",
        "Thanks! One more thing - what's the weather usually like there in January?"
    ]
    
    for i, message in enumerate(conversations, 1):
        print(f"\n💬 Conversation {i}:")
        print(f"User: {message}")
        await simulate_streaming_response(memory_agent, message, session_id)


if __name__ == "__main__":
    async def main():
        await demo_memory_and_reflection()
        await demo_context_persistence()
        
        # Show final context
        print("\n" + "=" * 60)
        print("Final Context Summary")
        print("=" * 60)
        
        for session_id, context in conversation_context.items():
            print(f"\nSession {session_id}:")
            for item in context:
                print(f"  {item['key']}: {item['value']}")
    
    asyncio.run(main())
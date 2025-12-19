# OpenAI Agents SDK Learning Guide

This demo project teaches you how to build AI agents using OpenAI's Agents SDK, covering the key concepts from their practical guide to building agents.

## 🎯 Learning Path

### 1. Start Here: Basic Concepts
**File:** `examples/01_basic_agent.py`

Learn the three fundamental components of any AI agent:
- **Model**: The LLM that powers the agent (we use `gpt-4o-mini`)
- **Instructions**: System prompt that defines the agent's behavior
- **Runner**: How to execute the agent with user input

**Key Takeaway**: Every agent needs these three components to function.

### 2. Adding Capabilities: Function Tools
**File:** `examples/02_agent_with_tools.py`

Discover how to extend agents with custom capabilities:
- Use `@function_tool` decorator to create tools
- Tools give agents access to external data and systems
- The model decides when and how to use tools based on descriptions

**Key Takeaway**: Tools are how agents interact with the real world.

### 3. Agent Orchestration: Multi-Agent Systems
**File:** `examples/03_multi_agent_handoffs.py`

Learn to build systems with multiple specialized agents:
- **Triage Pattern**: Main agent routes to specialists
- **Handoffs**: Agents can transfer conversations to other agents
- **Specialization**: Each agent has a focused domain of expertise

**Key Takeaway**: Complex systems work better with specialized agents than one "do everything" agent.

### 4. Safety First: Guardrails
**File:** `examples/04_guardrails.py`

Implement safety mechanisms for production systems:
- **Input Guardrails**: Validate user input before processing
- **Output Guardrails**: Check agent responses before returning
- **Tripwires**: Block inappropriate or harmful content

**Key Takeaway**: Always implement guardrails for production agent systems.

### 5. Real-World Application: Customer Service
**File:** `examples/05_customer_service_demo.py`

See all concepts combined in a complete system:
- Multiple specialized agents (orders, returns, sales, accounts)
- Rich tool ecosystem (database lookups, business logic)
- Interactive conversation flow
- Realistic business scenarios

**Key Takeaway**: This shows how the patterns scale to real applications.

### 6. Advanced Patterns: Memory & Reflection
**File:** `examples/06_advanced_patterns.py`

Explore sophisticated agent behaviors:
- **Context Management**: Agents remember conversation history
- **Dynamic Tool Selection**: Agents choose tools based on intent
- **Self-Reflection**: Agents validate and improve their responses
- **Streaming**: Real-time response delivery

**Key Takeaway**: Advanced patterns make agents feel more intelligent and responsive.

## 🔧 Core SDK Components

### Agent Class
```python
agent = Agent(
    name="AgentName",           # Identifier for the agent
    instructions="...",         # System prompt defining behavior
    model="gpt-4o-mini",       # OpenAI model to use
    tools=[...],               # Optional function tools
    handoffs=[...],            # Optional other agents to transfer to
    input_guardrails=[...],    # Optional input validation
    output_guardrails=[...]    # Optional output validation
)
```

### Function Tools
```python
@function_tool
def tool_name(param: str) -> str:
    """Description for the model."""
    return result
```

### Running Agents
```python
result = await Runner.run(agent, user_input)
print(result.final_output)      # The agent's response
print(result.last_agent.name)   # Which agent handled it
```

## 🏗️ Architecture Patterns

### 1. Single Agent Pattern
- One agent handles all tasks
- Good for: Simple, focused applications
- Example: Basic chatbot, single-domain assistant

### 2. Triage Pattern
- Main agent routes to specialists
- Good for: Customer service, multi-domain systems
- Example: Our customer service demo

### 3. Sequential Pattern
- Agents work in a pipeline
- Good for: Multi-step workflows
- Example: Research → Analysis → Report generation

### 4. Collaborative Pattern
- Agents work together on complex tasks
- Good for: Creative work, problem-solving
- Example: Writing team (researcher + writer + editor)

## 🛡️ Production Considerations

### Safety & Guardrails
- Always validate user input
- Check agent outputs for sensitive data
- Implement rate limiting and abuse detection
- Monitor for prompt injection attempts

### Performance & Scaling
- Use appropriate model sizes (`gpt-4o-mini` for most tasks)
- Implement caching for repeated queries
- Consider async processing for multiple agents
- Monitor token usage and costs

### Monitoring & Debugging
- Log all agent interactions
- Track which tools are used most
- Monitor handoff patterns
- Measure response quality and user satisfaction

## 🎮 Try It Yourself

### Quick Start
```bash
cd openai-agents-demo
source venv/bin/activate
export OPENAI_API_KEY="your-key-here"

# Run examples in order
python examples/01_basic_agent.py
python examples/02_agent_with_tools.py
# ... continue through all examples
```

### Experiment Ideas
1. **Add New Tools**: Create tools for your specific use case
2. **Modify Instructions**: Change agent personalities and behaviors
3. **Create New Agents**: Build specialists for different domains
4. **Implement Guardrails**: Add safety checks for your context
5. **Build Workflows**: Chain multiple agents together

### Common Patterns to Practice
- **Data Lookup**: Tools that query databases or APIs
- **Content Generation**: Agents that create documents or code
- **Analysis**: Agents that process and summarize information
- **Decision Making**: Agents that evaluate options and recommend actions

## 📚 Next Steps

After mastering these examples:

1. **Read OpenAI's Full Guide**: The official documentation has more advanced patterns
2. **Build Your Own System**: Apply these patterns to your specific use case
3. **Explore Advanced Features**: Function calling, streaming, fine-tuning
4. **Join the Community**: Share your experiences and learn from others

## 🤝 Best Practices

### Agent Design
- Keep instructions clear and specific
- Give agents focused, well-defined roles
- Use examples in instructions when helpful
- Test with edge cases and unexpected inputs

### Tool Development
- Write clear, descriptive docstrings
- Handle errors gracefully
- Keep tools focused on single responsibilities
- Validate tool inputs and outputs

### System Architecture
- Start simple, add complexity gradually
- Plan your handoff strategy early
- Design for observability and debugging
- Consider the user experience throughout

Remember: Great agents are built iteratively. Start with the basics, test thoroughly, and gradually add sophistication as you learn what works for your use case.
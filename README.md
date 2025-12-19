# OpenAI Agents SDK Demo

A hands-on demo project to learn OpenAI's Agents SDK based on their practical guide to building agents.

## Concepts Covered

1. **Basic Agent** - Simple agent with instructions and tools
2. **Tool Usage** - Function tools and how agents use them
3. **Multi-Agent Handoffs** - Agents delegating to specialized agents
4. **Guardrails** - Input/output validation for safety
5. **Tracing** - Debugging and monitoring agent runs

## Setup

```bash
cd openai-agents-demo
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
```

## API Key Setup

The OpenAI API key is already configured in the `.env` file. All examples will automatically load it when you run them.

## Running Examples

```bash
# 1. Basic agent
python examples/01_basic_agent.py

# 2. Agent with tools
python examples/02_agent_with_tools.py

# 3. Multi-agent handoffs
python examples/03_multi_agent_handoffs.py

# 4. Agent with guardrails
python examples/04_guardrails.py

# 5. Full demo - Customer service system
python examples/05_customer_service_demo.py
```

## Project Structure

```
openai-agents-demo/
├── examples/
│   ├── 01_basic_agent.py        # Simple agent basics
│   ├── 02_agent_with_tools.py   # Function tools
│   ├── 03_multi_agent_handoffs.py # Agent delegation
│   ├── 04_guardrails.py         # Safety guardrails
│   └── 05_customer_service_demo.py # Full example
├── requirements.txt
└── README.md
```

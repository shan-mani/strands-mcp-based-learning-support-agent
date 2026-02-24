from strands_tools.calculator import calculator
from config import MATH_PROMPT
from agents.factory import create_agent
from agents.pool import AgentPool


def get_math_agent():
    """Get or create a cached math agent instance with thread-safe pooling."""
    return AgentPool.get_agent(
        agent_key="math_agent",
        factory_func=create_agent,
        prompt=MATH_PROMPT,
        tools=[calculator]
    )

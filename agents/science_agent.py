from strands_tools.mcp_client import mcp_client
from config import SCIENCE_PROMPT
from agents.factory import create_agent
from agents.pool import AgentPool


def get_science_agent():
    """Get or create a cached science agent instance with thread-safe pooling."""
    return AgentPool.get_agent(
        agent_key="science_agent",
        factory_func=create_agent,
        prompt=SCIENCE_PROMPT,
        tools=[mcp_client]
    )

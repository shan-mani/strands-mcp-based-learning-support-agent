from strands_tools.mcp_client import mcp_client
from config import SCIENCE_PROMPT
from agents.factory import create_agent

def get_science_agent():
    """Create a new science agent instance for each call to avoid concurrency issues."""
    return create_agent(SCIENCE_PROMPT, [mcp_client])

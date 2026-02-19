from strands_tools.mcp_client import mcp_client
from config import SEARCH_PROMPT
from agents.factory import create_agent

def get_search_agent():
    """Create a search agent with MCP client tool."""
    return create_agent(SEARCH_PROMPT, [mcp_client])

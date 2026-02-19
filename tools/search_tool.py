import logging
import traceback
from urllib.parse import urlencode
from strands import tool
from agents.search_agent import get_search_agent
from config import SEARCH_ERROR_MSG
from utils import clean_response

logger = logging.getLogger(__name__)

@tool  
def search_tool(query: str) -> str:
    """Search the web using MCP fetch server."""
    logger.info("🔍 search_tool called")
    
    try:
        search_agent = get_search_agent()
        search_url = f"https://html.duckduckgo.com/html/?{urlencode({'q': query})}"
        
        agent_prompt = f"""Use the mcp_client tool to:
1. Connect to MCP server with command="uvx" and args=["mcp-server-fetch"]
2. List available tools
3. Use the fetch tool to get content from: {search_url}
4. Return the search results"""
        
        response = search_agent(agent_prompt)
        text_response = clean_response(str(response))
        
        if text_response:
            return f"SUCCESS: {text_response}"
        
        return f"FAILED: {SEARCH_ERROR_MSG}"
        
    except Exception as e:
        logger.error(f"search_tool error: {str(e)}")
        return f"FAILED: {SEARCH_ERROR_MSG}"

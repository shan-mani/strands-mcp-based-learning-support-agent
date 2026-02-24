import logging
from urllib.parse import urlencode
from strands import tool
from config import SEARCH_ERROR_MSG
from utils import clean_response, validate_query, AgentExecutionError, InvalidInputError, ToolExecutionError

logger = logging.getLogger(__name__)


@tool  
def search_tool(query: str) -> str:
    """Search the web using MCP fetch server."""
    logger.info("🔍 search_tool called")
    
    try:
        # Validate input
        validated_query = validate_query(query, "search query")
        
        # Import here to avoid circular dependency
        from agents.search_agent import get_search_agent
        
        search_agent = get_search_agent()
        search_url = f"https://html.duckduckgo.com/html/?{urlencode({'q': validated_query})}"
        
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
        
    except InvalidInputError as e:
        logger.error(f"Invalid input for search_tool: {e}")
        return f"FAILED: {str(e)}"
    except AgentExecutionError as e:
        logger.error(f"Agent execution error in search_tool: {e}", exc_info=True)
        return f"FAILED: {SEARCH_ERROR_MSG}"
    except Exception as e:
        logger.exception(f"Unexpected error in search_tool: {e}")
        return f"FAILED: An unexpected error occurred. Please try again."

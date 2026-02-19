import logging
from strands import tool
from agents.science_agent import get_science_agent
from config import SCIENCE_ERROR_MSG
from utils import clean_response

logger = logging.getLogger(__name__)

@tool
def science_tool(query: str) -> str:
    """Route science queries to the science specialist agent."""
    logger.info("🔬 science_tool called")
    
    try:
        science_agent = get_science_agent()
        response = science_agent(query)
        text_response = clean_response(str(response))
        
        if text_response:
            return f"SUCCESS: {text_response}"
        
        return f"FAILED: {SCIENCE_ERROR_MSG}"
    except Exception as e:
        logger.error(f"science_tool error: {str(e)}")
        return f"FAILED: {SCIENCE_ERROR_MSG}"

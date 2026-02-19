import logging
import traceback
from strands import tool
from agents.math_agent import get_math_agent
from config import MATH_ERROR_MSG
from utils import clean_response

logger = logging.getLogger(__name__)

@tool
def math_tool(query: str) -> str:
    """Route mathematical queries to the math specialist agent. Returns the calculation result."""
    logger.info("🔢 math_tool called")
    
    try:
        math_agent = get_math_agent()
        response = math_agent(query)
        text_response = clean_response(str(response))
        
        if text_response:
            return f"SUCCESS: {text_response}"
        
        return f"FAILED: {MATH_ERROR_MSG}"
        
    except Exception as e:
        logger.error(f"math_tool error: {str(e)}")
        return f"FAILED: {MATH_ERROR_MSG}"

import logging
from strands import tool
from config import MATH_ERROR_MSG
from utils import clean_response, validate_query, AgentExecutionError, InvalidInputError, ToolExecutionError

logger = logging.getLogger(__name__)


@tool
def math_tool(query: str) -> str:
    """Route mathematical queries to the math specialist agent. Returns the calculation result."""
    logger.info("🔢 math_tool called")
    
    try:
        # Validate input
        validated_query = validate_query(query, "math query")
        
        # Import here to avoid circular dependency
        from agents.math_agent import get_math_agent
        
        math_agent = get_math_agent()
        response = math_agent(validated_query)
        text_response = clean_response(str(response))
        
        if text_response:
            return f"SUCCESS: {text_response}"
        
        return f"FAILED: {MATH_ERROR_MSG}"
        
    except InvalidInputError as e:
        logger.error(f"Invalid input for math_tool: {e}")
        return f"FAILED: {str(e)}"
    except AgentExecutionError as e:
        logger.error(f"Agent execution error in math_tool: {e}", exc_info=True)
        return f"FAILED: {MATH_ERROR_MSG}"
    except Exception as e:
        logger.exception(f"Unexpected error in math_tool: {e}")
        return f"FAILED: An unexpected error occurred. Please try again."

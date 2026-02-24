import logging
from strands import tool
from config import SCIENCE_ERROR_MSG
from utils import clean_response, validate_query, AgentExecutionError, InvalidInputError, ToolExecutionError

logger = logging.getLogger(__name__)


@tool
def science_tool(query: str) -> str:
    """Route science queries to the science specialist agent."""
    logger.info("🔬 science_tool called")
    
    try:
        # Validate input
        validated_query = validate_query(query, "science query")
        
        # Import here to avoid circular dependency
        from agents.science_agent import get_science_agent
        
        science_agent = get_science_agent()
        response = science_agent(validated_query)
        text_response = clean_response(str(response))
        
        if text_response:
            return f"SUCCESS: {text_response}"
        
        return f"FAILED: {SCIENCE_ERROR_MSG}"
        
    except InvalidInputError as e:
        logger.error(f"Invalid input for science_tool: {e}")
        return f"FAILED: {str(e)}"
    except AgentExecutionError as e:
        logger.error(f"Agent execution error in science_tool: {e}", exc_info=True)
        return f"FAILED: {SCIENCE_ERROR_MSG}"
    except Exception as e:
        logger.exception(f"Unexpected error in science_tool: {e}")
        return f"FAILED: An unexpected error occurred. Please try again."

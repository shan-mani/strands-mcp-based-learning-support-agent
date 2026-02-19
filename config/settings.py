import os
import logging

# Model configuration
DEFAULT_MODEL = os.getenv("MODEL_NAME", "amazon.nova-micro-v1:0")

# Logging configuration
LOG_LEVEL = logging.INFO
LOG_FORMAT = '%(levelname)s | %(name)s | %(message)s'

# Error messages
MATH_ERROR_MSG = "I apologize, but I couldn't solve this mathematical problem. Please check if your query is clearly stated or try rephrasing it."
SCIENCE_ERROR_MSG = "I apologize, but I couldn't solve this science problem. Please check if your query is clearly stated or try rephrasing it."
SEARCH_ERROR_MSG = "I apologize, but I couldn't complete the web search. Please try again or rephrase your query."

def setup_logging():
    logging.getLogger("strands").setLevel(LOG_LEVEL)
    logging.basicConfig(
        format=LOG_FORMAT,
        level=LOG_LEVEL,
        handlers=[logging.StreamHandler()]
    )

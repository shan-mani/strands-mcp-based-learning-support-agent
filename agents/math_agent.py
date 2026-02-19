from strands_tools.calculator import calculator
from config import MATH_PROMPT
from agents.factory import create_agent

def get_math_agent():
    """Create a new math agent instance for each call to avoid concurrency issues."""
    return create_agent(MATH_PROMPT, [calculator])

from config import SUPERVISOR_PROMPT
from agents.factory import create_agent

def get_supervisor_agent():
    from tools import math_tool, science_tool, search_tool
    return create_agent(SUPERVISOR_PROMPT, [science_tool, math_tool, search_tool])

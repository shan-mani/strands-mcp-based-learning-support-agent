from typing import List, Any
from config import SUPERVISOR_PROMPT
from agents.factory import create_agent
from agents.pool import AgentPool


def get_supervisor_agent(tools: List[Any] = None):
    """
    Get or create a cached supervisor agent instance.
    
    Args:
        tools: Optional list of tools. If None, imports tools lazily to avoid circular dependency.
        
    Returns:
        Supervisor agent instance
    """
    if tools is None:
        # Lazy import to break circular dependency
        from tools import math_tool, science_tool, search_tool
        tools = [science_tool, math_tool, search_tool]
    
    # Use a factory function that captures the tools
    def create_supervisor():
        return create_agent(SUPERVISOR_PROMPT, tools)
    
    return AgentPool.get_agent(
        agent_key="supervisor_agent",
        factory_func=create_supervisor
    )

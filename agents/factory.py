from typing import List, Optional
from strands import Agent
from config import DEFAULT_MODEL

def create_agent(prompt: str, tools: Optional[List] = None) -> Agent:
    """Factory function to create agents with consistent configuration."""
    return Agent(
        system_prompt=prompt,
        tools=tools or [],
        model=DEFAULT_MODEL,
        callback_handler=None  # Disable streaming output
    )

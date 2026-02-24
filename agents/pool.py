"""Agent instance pool for efficient resource management."""
import threading
from typing import Optional, List, Any
from strands import Agent


class AgentPool:
    """Thread-safe singleton pool for agent instances."""
    
    _instances = {}
    _lock = threading.Lock()
    
    @classmethod
    def get_agent(cls, agent_key: str, factory_func, *args, **kwargs) -> Agent:
        """
        Get or create an agent instance.
        
        Args:
            agent_key: Unique identifier for the agent type
            factory_func: Function to create the agent if it doesn't exist
            *args, **kwargs: Arguments to pass to factory_func
            
        Returns:
            Agent instance
        """
        if agent_key not in cls._instances:
            with cls._lock:
                # Double-check locking pattern
                if agent_key not in cls._instances:
                    cls._instances[agent_key] = factory_func(*args, **kwargs)
        
        return cls._instances[agent_key]
    
    @classmethod
    def clear_pool(cls) -> None:
        """Clear all cached agent instances. Useful for testing."""
        with cls._lock:
            cls._instances.clear()
    
    @classmethod
    def remove_agent(cls, agent_key: str) -> None:
        """Remove a specific agent from the pool."""
        with cls._lock:
            cls._instances.pop(agent_key, None)

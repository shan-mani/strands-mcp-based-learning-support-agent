"""Tool registry to break circular dependencies between agents and tools."""
from typing import Dict, Callable, List, Optional


class ToolRegistry:
    """Central registry for tools to avoid circular imports."""
    
    _tools: Dict[str, Callable] = {}
    
    @classmethod
    def register(cls, name: str, tool: Callable) -> None:
        """Register a tool with the given name."""
        cls._tools[name] = tool
    
    @classmethod
    def get(cls, name: str) -> Optional[Callable]:
        """Get a tool by name."""
        return cls._tools.get(name)
    
    @classmethod
    def get_all(cls, names: List[str]) -> List[Callable]:
        """Get multiple tools by name."""
        return [cls._tools[name] for name in names if name in cls._tools]
    
    @classmethod
    def clear(cls) -> None:
        """Clear all registered tools. Useful for testing."""
        cls._tools.clear()

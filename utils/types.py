"""Structured types for tool responses and error handling."""
from dataclasses import dataclass
from typing import Optional
from enum import Enum


class ToolStatus(Enum):
    """Status codes for tool responses."""
    SUCCESS = "success"
    FAILED = "failed"
    ERROR = "error"


@dataclass
class ToolResponse:
    """Structured response from tool execution."""
    status: ToolStatus
    data: Optional[str] = None
    error: Optional[str] = None
    
    @property
    def success(self) -> bool:
        """Check if the tool execution was successful."""
        return self.status == ToolStatus.SUCCESS
    
    def __str__(self) -> str:
        """Return human-readable response."""
        if self.success:
            return self.data or ""
        return f"FAILED: {self.error or 'Unknown error'}"
    
    @classmethod
    def success_response(cls, data: str) -> "ToolResponse":
        """Create a successful response."""
        return cls(status=ToolStatus.SUCCESS, data=data)
    
    @classmethod
    def failed_response(cls, error: str) -> "ToolResponse":
        """Create a failed response."""
        return cls(status=ToolStatus.FAILED, error=error)
    
    @classmethod
    def error_response(cls, error: str) -> "ToolResponse":
        """Create an error response."""
        return cls(status=ToolStatus.ERROR, error=error)

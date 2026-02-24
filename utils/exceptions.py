"""Custom exceptions for the Learning Support Agent system."""


class AgentError(Exception):
    """Base exception for agent-related errors."""
    pass


class AgentExecutionError(AgentError):
    """Raised when an agent fails to execute a query."""
    pass


class InvalidInputError(AgentError):
    """Raised when input validation fails."""
    pass


class ToolExecutionError(AgentError):
    """Raised when a tool fails to execute."""
    pass

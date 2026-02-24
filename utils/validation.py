"""Input validation utilities."""
from typing import Optional
from utils.exceptions import InvalidInputError


def validate_query(query: Optional[str], param_name: str = "query") -> str:
    """
    Validate and sanitize a query string.
    
    Args:
        query: The query string to validate
        param_name: Name of the parameter for error messages
        
    Returns:
        Cleaned and validated query string
        
    Raises:
        InvalidInputError: If validation fails
    """
    if query is None:
        raise InvalidInputError(f"{param_name} cannot be None")
    
    if not isinstance(query, str):
        raise InvalidInputError(f"{param_name} must be a string, got {type(query).__name__}")
    
    cleaned_query = query.strip()
    
    if not cleaned_query:
        raise InvalidInputError(f"{param_name} cannot be empty")
    
    # Basic length validation (prevent extremely long inputs)
    max_length = 10000
    if len(cleaned_query) > max_length:
        raise InvalidInputError(f"{param_name} exceeds maximum length of {max_length} characters")
    
    return cleaned_query

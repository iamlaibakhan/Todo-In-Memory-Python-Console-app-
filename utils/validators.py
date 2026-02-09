"""
Utility functions for validating input data.
"""


def validate_todo_title(title: str) -> bool:
    """
    Validates that a todo title is a non-empty string after stripping whitespace.
    
    Args:
        title (str): The title to validate
        
    Returns:
        bool: True if the title is valid, False otherwise
    """
    if not isinstance(title, str):
        return False
    
    if not title.strip():
        return False
    
    return True


def validate_todo_id(todo_id: int) -> bool:
    """
    Validates that a todo ID is a positive integer.
    
    Args:
        todo_id (int): The ID to validate
        
    Returns:
        bool: True if the ID is valid, False otherwise
    """
    if not isinstance(todo_id, int):
        return False
    
    if todo_id <= 0:
        return False
    
    return True


def validate_completion_status(completed: bool) -> bool:
    """
    Validates that a completion status is a boolean value.
    
    Args:
        completed (bool): The completion status to validate
        
    Returns:
        bool: True if the status is valid, False otherwise
    """
    return isinstance(completed, bool)


def sanitize_input(input_str: str) -> str:
    """
    Sanitizes input string by stripping leading/trailing whitespace.
    
    Args:
        input_str (str): The input string to sanitize
        
    Returns:
        str: The sanitized string
    """
    if not isinstance(input_str, str):
        return input_str
    
    return input_str.strip()


def validate_and_sanitize_title(title: str) -> str:
    """
    Validates and sanitizes a todo title.
    
    Args:
        title (str): The title to validate and sanitize
        
    Returns:
        str: The sanitized title
        
    Raises:
        ValueError: If the title is invalid
    """
    if not validate_todo_title(title):
        raise ValueError(f"Invalid title: '{title}'. Title must be a non-empty string.")
    
    return sanitize_input(title)
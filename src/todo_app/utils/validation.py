"""
Input validation utilities for the todo application.
This module contains functions for validating user input.
"""


def validate_task_description(description: str) -> bool:
    """
    Validate that a task description is not empty or None.

    Args:
        description (str): The task description to validate

    Returns:
        bool: True if valid, False otherwise
    """
    if not description:
        return False
    if not isinstance(description, str):
        return False
    if not description.strip():
        return False
    return True


def validate_task_index(index: str, max_index: int) -> tuple[bool, int]:
    """
    Validate that a task index is a valid integer within the expected range.

    Args:
        index (str): The index string to validate
        max_index (int): The maximum valid index

    Returns:
        tuple[bool, int]: (is_valid, parsed_index) where is_valid is True if valid
    """
    try:
        parsed_index = int(index)
        if 1 <= parsed_index <= max_index:
            return True, parsed_index
        else:
            return False, 0
    except ValueError:
        return False, 0


def validate_non_negative_number(value: str) -> tuple[bool, int]:
    """
    Validate that a value is a non-negative integer.

    Args:
        value (str): The value string to validate

    Returns:
        tuple[bool, int]: (is_valid, parsed_value) where is_valid is True if valid
    """
    try:
        parsed_value = int(value)
        if parsed_value >= 0:
            return True, parsed_value
        else:
            return False, 0
    except ValueError:
        return False, 0
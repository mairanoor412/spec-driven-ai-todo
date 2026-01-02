"""
Input validation utilities for the todo application.

This module provides validation functions for various input types
to ensure data integrity and proper error handling.
"""

from datetime import datetime
from typing import Optional
import re
from ..models.priority import Priority


def validate_task_title(title: str) -> bool:
    """
    Validate a task title.

    Args:
        title: The title to validate

    Returns:
        bool: True if valid, False otherwise
    """
    if not title or not isinstance(title, str):
        return False
    if len(title) < 1 or len(title) > 200:
        return False
    return True


def validate_task_description(description: str) -> bool:
    """
    Validate a task description.

    Args:
        description: The description to validate

    Returns:
        bool: True if valid, False otherwise
    """
    if description is None:
        return True  # Description is optional
    if not isinstance(description, str):
        return False
    if len(description) > 1000:
        return False
    return True


def validate_task_tags(tags: list) -> bool:
    """
    Validate a list of task tags.

    Args:
        tags: The list of tags to validate

    Returns:
        bool: True if valid, False otherwise
    """
    if tags is None:
        return True  # Tags are optional
    if not isinstance(tags, list):
        return False
    if len(tags) > 10:
        return False
    for tag in tags:
        if not isinstance(tag, str) or len(tag) < 1 or len(tag) > 50:
            return False
    return True


def validate_priority(priority: str) -> bool:
    """
    Validate a priority string.

    Args:
        priority: The priority string to validate

    Returns:
        bool: True if valid, False otherwise
    """
    try:
        Priority.from_string(priority)
        return True
    except ValueError:
        return False


def validate_task_id(task_id: str) -> bool:
    """
    Validate a task ID.

    Args:
        task_id: The task ID to validate

    Returns:
        bool: True if valid, False otherwise
    """
    if not task_id or not isinstance(task_id, str):
        return False
    # Basic check: task ID should be a non-empty string
    return len(task_id) > 0


def validate_date_string(date_str: str) -> Optional[datetime]:
    """
    Validate and parse a date string in various formats.

    Args:
        date_str: The date string to validate and parse

    Returns:
        datetime: Parsed datetime object if valid, None otherwise
    """
    if not date_str or not isinstance(date_str, str):
        return None

    # List of supported date formats
    formats = [
        "%Y-%m-%d %H:%M",  # 2026-01-02 15:30
        "%Y-%m-%d",        # 2026-01-02
        "%m/%d/%Y %H:%M",  # 01/02/2026 15:30
        "%m/%d/%Y",        # 01/02/2026
        "%d/%m/%Y %H:%M",  # 02/01/2026 15:30
        "%d/%m/%Y",        # 02/01/2026
    ]

    for fmt in formats:
        try:
            parsed_date = datetime.strptime(date_str, fmt)
            # Check if the date is in the future
            if parsed_date < datetime.now():
                continue  # Try next format
            return parsed_date
        except ValueError:
            continue

    return None


def validate_recurrence_pattern(pattern: str) -> bool:
    """
    Validate a recurrence pattern.

    Args:
        pattern: The recurrence pattern to validate

    Returns:
        bool: True if valid, False otherwise
    """
    if not pattern or not isinstance(pattern, str):
        return False
    return pattern.lower() in ['daily', 'weekly', 'custom']


def validate_recurrence_interval(interval: int) -> bool:
    """
    Validate a recurrence interval.

    Args:
        interval: The recurrence interval to validate

    Returns:
        bool: True if valid, False otherwise
    """
    if not isinstance(interval, int):
        return False
    return interval > 0


def validate_tag(tag: str) -> bool:
    """
    Validate a single tag.

    Args:
        tag: The tag to validate

    Returns:
        bool: True if valid, False otherwise
    """
    if not tag or not isinstance(tag, str):
        return False
    if len(tag) < 1 or len(tag) > 50:
        return False
    return True


def sanitize_input(input_str: str) -> str:
    """
    Sanitize input string by removing potentially harmful characters.

    Args:
        input_str: The input string to sanitize

    Returns:
        str: Sanitized string
    """
    if not input_str or not isinstance(input_str, str):
        return ""
    # Remove potentially harmful characters, keeping alphanumeric and common punctuation
    sanitized = re.sub(r'[<>"\']', '', input_str)
    return sanitized.strip()


def validate_search_keyword(keyword: str) -> bool:
    """
    Validate a search keyword.

    Args:
        keyword: The search keyword to validate

    Returns:
        bool: True if valid, False otherwise
    """
    if not keyword or not isinstance(keyword, str):
        return False
    # Basic validation: non-empty and reasonable length
    return 1 <= len(keyword) <= 100
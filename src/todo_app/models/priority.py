"""
Priority enumeration for tasks.

This module defines the priority levels that can be assigned to tasks
in the todo application.
"""

from enum import Enum


class Priority(Enum):
    """
    Enum representing task priority levels.

    Attributes:
        HIGH: High priority tasks
        MEDIUM: Medium priority tasks (default)
        LOW: Low priority tasks
    """
    HIGH = "high"
    MEDIUM = "medium"
    LOW = "low"

    @classmethod
    def from_string(cls, value: str) -> 'Priority':
        """
        Create a Priority enum from a string value.

        Args:
            value: String representation of priority (case-insensitive)

        Returns:
            Priority: The corresponding Priority enum value

        Raises:
            ValueError: If the string doesn't match any priority level
        """
        value = value.lower().strip()
        for priority in cls:
            if priority.value == value:
                return priority
        raise ValueError(f"Invalid priority value: {value}")

    def __str__(self) -> str:
        """Return string representation of the priority."""
        return self.value
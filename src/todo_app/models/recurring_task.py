"""
Recurring Task model representing a recurring todo item.

This module defines the RecurringTask data model with all required fields
and validation logic according to the specification.
"""

from datetime import datetime
from typing import Optional


class RecurringTask:
    """
    Represents a recurring task with scheduling information.

    Attributes:
        task_id: Reference to the original task ID
        pattern: Recurrence pattern (daily, weekly, custom)
        interval: Interval for custom patterns (e.g., every 3 days)
        ends_on: Optional end date for recurrence
        occurrence_count: Number of occurrences created (for tracking)
    """

    def __init__(
        self,
        task_id: str,
        pattern: str,
        interval: Optional[int] = None,
        ends_on: Optional[datetime] = None,
        occurrence_count: int = 0
    ):
        """
        Initialize a RecurringTask instance.

        Args:
            task_id: Reference to the original task ID
            pattern: Recurrence pattern (daily, weekly, or custom)
            interval: Interval for custom patterns (positive integer for custom)
            ends_on: Optional end date for recurrence
            occurrence_count: Number of occurrences created (default: 0)

        Raises:
            ValueError: If any field validation fails
        """
        # Validate and set task ID
        if not task_id or not isinstance(task_id, str):
            raise ValueError("Task ID must be a non-empty string")
        self.task_id = task_id

        # Validate and set pattern
        self._validate_pattern(pattern)
        self.pattern = pattern.lower()

        # Validate and set interval if provided
        if interval is not None:
            self._validate_interval(interval)
        self.interval = interval

        # Validate and set ends_on if provided
        if ends_on is not None:
            self._validate_ends_on(ends_on)
        self.ends_on = ends_on

        # Set occurrence count
        if not isinstance(occurrence_count, int) or occurrence_count < 0:
            raise ValueError("Occurrence count must be a non-negative integer")
        self.occurrence_count = occurrence_count

    def _validate_pattern(self, pattern: str) -> None:
        """Validate recurrence pattern."""
        if not pattern or not isinstance(pattern, str):
            raise ValueError("Pattern must be a non-empty string")
        pattern = pattern.lower()
        valid_patterns = ['daily', 'weekly', 'custom']
        if pattern not in valid_patterns:
            raise ValueError(f"Pattern must be one of: {', '.join(valid_patterns)}")

    def _validate_interval(self, interval: int) -> None:
        """Validate interval for custom patterns."""
        if not isinstance(interval, int):
            raise ValueError("Interval must be an integer")
        if interval <= 0:
            raise ValueError("Interval must be a positive integer")

    def _validate_ends_on(self, ends_on: datetime) -> None:
        """Validate ends_on date."""
        if not isinstance(ends_on, datetime):
            raise ValueError("Ends on must be a datetime object")

    def should_recur(self, current_time: datetime) -> bool:
        """
        Determine if this recurring task should create a new occurrence.

        Args:
            current_time: Current time to check against

        Returns:
            bool: True if a new occurrence should be created
        """
        # Check if there's an end date and we've passed it
        if self.ends_on and current_time > self.ends_on:
            return False

        # For now, just return True - the actual recurrence logic will be
        # implemented in the RecurringService
        return True

    def next_occurrence(self, last_occurrence: datetime) -> datetime:
        """
        Calculate the next occurrence based on the recurrence pattern.

        Args:
            last_occurrence: The time of the last occurrence

        Returns:
            datetime: The time of the next occurrence
        """
        if self.pattern == 'daily':
            return last_occurrence.replace(day=last_occurrence.day + 1)
        elif self.pattern == 'weekly':
            return last_occurrence.replace(day=last_occurrence.day + 7)
        elif self.pattern == 'custom' and self.interval:
            return last_occurrence.replace(day=last_occurrence.day + self.interval)
        else:
            raise ValueError(f"Invalid recurrence pattern: {self.pattern}")

    def to_dict(self) -> dict:
        """
        Convert the recurring task to a dictionary representation.

        Returns:
            dict: Dictionary representation of the recurring task
        """
        return {
            'task_id': self.task_id,
            'pattern': self.pattern,
            'interval': self.interval,
            'ends_on': self.ends_on.isoformat() if self.ends_on else None,
            'occurrence_count': self.occurrence_count
        }

    def __str__(self) -> str:
        """Return string representation of the recurring task."""
        return f"RecurringTask({self.task_id}): {self.pattern}{' every ' + str(self.interval) + ' days' if self.interval else ''}"
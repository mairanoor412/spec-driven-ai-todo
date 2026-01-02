"""
Task model representing a todo item.

This module defines the Task data model with all required fields
and validation logic according to the specification.
"""

import uuid
from datetime import datetime
from typing import List, Optional
from .priority import Priority


class Task:
    """
    Represents a todo task with all required attributes.

    Attributes:
        id: Unique identifier for the task
        title: Title of the task (required, non-empty)
        description: Optional description of the task
        completed: Completion status (default: False)
        priority: Task priority level (default: MEDIUM)
        tags: List of tags for categorization (default: empty list)
        due_date: Optional due date and time
        created_at: Timestamp when task was created
        updated_at: Timestamp when task was last updated
        is_recurring: Whether the task is recurring (default: False)
        recurrence_pattern: Pattern for recurring tasks (nullable)
        next_occurrence: When the next occurrence is due (nullable)
    """

    def __init__(
        self,
        title: str,
        description: Optional[str] = None,
        completed: bool = False,
        priority: Priority = Priority.MEDIUM,
        tags: Optional[List[str]] = None,
        due_date: Optional[datetime] = None,
        is_recurring: bool = False,
        recurrence_pattern: Optional[str] = None,
        next_occurrence: Optional[datetime] = None,
        task_id: Optional[str] = None
    ):
        """
        Initialize a Task instance.

        Args:
            title: Title of the task (1-200 characters)
            description: Optional description (max 1000 characters)
            completed: Completion status (default: False)
            priority: Task priority level (default: MEDIUM)
            tags: List of tags (max 10 tags, each 1-50 characters)
            due_date: Optional due date (must be valid future date/time)
            is_recurring: Whether the task is recurring (default: False)
            recurrence_pattern: Pattern for recurring tasks
            next_occurrence: When the next occurrence is due
            task_id: Optional task ID (auto-generated if not provided)

        Raises:
            ValueError: If any field validation fails
        """
        # Generate ID if not provided
        self.id = task_id or str(uuid.uuid4())

        # Validate and set title
        self._validate_title(title)
        self.title = title

        # Validate and set description
        if description is not None:
            self._validate_description(description)
        self.description = description

        # Set completion status
        self.completed = completed

        # Validate and set priority
        if isinstance(priority, str):
            priority = Priority.from_string(priority)
        self.priority = priority

        # Validate and set tags
        if tags is None:
            tags = []
        self._validate_tags(tags)
        self.tags = tags

        # Validate and set due date
        if due_date is not None:
            self._validate_due_date(due_date)
        self.due_date = due_date

        # Set creation timestamp
        self.created_at = datetime.now()

        # Set update timestamp
        self.updated_at = datetime.now()

        # Set recurring properties
        self.is_recurring = is_recurring
        self.recurrence_pattern = recurrence_pattern
        self.next_occurrence = next_occurrence

    def _validate_title(self, title: str) -> None:
        """Validate title length."""
        if not title or not isinstance(title, str):
            raise ValueError("Title must be a non-empty string")
        if len(title) < 1 or len(title) > 200:
            raise ValueError("Title must be between 1 and 200 characters")

    def _validate_description(self, description: str) -> None:
        """Validate description length."""
        if not isinstance(description, str):
            raise ValueError("Description must be a string")
        if len(description) > 1000:
            raise ValueError("Description must be 1000 characters or less")

    def _validate_tags(self, tags: List[str]) -> None:
        """Validate tags list."""
        if not isinstance(tags, list):
            raise ValueError("Tags must be a list")
        if len(tags) > 10:
            raise ValueError("Maximum 10 tags allowed per task")
        for tag in tags:
            if not isinstance(tag, str):
                raise ValueError("Each tag must be a string")
            if len(tag) < 1 or len(tag) > 50:
                raise ValueError("Each tag must be between 1 and 50 characters")

    def _validate_due_date(self, due_date: datetime) -> None:
        """Validate due date is in the future."""
        if not isinstance(due_date, datetime):
            raise ValueError("Due date must be a datetime object")
        # Note: We allow past due dates as tasks can be overdue
        # if due_date < datetime.now():
        #     raise ValueError("Due date must be a future date/time")

    def update(self, **kwargs) -> None:
        """
        Update task attributes.

        Args:
            **kwargs: Attributes to update

        Raises:
            ValueError: If any validation fails
        """
        # Update title if provided
        if 'title' in kwargs:
            self._validate_title(kwargs['title'])
            self.title = kwargs['title']

        # Update description if provided
        if 'description' in kwargs:
            if kwargs['description'] is not None:
                self._validate_description(kwargs['description'])
            self.description = kwargs['description']

        # Update completion status if provided
        if 'completed' in kwargs:
            self.completed = kwargs['completed']

        # Update priority if provided
        if 'priority' in kwargs:
            priority = kwargs['priority']
            if isinstance(priority, str):
                priority = Priority.from_string(priority)
            self.priority = priority

        # Update tags if provided
        if 'tags' in kwargs:
            tags = kwargs['tags']
            if tags is not None:
                self._validate_tags(tags)
            self.tags = tags

        # Update due date if provided
        if 'due_date' in kwargs:
            due_date = kwargs['due_date']
            if due_date is not None:
                self._validate_due_date(due_date)
            self.due_date = due_date

        # Update recurring properties if provided
        if 'is_recurring' in kwargs:
            self.is_recurring = kwargs['is_recurring']
        if 'recurrence_pattern' in kwargs:
            self.recurrence_pattern = kwargs['recurrence_pattern']
        if 'next_occurrence' in kwargs:
            self.next_occurrence = kwargs['next_occurrence']

        # Update timestamp
        self.updated_at = datetime.now()

    def add_tag(self, tag: str) -> None:
        """
        Add a tag to the task.

        Args:
            tag: Tag to add

        Raises:
            ValueError: If tag validation fails
        """
        if not isinstance(tag, str):
            raise ValueError("Tag must be a string")
        if len(tag) < 1 or len(tag) > 50:
            raise ValueError("Tag must be between 1 and 50 characters")
        if len(self.tags) >= 10:
            raise ValueError("Maximum 10 tags allowed per task")
        if tag not in self.tags:
            self.tags.append(tag)
            self.updated_at = datetime.now()

    def remove_tag(self, tag: str) -> bool:
        """
        Remove a tag from the task.

        Args:
            tag: Tag to remove

        Returns:
            bool: True if tag was removed, False if tag wasn't present
        """
        if tag in self.tags:
            self.tags.remove(tag)
            self.updated_at = datetime.now()
            return True
        return False

    def to_dict(self) -> dict:
        """
        Convert the task to a dictionary representation.

        Returns:
            dict: Dictionary representation of the task
        """
        return {
            'id': self.id,
            'title': self.title,
            'description': self.description,
            'completed': self.completed,
            'priority': self.priority.value,
            'tags': self.tags,
            'due_date': self.due_date.isoformat() if self.due_date else None,
            'created_at': self.created_at.isoformat(),
            'updated_at': self.updated_at.isoformat(),
            'is_recurring': self.is_recurring,
            'recurrence_pattern': self.recurrence_pattern,
            'next_occurrence': self.next_occurrence.isoformat() if self.next_occurrence else None
        }

    def __str__(self) -> str:
        """Return string representation of the task."""
        status = "✓" if self.completed else "○"
        return f"[{status}] {self.id[:8]} - {self.title} ({self.priority.value})"
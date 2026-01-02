"""
Recurring Task Service for managing recurring tasks.

This service handles the creation, scheduling, and management of recurring tasks.
"""

from datetime import datetime
from typing import Dict, List, Optional
from ..models.task import Task
from ..models.recurring_task import RecurringTask
from .task_service import TaskService


class RecurringService:
    """
    Service class for managing recurring tasks.

    Handles the creation, scheduling, and management of recurring tasks.
    """

    def __init__(self, task_service: TaskService):
        """
        Initialize the RecurringService.

        Args:
            task_service: The main TaskService instance to interact with tasks
        """
        self.task_service = task_service
        self._recurring_tasks: Dict[str, RecurringTask] = {}

    def create_recurring_task(self, original_task: Task) -> Optional[Task]:
        """
        Create a recurring task based on an original task.

        Args:
            original_task: The original task to make recurring

        Returns:
            Task: The created recurring task if successful, None otherwise
        """
        if not original_task.is_recurring or not original_task.recurrence_pattern:
            return None

        # Create a RecurringTask object to track this recurring task
        recurring_task = RecurringTask(
            task_id=original_task.id,
            pattern=original_task.recurrence_pattern
        )

        # Store the recurring task
        self._recurring_tasks[original_task.id] = recurring_task

        return original_task

    def handle_task_completion(self, task_id: str) -> Optional[Task]:
        """
        Handle the completion of a recurring task by creating a new instance.

        Args:
            task_id: ID of the completed task

        Returns:
            Task: New task instance if the original was recurring, None otherwise
        """
        task = self.task_service.get_task(task_id)
        if not task or not task.is_recurring:
            return None

        # Check if this task is recurring
        if task_id in self._recurring_tasks:
            recurring_task = self._recurring_tasks[task_id]

            # Create a new task based on the original
            new_task = Task(
                title=task.title,
                description=task.description,
                priority=task.priority,
                tags=task.tags,
                due_date=task.due_date,
                is_recurring=True,
                recurrence_pattern=task.recurrence_pattern
            )

            # Add the new task to the task service
            created_task = self.task_service.add_task(
                title=new_task.title,
                description=new_task.description,
                priority=new_task.priority,
                tags=new_task.tags,
                due_date=new_task.due_date,
                is_recurring=True,
                recurrence_pattern=new_task.recurrence_pattern
            )

            # Update the occurrence count
            recurring_task.occurrence_count += 1

            return created_task

        return None

    def get_recurring_task(self, task_id: str) -> Optional[RecurringTask]:
        """
        Get a recurring task by its original task ID.

        Args:
            task_id: ID of the original task

        Returns:
            RecurringTask: The recurring task if found, None otherwise
        """
        return self._recurring_tasks.get(task_id)

    def list_recurring_tasks(self) -> List[RecurringTask]:
        """
        List all recurring tasks.

        Returns:
            List[RecurringTask]: List of all recurring tasks
        """
        return list(self._recurring_tasks.values())

    def remove_recurring_task(self, task_id: str) -> bool:
        """
        Remove a recurring task definition.

        Args:
            task_id: ID of the original task

        Returns:
            bool: True if removed, False if not found
        """
        if task_id in self._recurring_tasks:
            del self._recurring_tasks[task_id]
            return True
        return False

    def schedule_next_occurrence(self, task_id: str, current_time: datetime) -> Optional[Task]:
        """
        Schedule the next occurrence of a recurring task if needed.

        Args:
            task_id: ID of the original task
            current_time: Current time to check against

        Returns:
            Task: New task instance if scheduled, None otherwise
        """
        recurring_task = self.get_recurring_task(task_id)
        if not recurring_task:
            return None

        # Check if this recurring task should create a new occurrence
        if recurring_task.should_recur(current_time):
            original_task = self.task_service.get_task(task_id)
            if not original_task:
                return None

            # Create a new task based on the original
            new_task = Task(
                title=original_task.title,
                description=original_task.description,
                priority=original_task.priority,
                tags=original_task.tags,
                due_date=original_task.due_date,
                is_recurring=True,
                recurrence_pattern=original_task.recurrence_pattern
            )

            # Add the new task to the task service
            created_task = self.task_service.add_task(
                title=new_task.title,
                description=new_task.description,
                priority=new_task.priority,
                tags=new_task.tags,
                due_date=new_task.due_date,
                is_recurring=True,
                recurrence_pattern=new_task.recurrence_pattern
            )

            # Update the occurrence count
            recurring_task.occurrence_count += 1

            return created_task

        return None

    def update_recurring_task(self, task_id: str, **kwargs) -> Optional[RecurringTask]:
        """
        Update a recurring task definition.

        Args:
            task_id: ID of the original task
            **kwargs: Attributes to update

        Returns:
            RecurringTask: Updated recurring task if found, None otherwise
        """
        recurring_task = self.get_recurring_task(task_id)
        if not recurring_task:
            return None

        # Update attributes if provided
        if 'pattern' in kwargs:
            recurring_task.pattern = kwargs['pattern']
        if 'interval' in kwargs:
            recurring_task.interval = kwargs['interval']
        if 'ends_on' in kwargs:
            recurring_task.ends_on = kwargs['ends_on']

        return recurring_task
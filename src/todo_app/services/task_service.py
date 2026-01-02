"""
Task Service for managing tasks in memory.

This service provides all core task operations using in-memory storage
as required by the specification.
"""

from datetime import datetime
from typing import Dict, List, Optional
from ..models.task import Task
from ..models.priority import Priority


class TaskService:
    """
    Service class for managing tasks with in-memory storage.

    Provides all core task operations: add, update, delete, list, complete, etc.
    """

    def __init__(self):
        """Initialize the TaskService with in-memory storage."""
        # Primary storage: dictionary mapping task ID to Task object
        self._tasks: Dict[str, Task] = {}

        # Secondary indexes for efficient filtering/sorting
        self._tasks_by_status: Dict[bool, List[str]] = {True: [], False: []}
        self._tasks_by_priority: Dict[Priority, List[str]] = {
            Priority.HIGH: [],
            Priority.MEDIUM: [],
            Priority.LOW: []
        }
        self._tasks_by_tag: Dict[str, List[str]] = {}
        self._tasks_by_due_date: List[str] = []

    def add_task(self, title: str, description: Optional[str] = None,
                 priority: Priority = Priority.MEDIUM,
                 tags: Optional[List[str]] = None,
                 due_date: Optional[datetime] = None,
                 is_recurring: bool = False,
                 recurrence_pattern: Optional[str] = None) -> Task:
        """
        Add a new task to the service.

        Args:
            title: Task title (required)
            description: Optional task description
            priority: Task priority level (default: MEDIUM)
            tags: Optional list of tags
            due_date: Optional due date
            is_recurring: Whether the task is recurring
            recurrence_pattern: Pattern for recurring tasks

        Returns:
            Task: The created task object

        Raises:
            ValueError: If task validation fails
        """
        task = Task(
            title=title,
            description=description,
            priority=priority,
            tags=tags,
            due_date=due_date,
            is_recurring=is_recurring,
            recurrence_pattern=recurrence_pattern
        )

        # Add to primary storage
        self._tasks[task.id] = task

        # Add to secondary indexes
        self._add_to_indexes(task)

        return task

    def get_task(self, task_id: str) -> Optional[Task]:
        """
        Get a task by its ID.

        Args:
            task_id: The ID of the task to retrieve

        Returns:
            Task: The task object if found, None otherwise
        """
        if not task_id:
            raise ValueError("Task ID cannot be empty")
        return self._tasks.get(task_id)

    def update_task(self, task_id: str, **kwargs) -> Optional[Task]:
        """
        Update a task with the provided attributes.

        Args:
            task_id: ID of the task to update
            **kwargs: Attributes to update

        Returns:
            Task: The updated task if found, None if not found
        """
        task = self.get_task(task_id)
        if not task:
            return None

        # Remove task from indexes before updating
        self._remove_from_indexes(task)

        # Update the task
        task.update(**kwargs)

        # Add back to indexes after updating
        self._add_to_indexes(task)

        return task

    def delete_task(self, task_id: str) -> bool:
        """
        Delete a task by its ID.

        Args:
            task_id: ID of the task to delete

        Returns:
            bool: True if task was deleted, False if not found
        """
        task = self.get_task(task_id)
        if not task:
            return False

        # Remove from all indexes
        self._remove_from_indexes(task)

        # Remove from primary storage
        del self._tasks[task_id]

        return True

    def list_tasks(self,
                   status: Optional[bool] = None,
                   priority: Optional[Priority] = None,
                   tag: Optional[str] = None,
                   sort_by: Optional[str] = None) -> List[Task]:
        """
        List tasks with optional filtering and sorting.

        Args:
            status: Filter by completion status (True=completed, False=incomplete, None=all)
            priority: Filter by priority level
            tag: Filter by specific tag
            sort_by: Sort by 'priority', 'due_date', 'title', or 'created_at'

        Returns:
            List[Task]: List of tasks matching the criteria
        """
        # Start with all task IDs
        task_ids = set(self._tasks.keys())

        # Apply status filter
        if status is not None:
            task_ids &= set(self._tasks_by_status[status])

        # Apply priority filter
        if priority is not None:
            task_ids &= set(self._tasks_by_priority[priority])

        # Apply tag filter
        if tag is not None and tag in self._tasks_by_tag:
            task_ids &= set(self._tasks_by_tag[tag])

        # Get the actual task objects
        tasks = [self._tasks[tid] for tid in task_ids]

        # Apply sorting
        if sort_by == 'priority':
            tasks.sort(key=lambda t: t.priority.value)
        elif sort_by == 'due_date':
            tasks.sort(key=lambda t: (t.due_date is None, t.due_date))
        elif sort_by == 'title':
            tasks.sort(key=lambda t: t.title.lower())
        elif sort_by == 'created_at':
            tasks.sort(key=lambda t: t.created_at)

        return tasks

    def complete_task(self, task_id: str, completed: bool = True) -> Optional[Task]:
        """
        Mark a task as complete or incomplete.

        Args:
            task_id: ID of the task to update
            completed: Whether the task should be marked as completed (default: True)

        Returns:
            Task: The updated task if found, None if not found
        """
        task = self.get_task(task_id)
        if not task:
            return None

        # Remove from indexes before updating
        self._remove_from_indexes(task)

        # Update completion status
        task.completed = completed

        # Add back to indexes after updating
        self._add_to_indexes(task)

        return task

    def search_tasks(self, keyword: str) -> List[Task]:
        """
        Search tasks by keyword in title or description.

        Args:
            keyword: Keyword to search for

        Returns:
            List[Task]: List of tasks containing the keyword
        """
        keyword_lower = keyword.lower()
        matching_tasks = []

        for task in self._tasks.values():
            if (keyword_lower in task.title.lower() or
                (task.description and keyword_lower in task.description.lower())):
                matching_tasks.append(task)

        return matching_tasks

    def _add_to_indexes(self, task: Task) -> None:
        """Add a task to all relevant indexes."""
        # Add to status index
        if task.id not in self._tasks_by_status[task.completed]:
            self._tasks_by_status[task.completed].append(task.id)

        # Add to priority index
        if task.id not in self._tasks_by_priority[task.priority]:
            self._tasks_by_priority[task.priority].append(task.id)

        # Add to tag indexes
        for tag in task.tags:
            if tag not in self._tasks_by_tag:
                self._tasks_by_tag[tag] = []
            if task.id not in self._tasks_by_tag[tag]:
                self._tasks_by_tag[tag].append(task.id)

        # Add to due date index if applicable
        if task.due_date:
            if task.id not in self._tasks_by_due_date:
                self._tasks_by_due_date.append(task.id)
            # Keep the due date index sorted
            self._tasks_by_due_date.sort(
                key=lambda tid: (self._tasks[tid].due_date is None, self._tasks[tid].due_date)
            )

    def _remove_from_indexes(self, task: Task) -> None:
        """Remove a task from all relevant indexes."""
        # Remove from status index
        if task.id in self._tasks_by_status[task.completed]:
            self._tasks_by_status[task.completed].remove(task.id)

        # Remove from priority index
        if task.id in self._tasks_by_priority[task.priority]:
            self._tasks_by_priority[task.priority].remove(task.id)

        # Remove from tag indexes
        for tag in task.tags:
            if tag in self._tasks_by_tag and task.id in self._tasks_by_tag[tag]:
                self._tasks_by_tag[tag].remove(task.id)

        # Remove from due date index if applicable
        if task.due_date and task.id in self._tasks_by_due_date:
            self._tasks_by_due_date.remove(task.id)

    def get_all_tasks(self) -> List[Task]:
        """
        Get all tasks in the service.

        Returns:
            List[Task]: List of all tasks
        """
        return list(self._tasks.values())

    def get_task_count(self) -> int:
        """
        Get the total number of tasks.

        Returns:
            int: Total number of tasks
        """
        return len(self._tasks)
"""
Reminder Service for managing time-based reminders.

This service handles the checking and notification of tasks with due dates.
"""

import threading
import time
from datetime import datetime
from typing import Dict, List, Optional, Callable
from ..models.task import Task
from .task_service import TaskService


class ReminderService:
    """
    Service class for managing time-based reminders for tasks with due dates.

    Handles checking for tasks that have reached their due time and provides notifications.
    """

    def __init__(self, task_service: TaskService, notification_callback: Optional[Callable[[Task], None]] = None):
        """
        Initialize the ReminderService.

        Args:
            task_service: The main TaskService instance to get tasks
            notification_callback: Optional callback function to handle notifications
        """
        self.task_service = task_service
        self.notification_callback = notification_callback or self._default_notification
        self._running = False
        self._reminder_thread: Optional[threading.Thread] = None
        self._check_interval = 30  # Check every 30 seconds

    def start(self):
        """
        Start the reminder checking service in a background thread.
        """
        if self._running:
            return

        self._running = True
        self._reminder_thread = threading.Thread(target=self._reminder_loop, daemon=True)
        self._reminder_thread.start()

    def stop(self):
        """
        Stop the reminder checking service.
        """
        self._running = False
        if self._reminder_thread:
            self._reminder_thread.join(timeout=1.0)  # Wait up to 1 second for thread to finish

    def _reminder_loop(self):
        """
        Main loop that runs in the background thread to check for due tasks.
        """
        while self._running:
            try:
                self._check_for_due_tasks()
                time.sleep(self._check_interval)
            except Exception as e:
                print(f"Error in reminder loop: {e}")
                time.sleep(self._check_interval)  # Continue even if there's an error

    def _check_for_due_tasks(self):
        """
        Check for tasks that have reached their due date/time.
        """
        # Get all tasks that have due dates and are not completed
        all_tasks = self.task_service.get_all_tasks()
        current_time = datetime.now()

        for task in all_tasks:
            if (task.due_date and
                not task.completed and
                task.due_date <= current_time):
                # Task is due, trigger notification
                self.notification_callback(task)

    def _default_notification(self, task: Task):
        """
        Default notification function that prints to console.

        Args:
            task: The task that is due
        """
        print(f"\n⏰ REMINDER: Task '{task.title}' is due now!")
        print(f"   ID: {task.id}")
        if task.priority:
            print(f"   Priority: {task.priority.value}")
        if task.tags:
            print(f"   Tags: {', '.join(task.tags)}")
        print()

    def get_due_tasks(self) -> List[Task]:
        """
        Get a list of tasks that are currently due.

        Returns:
            List[Task]: List of tasks that are due
        """
        due_tasks = []
        all_tasks = self.task_service.get_all_tasks()
        current_time = datetime.now()

        for task in all_tasks:
            if (task.due_date and
                not task.completed and
                task.due_date <= current_time):
                due_tasks.append(task)

        return due_tasks

    def get_upcoming_tasks(self, minutes: int = 60) -> List[Task]:
        """
        Get a list of tasks that will be due within the specified number of minutes.

        Args:
            minutes: Number of minutes to look ahead (default: 60)

        Returns:
            List[Task]: List of tasks that will be due within the specified time
        """
        upcoming_tasks = []
        all_tasks = self.task_service.get_all_tasks()
        future_time = datetime.now().replace(
            minute=datetime.now().minute + minutes,
            second=0,
            microsecond=0
        )

        for task in all_tasks:
            if (task.due_date and
                not task.completed and
                datetime.now() < task.due_date <= future_time):
                upcoming_tasks.append(task)

        return upcoming_tasks

    def is_running(self) -> bool:
        """
        Check if the reminder service is currently running.

        Returns:
            bool: True if running, False otherwise
        """
        return self._running
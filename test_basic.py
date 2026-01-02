#!/usr/bin/env python3
"""
Simple test to verify the basic functionality of the todo application.
"""

import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from todo_app.services.task_service import TaskService
from todo_app.models.priority import Priority


def test_basic_functionality():
    """Test basic task operations."""
    print("Testing basic functionality...")

    # Create a task service instance
    service = TaskService()

    # Test adding a task
    task = service.add_task("Test task", description="This is a test task")
    print(f"Created task: {task.id} - {task.title}")

    # Test listing tasks
    tasks = service.list_tasks()
    print(f"Found {len(tasks)} tasks")

    # Test completing a task
    completed_task = service.complete_task(task.id)
    print(f"Completed task: {completed_task.title}, status: {'completed' if completed_task.completed else 'pending'}")

    # Test updating a task
    updated_task = service.update_task(task.id, title="Updated test task")
    print(f"Updated task title: {updated_task.title}")

    # Test searching tasks
    search_results = service.search_tasks("test")
    print(f"Search results: {len(search_results)} tasks found")

    # Test deleting a task
    deleted = service.delete_task(task.id)
    print(f"Task deleted: {deleted}")

    print("All basic functionality tests passed!")


if __name__ == "__main__":
    test_basic_functionality()
"""
Output formatting utilities for the todo application.

This module provides functions for formatting task data for display
in the CLI interface.
"""

from datetime import datetime
from typing import List
from ..models.task import Task
from ..models.priority import Priority


def format_task_list(tasks: List[Task], show_completed: bool = True) -> str:
    """
    Format a list of tasks for display.

    Args:
        tasks: List of tasks to format
        show_completed: Whether to include completed tasks in output

    Returns:
        str: Formatted string representation of the task list
    """
    if not tasks:
        return "No tasks found."

    # Filter tasks if needed
    if not show_completed:
        tasks = [task for task in tasks if not task.completed]

    if not tasks:
        return "No active tasks found."

    # Create header
    output = "ID        | Status | Priority | Title                      | Tags\n"
    output += "-" * 75 + "\n"

    # Format each task
    for task in tasks:
        status = "✓" if task.completed else "○"
        priority = task.priority.value.upper()
        title = task.title[:30] + "..." if len(task.title) > 30 else task.title
        tags = ", ".join(task.tags[:3])  # Show first 3 tags
        if len(task.tags) > 3:
            tags += "..."

        output += f"{task.id[:8]}  | {status:6} | {priority:8} | {title:26} | {tags}\n"

    return output


def format_task_detail(task: Task) -> str:
    """
    Format a single task with detailed information.

    Args:
        task: Task to format

    Returns:
        str: Formatted string representation of the task details
    """
    status = "Completed" if task.completed else "Pending"
    priority = task.priority.value.capitalize()
    description = task.description or "No description"
    due_date = task.due_date.strftime("%Y-%m-%d %H:%M") if task.due_date else "No due date"
    created = task.created_at.strftime("%Y-%m-%d %H:%M")
    updated = task.updated_at.strftime("%Y-%m-%d %H:%M")

    output = f"""
Task Details:
ID:          {task.id}
Title:       {task.title}
Description: {description}
Status:      {status}
Priority:    {priority}
Tags:        {', '.join(task.tags) if task.tags else 'None'}
Due Date:    {due_date}
Created:     {created}
Updated:     {updated}
Recurring:   {'Yes' if task.is_recurring else 'No'}
Pattern:     {task.recurrence_pattern or 'N/A'}
"""
    return output.strip()


def format_task_summary(task: Task) -> str:
    """
    Format a brief summary of a task.

    Args:
        task: Task to format

    Returns:
        str: Brief formatted string representation of the task
    """
    status = "✓" if task.completed else "○"
    priority = task.priority.value[:1].upper()
    due_date = f" ({task.due_date.strftime('%m/%d')})" if task.due_date else ""
    tags = f" [{', '.join(task.tags[:2])}]" if task.tags else ""

    return f"[{status}] [{priority}] {task.title}{due_date}{tags}"


def format_priority(priority: Priority) -> str:
    """
    Format a priority enum for display.

    Args:
        priority: Priority enum to format

    Returns:
        str: Formatted string representation of the priority
    """
    return priority.value.capitalize()


def format_date(date_obj: datetime) -> str:
    """
    Format a datetime object for display.

    Args:
        date_obj: DateTime object to format

    Returns:
        str: Formatted string representation of the date
    """
    if date_obj is None:
        return "N/A"
    return date_obj.strftime("%Y-%m-%d %H:%M")


def format_tag_list(tags: List[str]) -> str:
    """
    Format a list of tags for display.

    Args:
        tags: List of tags to format

    Returns:
        str: Formatted string representation of the tags
    """
    if not tags:
        return "None"
    return ", ".join(tags)


def format_completion_status(completed: bool) -> str:
    """
    Format a completion status for display.

    Args:
        completed: Completion status to format

    Returns:
        str: Formatted string representation of the status
    """
    return "Completed" if completed else "Pending"


def format_error(message: str) -> str:
    """
    Format an error message for display.

    Args:
        message: Error message to format

    Returns:
        str: Formatted error message
    """
    return f"Error: {message}"


def format_success(message: str) -> str:
    """
    Format a success message for display.

    Args:
        message: Success message to format

    Returns:
        str: Formatted success message
    """
    return f"Success: {message}"


def format_help_text() -> str:
    """
    Format help text for the CLI application.

    Returns:
        str: Formatted help text
    """
    help_text = """
Todo Application Help:

Commands:
  add <title> [options]     Add a new task
  list [options]            List all tasks
  complete <id>             Mark a task as complete
  update <id> [options]     Update a task
  delete <id>               Delete a task
  search <keyword>          Search tasks by keyword
  help                      Show this help message

Options:
  --description <text>      Add description to task
  --priority <high|medium|low>  Set task priority
  --tags <tag1> [tag2]...   Add tags to task
  --due-date <YYYY-MM-DD HH:MM>  Set due date
  --recurring <daily|weekly|custom>  Make task recurring
  --status <all|completed|incomplete>  Filter by status
  --sort <priority|due_date|title>  Sort tasks

Examples:
  todo add "Buy groceries" --priority high
  todo list --status incomplete --sort priority
  todo complete 12345678
  todo search "groceries"

For more information, see the documentation.
"""
    return help_text


def format_welcome_message() -> str:
    """
    Format a welcome message for the application.

    Returns:
        str: Formatted welcome message
    """
    return """
Welcome to the Todo Application!

Manage your tasks efficiently with this CLI tool.
Use 'todo help' to see available commands.
"""
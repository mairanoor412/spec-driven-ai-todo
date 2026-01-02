"""
Main CLI application for the Todo application.

This module provides the main CLI interface for the todo application,
including command parsing and execution.
"""

import sys
import argparse
from typing import List
from datetime import datetime

from ..services.task_service import TaskService
from ..services.recurring_service import RecurringService
from ..services.reminder_service import ReminderService
from ..models.priority import Priority
from ..utils.validators import (
    validate_task_title, validate_task_description, validate_task_tags,
    validate_priority, validate_task_id, validate_date_string, validate_recurrence_pattern
)
from ..utils.formatters import (
    format_task_list, format_task_detail, format_error, format_success, format_help_text
)


def main():
    """
    Main entry point for the CLI application.
    """
    # Create the task service instance
    task_service = TaskService()

    # Create the recurring service instance
    recurring_service = RecurringService(task_service)

    # Create the reminder service instance
    reminder_service = ReminderService(task_service)

    # Start the reminder service in the background
    reminder_service.start()

    # Set up argument parser
    parser = argparse.ArgumentParser(
        description="Todo Application - Manage your tasks efficiently",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  todo add "Buy groceries" --priority high
  todo list --status incomplete --sort priority
  todo complete 12345678
  todo search "groceries"
        """
    )

    # Add subcommands
    subparsers = parser.add_subparsers(dest='command', help='Available commands')

    # Add command
    add_parser = subparsers.add_parser('add', help='Add a new task')
    add_parser.add_argument('title', help='Task title')
    add_parser.add_argument('--description', help='Task description')
    add_parser.add_argument('--priority', choices=['high', 'medium', 'low'], default='medium',
                            help='Task priority (default: medium)')
    add_parser.add_argument('--tags', nargs='*', help='Task tags (space-separated)')
    add_parser.add_argument('--due-date', help='Due date in format YYYY-MM-DD HH:MM')
    add_parser.add_argument('--recurring', choices=['daily', 'weekly', 'custom'],
                            help='Make task recurring')

    # List command
    list_parser = subparsers.add_parser('list', help='List all tasks')
    list_parser.add_argument('--status', choices=['all', 'completed', 'incomplete'],
                             default='all', help='Filter by completion status (default: all)')
    list_parser.add_argument('--priority', choices=['high', 'medium', 'low'],
                             help='Filter by priority')
    list_parser.add_argument('--tag', help='Filter by specific tag')
    list_parser.add_argument('--sort', choices=['priority', 'due_date', 'title'],
                             help='Sort by criteria')

    # Complete command
    complete_parser = subparsers.add_parser('complete', help='Mark task as complete')
    complete_parser.add_argument('task_id', help='Task ID to complete')

    # Update command
    update_parser = subparsers.add_parser('update', help='Update a task')
    update_parser.add_argument('task_id', help='Task ID to update')
    update_parser.add_argument('--title', help='New task title')
    update_parser.add_argument('--description', help='New task description')
    update_parser.add_argument('--priority', choices=['high', 'medium', 'low'],
                               help='New task priority')
    update_parser.add_argument('--tags', nargs='*', help='New task tags')
    update_parser.add_argument('--due-date', help='New due date in format YYYY-MM-DD HH:MM')

    # Delete command
    delete_parser = subparsers.add_parser('delete', help='Delete a task')
    delete_parser.add_argument('task_id', help='Task ID to delete')

    # Search command
    search_parser = subparsers.add_parser('search', help='Search tasks by keyword')
    search_parser.add_argument('keyword', help='Keyword to search for')

    # Help command
    subparsers.add_parser('help', help='Show help information')

    # Parse arguments
    if len(sys.argv) == 1:
        parser.print_help()
        sys.exit(1)

    args = parser.parse_args()

    # Execute command based on parsed arguments
    try:
        if args.command == 'add':
            handle_add_command(task_service, args)
        elif args.command == 'list':
            handle_list_command(task_service, args)
        elif args.command == 'complete':
            handle_complete_command(task_service, recurring_service, args)
        elif args.command == 'update':
            handle_update_command(task_service, args)
        elif args.command == 'delete':
            handle_delete_command(task_service, args)
        elif args.command == 'search':
            handle_search_command(task_service, args)
        elif args.command == 'help':
            print(format_help_text())
        else:
            parser.print_help()
    except KeyboardInterrupt:
        print("\nOperation cancelled by user.")
        sys.exit(0)
    except Exception as e:
        print(format_error(str(e)), file=sys.stderr)
        sys.exit(1)


def handle_add_command(task_service: TaskService, args):
    """
    Handle the 'add' command.

    Args:
        task_service: TaskService instance
        args: Parsed command line arguments
    """
    # Validate title
    if not validate_task_title(args.title):
        print(format_error("Title must be 1-200 characters"), file=sys.stderr)
        sys.exit(1)

    # Validate description if provided
    if args.description and not validate_task_description(args.description):
        print(format_error("Description must be 1000 characters or less"), file=sys.stderr)
        sys.exit(1)

    # Validate tags if provided
    if args.tags and not validate_task_tags(args.tags):
        print(format_error("Tags validation failed: maximum 10 tags, 1-50 chars each"), file=sys.stderr)
        sys.exit(1)

    # Validate priority
    if args.priority and not validate_priority(args.priority):
        print(format_error(f"Invalid priority: {args.priority}"), file=sys.stderr)
        sys.exit(1)

    # Parse due date if provided
    due_date = None
    if args.due_date:
        due_date = validate_date_string(args.due_date)
        if due_date is None:
            print(format_error(f"Invalid date format: {args.due_date}. Use YYYY-MM-DD HH:MM"), file=sys.stderr)
            sys.exit(1)

    # Validate recurrence pattern if provided
    if args.recurring and not validate_recurrence_pattern(args.recurring):
        print(format_error(f"Invalid recurrence pattern: {args.recurring}"), file=sys.stderr)
        sys.exit(1)

    # Convert priority string to enum
    priority = Priority.from_string(args.priority)

    # Add the task
    task = task_service.add_task(
        title=args.title,
        description=args.description,
        priority=priority,
        tags=args.tags,
        due_date=due_date,
        is_recurring=args.recurring is not None,
        recurrence_pattern=args.recurring
    )

    print(format_success(f"Task created successfully with ID: {task.id}"))


def handle_list_command(task_service: TaskService, args):
    """
    Handle the 'list' command.

    Args:
        task_service: TaskService instance
        args: Parsed command line arguments
    """
    # Parse status filter
    status = None
    if args.status == 'completed':
        status = True
    elif args.status == 'incomplete':
        status = False

    # Parse priority filter
    priority = None
    if args.priority:
        priority = Priority.from_string(args.priority)

    # Execute the list operation
    tasks = task_service.list_tasks(
        status=status,
        priority=priority,
        tag=args.tag,
        sort_by=args.sort
    )

    print(format_task_list(tasks))


def handle_complete_command(task_service: TaskService, recurring_service: RecurringService, args):
    """
    Handle the 'complete' command.

    Args:
        task_service: TaskService instance
        recurring_service: RecurringService instance
        args: Parsed command line arguments
    """
    # Validate task ID
    if not validate_task_id(args.task_id):
        print(format_error("Invalid task ID"), file=sys.stderr)
        sys.exit(1)

    # Find and complete the task
    task = task_service.complete_task(args.task_id)
    if task:
        status = "completed" if task.completed else "incomplete"
        print(format_success(f"Task {args.task_id} marked as {status}"))

        # Handle recurring task logic if applicable
        if task.is_recurring:
            new_task = recurring_service.handle_task_completion(args.task_id)
            if new_task:
                print(format_success(f"New recurring task created: {new_task.id}"))
    else:
        print(format_error(f"Task with ID {args.task_id} not found"), file=sys.stderr)
        sys.exit(1)


def handle_update_command(task_service: TaskService, args):
    """
    Handle the 'update' command.

    Args:
        task_service: TaskService instance
        args: Parsed command line arguments
    """
    # Validate task ID
    if not validate_task_id(args.task_id):
        print(format_error("Invalid task ID"), file=sys.stderr)
        sys.exit(1)

    # Prepare update parameters
    update_params = {}
    if args.title is not None:
        if not validate_task_title(args.title):
            print(format_error("Title must be 1-200 characters"), file=sys.stderr)
            sys.exit(1)
        update_params['title'] = args.title

    if args.description is not None:
        if not validate_task_description(args.description):
            print(format_error("Description must be 1000 characters or less"), file=sys.stderr)
            sys.exit(1)
        update_params['description'] = args.description

    if args.priority is not None:
        if not validate_priority(args.priority):
            print(format_error(f"Invalid priority: {args.priority}"), file=sys.stderr)
            sys.exit(1)
        update_params['priority'] = Priority.from_string(args.priority)

    if args.tags is not None:
        if not validate_task_tags(args.tags):
            print(format_error("Tags validation failed: maximum 10 tags, 1-50 chars each"), file=sys.stderr)
            sys.exit(1)
        update_params['tags'] = args.tags

    if args.due_date is not None:
        due_date = validate_date_string(args.due_date)
        if due_date is None:
            print(format_error(f"Invalid date format: {args.due_date}. Use YYYY-MM-DD HH:MM"), file=sys.stderr)
            sys.exit(1)
        update_params['due_date'] = due_date

    # Update the task
    task = task_service.update_task(args.task_id, **update_params)
    if task:
        print(format_success(f"Task {args.task_id} updated successfully"))
    else:
        print(format_error(f"Task with ID {args.task_id} not found"), file=sys.stderr)
        sys.exit(1)


def handle_delete_command(task_service: TaskService, args):
    """
    Handle the 'delete' command.

    Args:
        task_service: TaskService instance
        args: Parsed command line arguments
    """
    # Validate task ID
    if not validate_task_id(args.task_id):
        print(format_error("Invalid task ID"), file=sys.stderr)
        sys.exit(1)

    # Delete the task
    if task_service.delete_task(args.task_id):
        print(format_success(f"Task {args.task_id} deleted successfully"))
    else:
        print(format_error(f"Task with ID {args.task_id} not found"), file=sys.stderr)
        sys.exit(1)


def handle_search_command(task_service: TaskService, args):
    """
    Handle the 'search' command.

    Args:
        task_service: TaskService instance
        args: Parsed command line arguments
    """
    # Validate search keyword
    if not args.keyword or len(args.keyword.strip()) < 1:
        print(format_error("Search keyword cannot be empty"), file=sys.stderr)
        sys.exit(1)

    # Perform the search
    tasks = task_service.search_tasks(args.keyword)

    if tasks:
        print(format_task_list(tasks))
    else:
        print("No tasks found matching the search criteria.")


if __name__ == "__main__":
    main()
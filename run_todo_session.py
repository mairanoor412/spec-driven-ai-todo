#!/usr/bin/env python3
"""
Session-based Todo Application Runner

This script runs the todo application in a continuous session to maintain
in-memory state between commands.
"""

import sys
import argparse
from src.todo_app.services.task_service import TaskService
from src.todo_app.services.recurring_service import RecurringService
from src.todo_app.services.reminder_service import ReminderService


def run_interactive_session():
    """Run the todo application in an interactive session."""
    print("Starting Todo Application Session...")
    print("Type 'help' for commands or 'quit'/'exit' to quit.")
    print("-" * 50)

    # Create services
    task_service = TaskService()
    recurring_service = RecurringService(task_service)
    reminder_service = ReminderService(task_service)

    # Start reminder service
    reminder_service.start()

    # Import command handlers
    from src.todo_app.cli.cli_app import (
        handle_add_command, handle_list_command, handle_complete_command,
        handle_update_command, handle_delete_command, handle_search_command,
        format_help_text
    )

    while True:
        try:
            # Get user input
            user_input = input("todo> ").strip()

            if not user_input:
                continue

            # Parse the input
            parts = user_input.split()
            command = parts[0].lower()

            if command in ['quit', 'exit', 'q']:
                print("Exiting Todo Application Session...")
                break
            elif command == 'help':
                print(format_help_text())
            elif command == 'add' and len(parts) > 1:
                # Simple parsing for add command
                title = ' '.join(parts[1:])
                # Create a mock args object
                class Args:
                    pass
                args = Args()
                args.title = title
                args.description = None
                args.priority = 'medium'
                args.tags = None
                args.due_date = None
                args.recurring = None
                handle_add_command(task_service, args)
            elif command == 'list':
                # Simple parsing for list command
                class Args:
                    pass
                args = Args()
                args.status = 'all'
                args.priority = None
                args.tag = None
                args.sort = None
                handle_list_command(task_service, args)
            elif command == 'complete' and len(parts) > 1:
                # Simple parsing for complete command
                class Args:
                    pass
                args = Args()
                args.task_id = parts[1]
                handle_complete_command(task_service, recurring_service, args)
            elif command == 'delete' and len(parts) > 1:
                # Simple parsing for delete command
                class Args:
                    pass
                args = Args()
                args.task_id = parts[1]
                handle_delete_command(task_service, args)
            elif command == 'search' and len(parts) > 1:
                # Simple parsing for search command
                class Args:
                    pass
                args = Args()
                args.keyword = ' '.join(parts[1:])
                handle_search_command(task_service, args)
            else:
                print(f"Unknown command: {command}. Type 'help' for available commands.")

        except KeyboardInterrupt:
            print("\nExiting Todo Application Session...")
            break
        except EOFError:
            print("\nExiting Todo Application Session...")
            break

    # Stop services
    reminder_service.stop()
    print("Session ended. All data has been cleared from memory.")


def main():
    """Main entry point."""
    parser = argparse.ArgumentParser(description="Todo Application Session Runner")
    parser.add_argument('--interactive', '-i', action='store_true',
                       help='Run in interactive mode')

    args = parser.parse_args()

    if args.interactive:
        run_interactive_session()
    else:
        print("Use --interactive or -i flag to run the todo application in session mode.")
        print("This maintains in-memory state between commands as required by the specification.")
        print("\nExample: python run_todo_session.py -i")


if __name__ == "__main__":
    main()
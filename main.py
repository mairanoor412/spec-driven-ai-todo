#!/usr/bin/env python3
"""
Entry point for the In-Memory Python Console Todo Application.

This CLI application provides a complete todo management system with:
- Basic functionality: add, view, update, delete, complete tasks
- Intermediate features: priorities, tags, search & filter, sorting
- Advanced features: due dates, recurring tasks, time-based reminders
"""

import sys
from src.todo_app.cli.cli_app import main


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nApplication interrupted by user.")
        sys.exit(0)
    except Exception as e:
        print(f"An error occurred: {e}", file=sys.stderr)
        sys.exit(1)
# Quickstart Guide: In-Memory Python Console Todo Application

## Prerequisites
- Python 3.13+ installed
- pip package manager

## Setup

1. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

2. **Run the application**:
   ```bash
   python main.py
   ```

## Basic Usage

### Adding Tasks
```bash
# Add a basic task
python main.py add "Buy groceries"

# Add a task with description
python main.py add "Complete project" --description "Finish the project documentation"

# Add a task with priority
python main.py add "Fix critical bug" --priority high

# Add a task with tags
python main.py add "Team meeting" --tags work important
```

### Viewing Tasks
```bash
# List all tasks
python main.py list

# List only incomplete tasks
python main.py list --status incomplete

# List only completed tasks
python main.py list --status completed

# Filter by priority
python main.py list --priority high

# Filter by tag
python main.py list --tag work

# Sort tasks (by priority, due date, or title)
python main.py list --sort priority
```

### Managing Tasks
```bash
# Mark a task as complete
python main.py complete 1

# Update a task
python main.py update 1 --title "Updated task title" --description "New description"

# Delete a task
python main.py delete 1

# Search tasks
python main.py search "groceries"
```

### Advanced Features
```bash
# Add a task with due date
python main.py add "Submit report" --due-date "2026-01-15 17:00"

# Add a recurring task
python main.py add "Daily standup" --recurring daily

# Add a task with multiple tags
python main.py add "Code review" --tags work team
```

## Command Reference

### Main Commands
- `add <title>` - Add a new task
- `list` - List all tasks with filtering/sorting options
- `complete <id>` - Mark task as complete
- `update <id>` - Update task details
- `delete <id>` - Delete a task
- `search <keyword>` - Search tasks by keyword

### Options
- `--description <text>` - Add description to task
- `--priority <high|medium|low>` - Set task priority
- `--tags <tag1> [tag2]...` - Add tags to task
- `--due-date <YYYY-MM-DD HH:MM>` - Set due date
- `--recurring <daily|weekly|custom>` - Make task recurring
- `--status <all|completed|incomplete>` - Filter by completion status
- `--sort <priority|due_date|title>` - Sort tasks
- `--tag <tag>` - Filter by specific tag
- `--priority <priority>` - Filter by priority level

## Example Workflows

### Daily Task Management
```bash
# Add today's tasks
python main.py add "Morning meeting" --priority high --due-date "2026-01-02 09:00"
python main.py add "Code review" --tags work
python main.py add "Gym session" --priority medium

# View today's tasks
python main.py list

# Mark completed tasks
python main.py complete 1
```

### Project Management
```bash
# Create project tasks with tags
python main.py add "Design API" --tags project team
python main.py add "Implement authentication" --tags project --priority high
python main.py add "Write tests" --tags project

# Filter project tasks
python main.py list --tag project
```

## Error Handling
- Invalid task IDs will show appropriate error messages
- Invalid date formats will prompt for correct format
- Missing required fields will show usage instructions
- Duplicate operations will be handled gracefully
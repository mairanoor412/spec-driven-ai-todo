# CLI Contract: Todo Application

## Command Structure
```
todo [command] [arguments] [options]
```

## Commands

### `add`
**Description**: Add a new task
**Usage**: `todo add <title> [options]`
**Arguments**:
- `title` (required): Task title (string, 1-200 characters)

**Options**:
- `--description <text>`: Task description (string, max 1000 characters)
- `--priority <high|medium|low>`: Task priority (default: medium)
- `--tags <tag1> [tag2]...`: Task tags (list of strings, max 10 tags)
- `--due-date <YYYY-MM-DD HH:MM>`: Due date and time (ISO format)
- `--recurring <daily|weekly|custom>`: Recurring pattern

**Success Response**:
- Code: 0
- Output: "Task created successfully with ID: <id>"

**Error Responses**:
- Code: 1, Output: "Error: Title is required"
- Code: 1, Output: "Error: Invalid priority value"
- Code: 1, Output: "Error: Invalid date format"

### `list`
**Description**: List all tasks with optional filtering
**Usage**: `todo list [options]`
**Options**:
- `--status <all|completed|incomplete>`: Filter by completion status (default: all)
- `--priority <high|medium|low>`: Filter by priority level
- `--tag <tag>`: Filter by specific tag
- `--sort <priority|due_date|title>`: Sort order (default: created_at)
- `--search <keyword>`: Search keyword for title/description

**Success Response**:
- Code: 0
- Output: Formatted table of tasks with ID, Title, Status, Priority, Tags, Due Date

### `complete`
**Description**: Mark a task as complete/incomplete
**Usage**: `todo complete <id>`
**Arguments**:
- `id` (required): Task ID (string)

**Success Response**:
- Code: 0
- Output: "Task <id> marked as complete" or "Task <id> marked as incomplete"

**Error Responses**:
- Code: 1, Output: "Error: Task with ID <id> not found"

### `update`
**Description**: Update task details
**Usage**: `todo update <id> [options]`
**Arguments**:
- `id` (required): Task ID (string)

**Options**:
- `--title <text>`: New task title
- `--description <text>`: New task description
- `--priority <high|medium|low>`: New priority level
- `--tags <tag1> [tag2]...`: New tags list
- `--due-date <YYYY-MM-DD HH:MM>`: New due date
- `--clear-due-date`: Remove due date

**Success Response**:
- Code: 0
- Output: "Task <id> updated successfully"

**Error Responses**:
- Code: 1, Output: "Error: Task with ID <id> not found"

### `delete`
**Description**: Delete a task
**Usage**: `todo delete <id>`
**Arguments**:
- `id` (required): Task ID (string)

**Success Response**:
- Code: 0
- Output: "Task <id> deleted successfully"

**Error Responses**:
- Code: 1, Output: "Error: Task with ID <id> not found"

### `search`
**Description**: Search tasks by keyword
**Usage**: `todo search <keyword>`
**Arguments**:
- `keyword` (required): Search term (string)

**Success Response**:
- Code: 0
- Output: Formatted list of matching tasks

## Data Models

### Task
```json
{
  "id": "string",
  "title": "string (1-200 chars)",
  "description": "string (0-1000 chars)",
  "completed": "boolean",
  "priority": "string (high|medium|low)",
  "tags": "array of strings (max 10)",
  "due_date": "ISO datetime string or null",
  "created_at": "ISO datetime string",
  "updated_at": "ISO datetime string",
  "is_recurring": "boolean",
  "recurrence_pattern": "string or null",
  "next_occurrence": "ISO datetime string or null"
}
```

## Error Format
All errors follow the format:
```
Error: <error message>
Exit code: <code>
```

## Exit Codes
- `0`: Success
- `1`: General error
- `2`: Invalid arguments
- `3`: Resource not found
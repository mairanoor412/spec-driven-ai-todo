# Data Model: In-Memory Python Console Todo Application

## Task Entity

### Fields
- **id**: `str` - Unique identifier for the task (auto-generated)
- **title**: `str` - Title of the task (required, non-empty)
- **description**: `str` - Optional description of the task (nullable)
- **completed**: `bool` - Completion status (default: False)
- **priority**: `Priority` - Task priority level (High, Medium, Low; default: Medium)
- **tags**: `List[str]` - List of tags for categorization (default: empty list)
- **due_date**: `datetime` - Optional due date and time (nullable)
- **created_at**: `datetime` - Timestamp when task was created (auto-generated)
- **updated_at**: `datetime` - Timestamp when task was last updated (auto-updated)
- **is_recurring**: `bool` - Whether the task is recurring (default: False)
- **recurrence_pattern**: `Optional[str]` - Pattern for recurring tasks (daily, weekly, custom; nullable)
- **next_occurrence**: `Optional[datetime]` - When the next occurrence is due (nullable)

### Validation Rules
- **title**: Required, must be 1-200 characters
- **description**: Optional, max 1000 characters
- **priority**: Must be one of High, Medium, Low
- **tags**: Each tag must be 1-50 characters, maximum 10 tags per task
- **due_date**: If provided, must be a valid future date/time
- **id**: Must be unique within the system

### State Transitions
- **Created**: Task is added with completed=False
- **Completed**: Task status changes from False to True
- **Updated**: Any field except id can be modified, updated_at timestamp is set
- **Deleted**: Task is removed from storage

## Priority Enum

### Values
- **HIGH**: "High" - Highest priority tasks
- **MEDIUM**: "Medium" - Medium priority tasks (default)
- **LOW**: "Low" - Lowest priority tasks

### Validation
- Only these three values are allowed
- Case-insensitive comparison for user input

## Recurring Task Entity

### Fields
- **task_id**: `str` - Reference to the original task ID
- **pattern**: `str` - Recurrence pattern (daily, weekly, custom)
- **interval**: `int` - Interval for custom patterns (e.g., every 3 days)
- **ends_on**: `Optional[datetime]` - Optional end date for recurrence
- **occurrence_count**: `int` - Number of occurrences created (for tracking)

### Validation Rules
- **pattern**: Must be one of daily, weekly, or custom
- **interval**: Required for custom pattern, must be positive integer
- **ends_on**: If provided, must be after the task's due date

## Relationship Diagram

```
Task (1) <- (Many) RecurringTask
Task (1) -> (Many) Tags
```

## Indexes and Performance Considerations

### Primary Index
- **tasks_by_id**: Dictionary mapping task ID to Task object for O(1) lookup

### Secondary Indexes (for filtering/sorting)
- **tasks_by_status**: Dictionary mapping completion status to list of tasks
- **tasks_by_priority**: Dictionary mapping priority level to list of tasks
- **tasks_by_tag**: Dictionary mapping tag to list of tasks
- **tasks_by_due_date**: Sorted list of tasks by due date for efficient date-based operations

## Data Lifecycle

### Creation
1. Generate unique ID using UUID4 or similar
2. Set created_at to current timestamp
3. Set updated_at to current timestamp
4. Validate all fields
5. Store in primary index

### Update
1. Retrieve existing task
2. Update specified fields
3. Update updated_at timestamp
4. Validate modified fields
5. Update in primary index

### Deletion
1. Remove from primary index
2. Remove from all secondary indexes
3. If recurring task, also remove from recurring task storage

### Retrieval
1. Support filtering by all major attributes
2. Support sorting by priority, due date, title, creation date
3. Support search by title/description keywords
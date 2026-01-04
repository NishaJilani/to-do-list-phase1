# Data Model: CLI Todo Application

## Entities

### Task
Represents a single todo item in the application.

**Fields:**
- `id` (int): Unique identifier for the task, auto-generated
- `title` (str): Title of the task, max 100 characters
- `description` (str): Detailed description of the task, max 1000 characters
- `completed` (bool): Status indicator, True if completed, False otherwise
- `created_at` (datetime): Timestamp when the task was created

**Validation Rules:**
- `id` must be unique within the task list
- `title` must not be empty or contain only whitespace
- `title` must be 100 characters or less
- `description` must be 1000 characters or less

**State Transitions:**
- `completed` can transition from False to True (incomplete → complete)
- `completed` can transition from True to False (complete → incomplete)

### TaskList
Collection of Task entities managed in-memory.

**Operations:**
- Add a new task
- Get all tasks
- Get a specific task by ID
- Update a task
- Delete a task by ID
- Mark a task as complete
- Mark a task as incomplete
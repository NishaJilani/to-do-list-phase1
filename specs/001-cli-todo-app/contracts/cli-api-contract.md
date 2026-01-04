# CLI API Contract: Todo Application

## Command Structure
```
python -m src.cli.main <command> [arguments]
```

## Commands

### Add Task
- **Command**: `add`
- **Arguments**: 
  - `title` (string, required): Task title (max 100 chars)
  - `description` (string, optional): Task description (max 1000 chars)
- **Output**: Success message with assigned task ID
- **Error Cases**: 
  - Title is empty or only whitespace → Error message
  - Title exceeds 100 characters → Error message
  - Description exceeds 1000 characters → Error message

### List Tasks
- **Command**: `list`
- **Arguments**: None
- **Output**: Formatted list of all tasks with ID, title, status, and description
- **Error Cases**: None

### Update Task
- **Command**: `update`
- **Arguments**:
  - `id` (int, required): Task ID
  - `title` (string, required): New task title (max 100 chars)
  - `description` (string, optional): New task description (max 1000 chars)
- **Output**: Success message
- **Error Cases**:
  - Task ID doesn't exist → Error message
  - Title is empty or only whitespace → Error message
  - Title exceeds 100 characters → Error message
  - Description exceeds 1000 characters → Error message

### Delete Task
- **Command**: `delete`
- **Arguments**:
  - `id` (int, required): Task ID
- **Output**: Success message
- **Error Cases**:
  - Task ID doesn't exist → Error message

### Complete Task
- **Command**: `complete`
- **Arguments**:
  - `id` (int, required): Task ID
- **Output**: Success message
- **Error Cases**:
  - Task ID doesn't exist → Error message

### Incomplete Task
- **Command**: `incomplete`
- **Arguments**:
  - `id` (int, required): Task ID
- **Output**: Success message
- **Error Cases**:
  - Task ID doesn't exist → Error message
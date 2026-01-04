# Quickstart Guide: CLI Todo Application

## Prerequisites
- Python 3.13+
- UV package manager

## Setup
1. Clone the repository
2. Navigate to the project directory
3. Install dependencies: `uv sync` (if any dependencies are added later)

## Usage
Run the application using: `python -m src.cli.main`

### Available Commands
- `add "task title" "optional description"` - Add a new task
- `list` - View all tasks with status indicators
- `update <id> "new title" "optional new description"` - Update an existing task
- `delete <id>` - Delete a task by ID
- `complete <id>` - Mark a task as complete
- `incomplete <id>` - Mark a task as incomplete

### Examples
- Add a task: `python -m src.cli.main add "Buy groceries" "Milk, bread, eggs"`
- View tasks: `python -m src.cli.main list`
- Mark complete: `python -m src.cli.main complete 1`
- Update task: `python -m src.cli.main update 1 "Updated title" "Updated description"`
# CLI Todo Application

A simple command-line interface (CLI) todo application built with Python. This application allows you to manage your tasks directly from the terminal.

## Features

- Add new tasks
- View all tasks with status indicators
- Update existing tasks
- Delete tasks
- Mark tasks as complete/incomplete

## Prerequisites

- Python 3.13+
- UV package manager (optional, for dependency management)

## Setup

1. Clone the repository
2. Navigate to the project directory
3. The application uses only Python standard library, so no additional dependencies are required

## Usage

Run the application using: `python -m src.cli.main [command] [arguments]`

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

## Architecture

The application follows clean architecture principles with clear separation of concerns:

- **Models**: Data structures only (`src/models/`)
- **Services**: Business logic (`src/services/`)
- **CLI**: User interaction (`src/cli/`)

## Testing

To run the tests:

```bash
python -m unittest discover tests/
```

## License

This project is open source and available under the [MIT License](LICENSE).

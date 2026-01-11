# CLI Todo Application

A simple command-line interface (CLI) todo application built with Python. This application allows you to manage your tasks directly from the terminal.

## Features

- Add new tasks
- View all tasks with status indicators
- Update existing tasks
- Delete tasks
- Mark tasks as complete/incomplete
- Set due dates for tasks
- Create recurring tasks (daily, weekly, monthly, custom)
- Set reminders for tasks
- Filter and sort tasks by various criteria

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
- `search <keyword>` - Search tasks by keyword
- `filter --filter <field:value>` - Filter tasks by criteria
- `sort --by <field>` - Sort tasks by criteria
- `recur <id> <type>` - Enable recurrence for a task
- `disable-recur <id>` - Disable recurrence for a task

### Advanced Features

#### Due Dates
- Add with due date: `python -m src.cli.main add "Task" --due-date "2023-12-31 17:00"`
- Update due date: `python -m src.cli.main update 1 "Title" --due-date "2023-12-31 18:00"`
- Clear due date: `python -m src.cli.main update 1 "Title" --clear-due-date`

#### Recurring Tasks
- Add recurring task: `python -m src.cli.main add "Water plants" --recurrence daily`
- Add custom recurring task: `python -m src.cli.main add "Backup files" --recurrence custom --recurrence-interval 7`
- Enable recurrence: `python -m src.cli.main recur 1 daily`
- Disable recurrence: `python -m src.cli.main disable-recur 1`

#### Reminders
- Add with reminder: `python -m src.cli.main add "Meeting" --due-date "2023-12-31 10:00" --reminder 30`
- Update reminder: `python -m src.cli.main update 1 "Title" --reminder 15`
- Toggle reminder: `python -m src.cli.main update 1 "Title" --toggle-reminder`

#### Filtering and Sorting
- Filter by due date: `python -m src.cli.main list --filter due-date:today`
- Filter by recurrence: `python -m src.cli.main list --filter recurrence:active`
- Sort by due date: `python -m src.cli.main list --sort due-date`
- Sort by recurrence: `python -m src.cli.main list --sort recurrence`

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

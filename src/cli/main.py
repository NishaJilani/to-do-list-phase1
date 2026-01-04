import argparse
import sys
from src.services.task_service import TaskService, TaskNotFoundError


def create_parser():
    """
    Create and configure the argument parser for the CLI.
    """
    parser = argparse.ArgumentParser(
        description="CLI Todo Application - Manage your tasks from the command line"
    )
    
    subparsers = parser.add_subparsers(dest='command', help='Available commands')
    
    # Add command
    add_parser = subparsers.add_parser('add', help='Add a new task')
    add_parser.add_argument('title', help='Title of the task')
    add_parser.add_argument('description', nargs='?', default='', help='Description of the task')
    
    # List command
    list_parser = subparsers.add_parser('list', help='List all tasks')
    
    # Update command
    update_parser = subparsers.add_parser('update', help='Update an existing task')
    update_parser.add_argument('id', type=int, help='ID of the task to update')
    update_parser.add_argument('title', help='New title for the task')
    update_parser.add_argument('description', nargs='?', default='', help='New description for the task')
    
    # Delete command
    delete_parser = subparsers.add_parser('delete', help='Delete a task')
    delete_parser.add_argument('id', type=int, help='ID of the task to delete')
    
    # Complete command
    complete_parser = subparsers.add_parser('complete', help='Mark a task as complete')
    complete_parser.add_argument('id', type=int, help='ID of the task to mark complete')
    
    # Incomplete command
    incomplete_parser = subparsers.add_parser('incomplete', help='Mark a task as incomplete')
    incomplete_parser.add_argument('id', type=int, help='ID of the task to mark incomplete')
    
    return parser


def handle_add(service: TaskService, args):
    """
    Handle the 'add' command.
    """
    try:
        task = service.add_task(args.title, args.description)
        print(f"Task added successfully with ID: {task.id}")
    except ValueError as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


def handle_list(service: TaskService, args):
    """
    Handle the 'list' command.
    """
    tasks = service.get_all_tasks()
    
    if not tasks:
        print("No tasks found.")
        return
    
    print("Task List:")
    for task in tasks:
        status = "[x]" if task.completed else "[ ]"
        print(f"{status} {task.id}: {task.title}")
        if task.description:
            print(f"    Description: {task.description}")
        print()


def handle_update(service: TaskService, args):
    """
    Handle the 'update' command.
    """
    try:
        task = service.update_task(args.id, args.title, args.description)
        print(f"Task {task.id} updated successfully")
    except TaskNotFoundError as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)
    except ValueError as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


def handle_delete(service: TaskService, args):
    """
    Handle the 'delete' command.
    """
    try:
        service.delete_task(args.id)
        print(f"Task {args.id} deleted successfully")
    except TaskNotFoundError as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


def handle_complete(service: TaskService, args):
    """
    Handle the 'complete' command.
    """
    try:
        task = service.mark_task_complete(args.id)
        print(f"Task {task.id} marked as complete")
    except TaskNotFoundError as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


def handle_incomplete(service: TaskService, args):
    """
    Handle the 'incomplete' command.
    """
    try:
        task = service.mark_task_incomplete(args.id)
        print(f"Task {task.id} marked as incomplete")
    except TaskNotFoundError as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


def main():
    """
    Main entry point for the CLI application.
    """
    parser = create_parser()
    args = parser.parse_args()

    # Initialize the task service with file storage
    service = TaskService(storage_file="tasks.json")

    # Map commands to their handlers
    handlers = {
        'add': handle_add,
        'list': handle_list,
        'update': handle_update,
        'delete': handle_delete,
        'complete': handle_complete,
        'incomplete': handle_incomplete
    }

    # If no command was provided, show help
    if args.command is None:
        parser.print_help()
        sys.exit(1)

    # Execute the appropriate handler
    handler = handlers.get(args.command)
    if handler:
        handler(service, args)
    else:
        print(f"Unknown command: {args.command}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
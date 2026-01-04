#!/usr/bin/env python3
"""
Test script to verify the CLI Todo application functionality.
"""
import sys
import os

# Add the src directory to the path so we can import modules
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from services.task_service import TaskService
from cli.main import handle_add, handle_list, handle_update, handle_delete, handle_complete, handle_incomplete

def create_mock_args(**kwargs):
    """Create a mock args object with the given attributes."""
    class MockArgs:
        pass
    args = MockArgs()
    for key, value in kwargs.items():
        setattr(args, key, value)
    return args

def test_functionality():
    """Test the core functionality of the task service."""
    print("Testing CLI Todo Application functionality...")
    
    # Initialize service
    service = TaskService()
    
    # Test adding a task
    print("\n1. Testing add task...")
    task = service.add_task("Test task", "Test description")
    print(f"Added task with ID: {task.id}, Title: {task.title}")
    
    # Test listing tasks
    print("\n2. Testing list tasks...")
    print("Task List:")
    for task in service.get_all_tasks():
        status = "[x]" if task.completed else "[ ]"
        print(f"  {status} {task.id}: {task.title}")
        if task.description:
            print(f"      Description: {task.description}")
    
    # Test updating a task
    print("\n3. Testing update task...")
    updated_task = service.update_task(task.id, "Updated task title", "Updated description")
    print(f"Updated task {updated_task.id}: {updated_task.title}")
    
    # Test marking as complete
    print("\n4. Testing mark complete...")
    completed_task = service.mark_task_complete(task.id)
    print(f"Marked task {completed_task.id} as complete")
    
    # Test listing again to see the completed status
    print("\n5. Testing list tasks after marking complete...")
    print("Task List:")
    for task in service.get_all_tasks():
        status = "[x]" if task.completed else "[ ]"
        print(f"  {status} {task.id}: {task.title}")
    
    # Test marking as incomplete
    print("\n6. Testing mark incomplete...")
    incomplete_task = service.mark_task_incomplete(task.id)
    print(f"Marked task {incomplete_task.id} as incomplete")
    
    # Test deleting a task
    print("\n7. Testing delete task...")
    service.delete_task(task.id)
    print(f"Deleted task with ID: {task.id}")
    
    # Test listing to confirm deletion
    print("\n8. Testing list tasks after deletion...")
    tasks = service.get_all_tasks()
    if tasks:
        print("Task List:")
        for task in tasks:
            status = "[x]" if task.completed else "[ ]"
            print(f"  {status} {task.id}: {task.title}")
    else:
        print("No tasks found.")
    
    print("\nAll tests completed successfully!")

if __name__ == "__main__":
    test_functionality()
import json
import os
from typing import Dict, List, Optional
from src.models.task import Task


class TaskNotFoundError(Exception):
    """Exception raised when a task with a specific ID is not found."""
    pass


class TaskService:
    """
    Service class to handle business logic for task operations.
    Uses file-based storage with in-memory caching for operations.
    """

    def __init__(self, storage_file="tasks.json"):
        """
        Initialize the task service with file-based storage.

        Args:
            storage_file (str): Path to the file where tasks will be stored
        """
        self._storage_file = storage_file
        self._tasks: Dict[int, Task] = {}
        self._next_id = 1
        self._load_from_file()

    def _load_from_file(self):
        """
        Load tasks from the storage file if it exists.
        """
        if os.path.exists(self._storage_file):
            try:
                with open(self._storage_file, 'r', encoding='utf-8') as f:
                    data = json.load(f)

                # Load tasks
                for task_data in data.get('tasks', []):
                    task = Task.from_dict(task_data)
                    self._tasks[task.id] = task

                # Set next ID based on the highest ID in the file
                if self._tasks:
                    self._next_id = max(self._tasks.keys()) + 1
                else:
                    self._next_id = 1
            except (json.JSONDecodeError, KeyError, ValueError) as e:
                print(f"Error loading tasks from file: {e}")
                # Initialize with empty storage if there's an error
                self._tasks = {}
                self._next_id = 1
        else:
            # If file doesn't exist, initialize with empty storage
            self._tasks = {}
            self._next_id = 1

    def _save_to_file(self):
        """
        Save tasks to the storage file.
        """
        try:
            # Prepare data to save
            tasks_data = [task.to_dict() for task in self._tasks.values()]
            data = {
                'tasks': tasks_data
            }

            with open(self._storage_file, 'w', encoding='utf-8') as f:
                json.dump(data, f, indent=2, ensure_ascii=False)
        except Exception as e:
            print(f"Error saving tasks to file: {e}")

    def add_task(self, title: str, description: str = "") -> Task:
        """
        Add a new task to the in-memory storage.

        Args:
            title (str): Title of the task (max 100 characters)
            description (str): Description of the task (max 1000 characters)

        Returns:
            Task: The newly created task with a unique ID
        """
        task = Task(self._next_id, title, description)
        self._tasks[self._next_id] = task
        self._next_id += 1
        self._save_to_file()  # Save to file after adding
        return task
    
    def get_task(self, task_id: int) -> Task:
        """
        Get a specific task by its ID.

        Args:
            task_id (int): The ID of the task to retrieve

        Returns:
            Task: The task with the specified ID

        Raises:
            TaskNotFoundError: If no task with the given ID exists
        """
        if task_id not in self._tasks:
            raise TaskNotFoundError(f"Task with ID {task_id} does not exist")
        return self._tasks[task_id]
    
    def get_all_tasks(self) -> List[Task]:
        """
        Get all tasks in the in-memory storage.

        Returns:
            List[Task]: A list of all tasks
        """
        return list(self._tasks.values())
    
    def update_task(self, task_id: int, title: Optional[str] = None, description: Optional[str] = None) -> Task:
        """
        Update an existing task.

        Args:
            task_id (int): The ID of the task to update
            title (str, optional): New title for the task
            description (str, optional): New description for the task

        Returns:
            Task: The updated task

        Raises:
            TaskNotFoundError: If no task with the given ID exists
        """
        if task_id not in self._tasks:
            raise TaskNotFoundError(f"Task with ID {task_id} does not exist")

        task = self._tasks[task_id]

        # Update title if provided
        if title is not None:
            if not title or title.strip() == "":
                raise ValueError("Task title cannot be empty or contain only whitespace")

            if len(title) > 100:
                raise ValueError("Task title must be 100 characters or less")

            task.title = title

        # Update description if provided
        if description is not None:
            if len(description) > 1000:
                raise ValueError("Task description must be 1000 characters or less")

            task.description = description

        self._save_to_file()  # Save to file after updating
        return task
    
    def delete_task(self, task_id: int) -> bool:
        """
        Delete a task by its ID.

        Args:
            task_id (int): The ID of the task to delete

        Returns:
            bool: True if the task was deleted, False if it didn't exist
        """
        if task_id not in self._tasks:
            raise TaskNotFoundError(f"Task with ID {task_id} does not exist")

        del self._tasks[task_id]
        self._save_to_file()  # Save to file after deletion
        return True
    
    def mark_task_complete(self, task_id: int) -> Task:
        """
        Mark a task as complete.

        Args:
            task_id (int): The ID of the task to mark as complete

        Returns:
            Task: The updated task marked as complete

        Raises:
            TaskNotFoundError: If no task with the given ID exists
        """
        if task_id not in self._tasks:
            raise TaskNotFoundError(f"Task with ID {task_id} does not exist")

        task = self._tasks[task_id]
        task.completed = True
        self._save_to_file()  # Save to file after marking complete
        return task
    
    def mark_task_incomplete(self, task_id: int) -> Task:
        """
        Mark a task as incomplete.

        Args:
            task_id (int): The ID of the task to mark as incomplete

        Returns:
            Task: The updated task marked as incomplete

        Raises:
            TaskNotFoundError: If no task with the given ID exists
        """
        if task_id not in self._tasks:
            raise TaskNotFoundError(f"Task with ID {task_id} does not exist")

        task = self._tasks[task_id]
        task.completed = False
        self._save_to_file()  # Save to file after marking incomplete
        return task
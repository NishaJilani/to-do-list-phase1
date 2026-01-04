from datetime import datetime
from typing import Optional


class Task:
    """
    Represents a single todo item in the application.
    """
    
    def __init__(self, task_id: int, title: str, description: str = "", completed: bool = False):
        """
        Initialize a Task instance.
        
        Args:
            task_id (int): Unique identifier for the task
            title (str): Title of the task (max 100 characters)
            description (str): Detailed description of the task (max 1000 characters)
            completed (bool): Status indicator, True if completed, False otherwise
        """
        if not title or title.strip() == "":
            raise ValueError("Task title cannot be empty or contain only whitespace")
        
        if len(title) > 100:
            raise ValueError("Task title must be 100 characters or less")
        
        if len(description) > 1000:
            raise ValueError("Task description must be 1000 characters or less")
        
        self.id = task_id
        self.title = title
        self.description = description
        self.completed = completed
        self.created_at = datetime.now()
    
    def __str__(self) -> str:
        """
        String representation of the task with status indicator.
        """
        status = "[x]" if self.completed else "[ ]"
        return f"{status} {self.id}: {self.title}"
    
    def to_dict(self) -> dict:
        """
        Convert the task to a dictionary representation.
        """
        return {
            "id": self.id,
            "title": self.title,
            "description": self.description,
            "completed": self.completed,
            "created_at": self.created_at.isoformat()
        }
    
    @classmethod
    def from_dict(cls, data: dict):
        """
        Create a Task instance from a dictionary representation.
        """
        task = cls(
            task_id=data["id"],
            title=data["title"],
            description=data.get("description", ""),
            completed=data.get("completed", False)
        )
        # Set created_at from the data if available
        if "created_at" in data:
            task.created_at = datetime.fromisoformat(data["created_at"])
        return task
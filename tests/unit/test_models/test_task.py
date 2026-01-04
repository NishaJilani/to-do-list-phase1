import unittest
from src.models.task import Task


class TestTask(unittest.TestCase):
    """
    Unit tests for the Task model.
    """
    
    def test_task_creation(self):
        """Test creating a task with valid parameters."""
        task = Task(1, "Test title", "Test description")
        self.assertEqual(task.id, 1)
        self.assertEqual(task.title, "Test title")
        self.assertEqual(task.description, "Test description")
        self.assertFalse(task.completed)
    
    def test_task_creation_defaults(self):
        """Test creating a task with default parameters."""
        task = Task(1, "Test title")
        self.assertEqual(task.id, 1)
        self.assertEqual(task.title, "Test title")
        self.assertEqual(task.description, "")
        self.assertFalse(task.completed)
    
    def test_task_creation_completed(self):
        """Test creating a completed task."""
        task = Task(1, "Test title", "Test description", completed=True)
        self.assertEqual(task.id, 1)
        self.assertEqual(task.title, "Test title")
        self.assertEqual(task.description, "Test description")
        self.assertTrue(task.completed)
    
    def test_task_title_empty(self):
        """Test creating a task with an empty title raises ValueError."""
        with self.assertRaises(ValueError):
            Task(1, "")
    
    def test_task_title_whitespace_only(self):
        """Test creating a task with whitespace-only title raises ValueError."""
        with self.assertRaises(ValueError):
            Task(1, "   ")
    
    def test_task_title_too_long(self):
        """Test creating a task with a title exceeding 100 characters raises ValueError."""
        long_title = "A" * 101
        with self.assertRaises(ValueError):
            Task(1, long_title)
    
    def test_task_description_too_long(self):
        """Test creating a task with a description exceeding 1000 characters raises ValueError."""
        long_description = "A" * 1001
        with self.assertRaises(ValueError):
            Task(1, "Test title", long_description)
    
    def test_task_str_representation(self):
        """Test the string representation of a task."""
        task = Task(1, "Test title")
        self.assertEqual(str(task), "[ ] 1: Test title")
        
        task.completed = True
        self.assertEqual(str(task), "[x] 1: Test title")
    
    def test_task_to_dict(self):
        """Test converting a task to dictionary."""
        task = Task(1, "Test title", "Test description")
        task_dict = task.to_dict()
        
        self.assertEqual(task_dict["id"], 1)
        self.assertEqual(task_dict["title"], "Test title")
        self.assertEqual(task_dict["description"], "Test description")
        self.assertEqual(task_dict["completed"], False)
        self.assertIn("created_at", task_dict)
    
    def test_task_from_dict(self):
        """Test creating a task from dictionary."""
        task_data = {
            "id": 1,
            "title": "Test title",
            "description": "Test description",
            "completed": True
        }
        task = Task.from_dict(task_data)
        
        self.assertEqual(task.id, 1)
        self.assertEqual(task.title, "Test title")
        self.assertEqual(task.description, "Test description")
        self.assertTrue(task.completed)


if __name__ == '__main__':
    unittest.main()
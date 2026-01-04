import unittest
from src.services.task_service import TaskService, TaskNotFoundError
from src.models.task import Task


class TestTaskService(unittest.TestCase):
    """
    Unit tests for the TaskService.
    """
    
    def setUp(self):
        """Set up a fresh TaskService instance for each test."""
        self.service = TaskService()
    
    def test_add_task(self):
        """Test adding a new task."""
        task = self.service.add_task("Test title", "Test description")
        
        self.assertEqual(task.id, 1)
        self.assertEqual(task.title, "Test title")
        self.assertEqual(task.description, "Test description")
        self.assertFalse(task.completed)
        
        # Verify the task was stored
        retrieved_task = self.service.get_task(1)
        self.assertEqual(retrieved_task.id, 1)
        self.assertEqual(retrieved_task.title, "Test title")
    
    def test_add_task_no_description(self):
        """Test adding a task without a description."""
        task = self.service.add_task("Test title")
        
        self.assertEqual(task.id, 1)
        self.assertEqual(task.title, "Test title")
        self.assertEqual(task.description, "")
    
    def test_get_task(self):
        """Test retrieving an existing task."""
        added_task = self.service.add_task("Test title")
        retrieved_task = self.service.get_task(added_task.id)
        
        self.assertEqual(added_task.id, retrieved_task.id)
        self.assertEqual(added_task.title, retrieved_task.title)
        self.assertEqual(added_task.description, retrieved_task.description)
        self.assertEqual(added_task.completed, retrieved_task.completed)
    
    def test_get_task_not_found(self):
        """Test retrieving a non-existent task raises TaskNotFoundError."""
        with self.assertRaises(TaskNotFoundError):
            self.service.get_task(999)
    
    def test_get_all_tasks(self):
        """Test retrieving all tasks."""
        task1 = self.service.add_task("Task 1")
        task2 = self.service.add_task("Task 2")
        task3 = self.service.add_task("Task 3")
        
        all_tasks = self.service.get_all_tasks()
        
        self.assertEqual(len(all_tasks), 3)
        self.assertIn(task1, all_tasks)
        self.assertIn(task2, all_tasks)
        self.assertIn(task3, all_tasks)
    
    def test_get_all_tasks_empty(self):
        """Test retrieving all tasks when none exist."""
        all_tasks = self.service.get_all_tasks()
        self.assertEqual(len(all_tasks), 0)
    
    def test_update_task(self):
        """Test updating an existing task."""
        task = self.service.add_task("Original title", "Original description")
        
        updated_task = self.service.update_task(task.id, "New title", "New description")
        
        self.assertEqual(updated_task.id, task.id)
        self.assertEqual(updated_task.title, "New title")
        self.assertEqual(updated_task.description, "New description")
        self.assertFalse(updated_task.completed)
    
    def test_update_task_partial(self):
        """Test updating only the title or description of a task."""
        task = self.service.add_task("Original title", "Original description")
        
        # Update only the title
        updated_task = self.service.update_task(task.id, title="New title")
        self.assertEqual(updated_task.title, "New title")
        self.assertEqual(updated_task.description, "Original description")
        
        # Update only the description
        updated_task = self.service.update_task(task.id, description="New description")
        self.assertEqual(updated_task.title, "New title")
        self.assertEqual(updated_task.description, "New description")
    
    def test_update_task_not_found(self):
        """Test updating a non-existent task raises TaskNotFoundError."""
        with self.assertRaises(TaskNotFoundError):
            self.service.update_task(999, "New title")
    
    def test_update_task_invalid_title(self):
        """Test updating a task with an invalid title raises ValueError."""
        task = self.service.add_task("Original title")
        
        with self.assertRaises(ValueError):
            self.service.update_task(task.id, title="")
        
        with self.assertRaises(ValueError):
            self.service.update_task(task.id, title="   ")
        
        with self.assertRaises(ValueError):
            self.service.update_task(task.id, title="A" * 101)
    
    def test_update_task_invalid_description(self):
        """Test updating a task with an invalid description raises ValueError."""
        task = self.service.add_task("Original title")
        
        with self.assertRaises(ValueError):
            self.service.update_task(task.id, description="A" * 1001)
    
    def test_delete_task(self):
        """Test deleting an existing task."""
        task = self.service.add_task("Test title")
        
        result = self.service.delete_task(task.id)
        self.assertTrue(result)
        
        # Verify the task no longer exists
        with self.assertRaises(TaskNotFoundError):
            self.service.get_task(task.id)
    
    def test_delete_task_not_found(self):
        """Test deleting a non-existent task raises TaskNotFoundError."""
        with self.assertRaises(TaskNotFoundError):
            self.service.delete_task(999)
    
    def test_mark_task_complete(self):
        """Test marking a task as complete."""
        task = self.service.add_task("Test title")
        self.assertFalse(task.completed)
        
        completed_task = self.service.mark_task_complete(task.id)
        self.assertTrue(completed_task.completed)
    
    def test_mark_task_complete_not_found(self):
        """Test marking a non-existent task as complete raises TaskNotFoundError."""
        with self.assertRaises(TaskNotFoundError):
            self.service.mark_task_complete(999)
    
    def test_mark_task_incomplete(self):
        """Test marking a task as incomplete."""
        task = self.service.add_task("Test title")
        task.completed = True  # Mark as complete first
        self.assertTrue(task.completed)
        
        incomplete_task = self.service.mark_task_incomplete(task.id)
        self.assertFalse(incomplete_task.completed)
    
    def test_mark_task_incomplete_not_found(self):
        """Test marking a non-existent task as incomplete raises TaskNotFoundError."""
        with self.assertRaises(TaskNotFoundError):
            self.service.mark_task_incomplete(999)


if __name__ == '__main__':
    unittest.main()
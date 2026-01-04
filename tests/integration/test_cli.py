import unittest
from src.cli.main import handle_complete, handle_incomplete
from src.services.task_service import TaskService, TaskNotFoundError
from unittest.mock import patch
from io import StringIO
import sys


class TestCLITaskComplete(unittest.TestCase):
    """
    Integration tests for the CLI complete command.
    """
    
    def setUp(self):
        """Set up a TaskService with a task for testing."""
        self.service = TaskService()
        self.task = self.service.add_task("Test title", "Test description")
        # Ensure the task is initially incomplete
        self.assertFalse(self.task.completed)
    
    @patch('sys.stdout', new_callable=StringIO)
    def test_complete_command(self, mock_stdout):
        """Test marking a task as complete via CLI command."""
        # Create a mock args object
        class MockArgs:
            id = 1
        
        args = MockArgs()
        
        # Call the handle_complete function
        handle_complete(self.service, args)
        
        # Get the output
        output = mock_stdout.getvalue()
        
        # Check that the output indicates success
        self.assertIn("Task 1 marked as complete", output)
        
        # Verify the task was updated in the service
        completed_task = self.service.get_task(1)
        self.assertTrue(completed_task.completed)
    
    @patch('sys.stderr', new_callable=StringIO)
    def test_complete_command_not_found(self, mock_stderr):
        """Test marking a non-existent task as complete via CLI command."""
        # Create a mock args object with invalid ID
        class MockArgs:
            id = 999
        
        args = MockArgs()
        
        # Call the handle_complete function, which should raise SystemExit
        with self.assertRaises(SystemExit):
            handle_complete(self.service, args)
        
        # Get the error output
        error_output = mock_stderr.getvalue()
        
        # Check that the output indicates an error
        self.assertIn("Error:", error_output)


class TestCLITaskIncomplete(unittest.TestCase):
    """
    Integration tests for the CLI incomplete command.
    """
    
    def setUp(self):
        """Set up a TaskService with a completed task for testing."""
        self.service = TaskService()
        self.task = self.service.add_task("Test title", "Test description")
        # Mark the task as complete first
        self.service.mark_task_complete(1)
        self.assertTrue(self.task.completed)
    
    @patch('sys.stdout', new_callable=StringIO)
    def test_incomplete_command(self, mock_stdout):
        """Test marking a task as incomplete via CLI command."""
        # Create a mock args object
        class MockArgs:
            id = 1
        
        args = MockArgs()
        
        # Call the handle_incomplete function
        handle_incomplete(self.service, args)
        
        # Get the output
        output = mock_stdout.getvalue()
        
        # Check that the output indicates success
        self.assertIn("Task 1 marked as incomplete", output)
        
        # Verify the task was updated in the service
        incomplete_task = self.service.get_task(1)
        self.assertFalse(incomplete_task.completed)
    
    @patch('sys.stderr', new_callable=StringIO)
    def test_incomplete_command_not_found(self, mock_stderr):
        """Test marking a non-existent task as incomplete via CLI command."""
        # Create a mock args object with invalid ID
        class MockArgs:
            id = 999
        
        args = MockArgs()
        
        # Call the handle_incomplete function, which should raise SystemExit
        with self.assertRaises(SystemExit):
            handle_incomplete(self.service, args)
        
        # Get the error output
        error_output = mock_stderr.getvalue()
        
        # Check that the output indicates an error
        self.assertIn("Error:", error_output)


if __name__ == '__main__':
    unittest.main()
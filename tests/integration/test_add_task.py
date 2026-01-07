"""
Integration tests for the add task functionality in the Todo In-Memory Python Console App.
"""
import sys
from io import StringIO
from unittest.mock import patch
from src.manager.todo_manager import TodoManager


class TestAddTaskIntegration:
    """Integration tests for the add task functionality."""

    def test_add_task_through_manager_integration(self):
        """Test the complete add task flow through the manager."""
        manager = TodoManager()

        # Add a task
        task = manager.add_task("Buy groceries")

        # Verify the task was added correctly
        assert task.id == 1
        assert task.title == "Buy groceries"
        assert task.status == TaskStatus.PENDING

        # Verify the task is in the manager's list
        all_tasks = manager.get_all_tasks()
        assert len(all_tasks) == 1
        assert all_tasks[0].id == 1
        assert all_tasks[0].title == "Buy groceries"
        assert all_tasks[0].status == TaskStatus.PENDING

    def test_add_multiple_tasks_increments_ids_correctly(self):
        """Test adding multiple tasks increments IDs correctly."""
        manager = TodoManager()

        # Add multiple tasks
        task1 = manager.add_task("First task")
        task2 = manager.add_task("Second task")
        task3 = manager.add_task("Third task")

        # Verify IDs are sequential
        assert task1.id == 1
        assert task2.id == 2
        assert task3.id == 3

        # Verify all tasks are in the manager's list
        all_tasks = manager.get_all_tasks()
        assert len(all_tasks) == 3

    def test_add_task_with_validation_integration(self):
        """Test that validation works when adding tasks through the manager."""
        manager = TodoManager()

        # Test that empty titles are rejected
        try:
            manager.add_task("")
            assert False, "Expected ValueError was not raised"
        except ValueError as e:
            assert "Task title cannot be empty" in str(e)

        # Test that long titles are rejected
        try:
            long_title = "x" * 501
            manager.add_task(long_title)
            assert False, "Expected ValueError was not raised"
        except ValueError as e:
            assert "Task title cannot exceed 500 characters" in str(e)

        # Verify no tasks were added due to validation errors
        assert len(manager.get_all_tasks()) == 0

    def test_add_task_then_retrieve_integration(self):
        """Test adding a task and then retrieving it."""
        manager = TodoManager()

        # Add a task
        added_task = manager.add_task("Test task for retrieval")

        # Retrieve the same task by ID
        retrieved_task = manager.get_task_by_id(added_task.id)

        # Verify they are the same
        assert retrieved_task is not None
        assert retrieved_task.id == added_task.id
        assert retrieved_task.title == added_task.title
        assert retrieved_task.status == added_task.status

    def test_add_task_then_update_integration(self):
        """Test adding a task and then updating its title."""
        manager = TodoManager()

        # Add a task
        original_task = manager.add_task("Original title")

        # Update the task
        success = manager.update_task_title(original_task.id, "Updated title")

        # Verify the update was successful
        assert success is True

        # Retrieve and verify the updated task
        updated_task = manager.get_task_by_id(original_task.id)
        assert updated_task.title == "Updated title"

    def test_add_task_then_mark_done_integration(self):
        """Test adding a task and then marking it as done."""
        manager = TodoManager()

        # Add a task
        task = manager.add_task("Task to complete")

        # Mark it as done
        success = manager.mark_task_done(task.id)

        # Verify the completion was successful
        assert success is True

        # Retrieve and verify the status
        completed_task = manager.get_task_by_id(task.id)
        assert completed_task.status == TaskStatus.DONE


# Import TaskStatus at the module level for the tests to work
from src.models.todo_model import TaskStatus
"""
Unit tests for the delete task functionality in the Todo In-Memory Python Console App.
"""
import pytest
from src.manager.todo_manager import TodoManager
from src.models.todo_model import Task, TaskStatus


class TestDeleteTask:
    """Test cases for the delete task functionality."""

    def test_delete_task_successfully(self):
        """Test that deleting a task works successfully."""
        manager = TodoManager()
        task = manager.add_task("Task to delete")

        result = manager.delete_task(task.id)

        assert result is True
        assert manager.get_task_by_id(task.id) is None
        assert len(manager.get_all_tasks()) == 0

    def test_delete_task_returns_false_for_nonexistent_task(self):
        """Test that deleting a non-existent task returns False."""
        manager = TodoManager()
        manager.add_task("Existing task")

        result = manager.delete_task(999)

        assert result is False
        assert len(manager.get_all_tasks()) == 1  # Original task still exists

    def test_delete_one_task_from_multiple(self):
        """Test deleting one task from multiple tasks."""
        manager = TodoManager()
        task1 = manager.add_task("Task 1")
        task2 = manager.add_task("Task 2")
        task3 = manager.add_task("Task 3")

        result = manager.delete_task(task2.id)

        assert result is True
        assert manager.get_task_by_id(task2.id) is None  # Deleted task is gone
        assert manager.get_task_by_id(task1.id) is not None  # Other tasks remain
        assert manager.get_task_by_id(task3.id) is not None
        assert len(manager.get_all_tasks()) == 2

    def test_delete_task_preserves_ids_of_other_tasks(self):
        """Test that deleting a task doesn't affect IDs of other tasks."""
        manager = TodoManager()
        task1 = manager.add_task("Task 1")
        task2 = manager.add_task("Task 2")
        task3 = manager.add_task("Task 3")

        # Verify initial IDs
        assert task1.id == 1
        assert task2.id == 2
        assert task3.id == 3

        # Delete task2
        manager.delete_task(task2.id)

        # Verify remaining tasks still have their original IDs
        remaining_tasks = manager.get_all_tasks()
        remaining_ids = [t.id for t in remaining_tasks]
        assert 1 in remaining_ids  # task1.id
        assert 2 not in remaining_ids  # task2.id (deleted)
        assert 3 in remaining_ids  # task3.id

    def test_delete_task_with_different_statuses(self):
        """Test deleting tasks with different statuses."""
        manager = TodoManager()
        pending_task = manager.add_task("Pending task")
        done_task = manager.add_task("Done task")
        manager.mark_task_done(done_task.id)

        # Delete the done task
        result = manager.delete_task(done_task.id)

        assert result is True
        assert manager.get_task_by_id(done_task.id) is None

        # Verify pending task still exists
        remaining_task = manager.get_task_by_id(pending_task.id)
        assert remaining_task is not None
        assert remaining_task.status == TaskStatus.PENDING

    def test_delete_all_tasks(self):
        """Test deleting all tasks."""
        manager = TodoManager()
        task1 = manager.add_task("Task 1")
        task2 = manager.add_task("Task 2")
        task3 = manager.add_task("Task 3")

        # Delete all tasks
        result1 = manager.delete_task(task1.id)
        result2 = manager.delete_task(task2.id)
        result3 = manager.delete_task(task3.id)

        assert result1 is True
        assert result2 is True
        assert result3 is True
        assert len(manager.get_all_tasks()) == 0

    def test_delete_task_then_verify_get_all_tasks(self):
        """Test that deleted tasks are not returned by get_all_tasks."""
        manager = TodoManager()
        task1 = manager.add_task("Task 1")
        task2 = manager.add_task("Task 2")

        # Delete task1
        manager.delete_task(task1.id)

        # Get all tasks and verify only task2 remains
        all_tasks = manager.get_all_tasks()
        assert len(all_tasks) == 1
        assert all_tasks[0].id == task2.id

    def test_delete_task_then_try_to_access(self):
        """Test that accessing a deleted task returns None."""
        manager = TodoManager()
        task = manager.add_task("Task to delete")

        # Delete the task
        manager.delete_task(task.id)

        # Try to access the deleted task
        retrieved_task = manager.get_task_by_id(task.id)
        assert retrieved_task is None

        # Try to perform operations on the deleted task
        update_result = manager.update_task_title(task.id, "New title")
        assert update_result is False

        mark_done_result = manager.mark_task_done(task.id)
        assert mark_done_result is False

        delete_result = manager.delete_task(task.id)
        assert delete_result is False

    def test_delete_task_preserves_next_id_generation(self):
        """Test that deleting tasks doesn't affect the next ID generation."""
        manager = TodoManager()
        task1 = manager.add_task("Task 1")
        task2 = manager.add_task("Task 2")

        # Delete the first task
        manager.delete_task(task1.id)

        # Add a new task - it should get the next available ID
        new_task = manager.add_task("New task")
        assert new_task.id == 3  # Next ID after 1 and 2

    def test_delete_task_with_completed_status(self):
        """Test deleting a task that has been marked as done."""
        manager = TodoManager()
        task = manager.add_task("Task to complete then delete")
        manager.mark_task_done(task.id)

        # Verify it's done before deletion
        done_task = manager.get_task_by_id(task.id)
        assert done_task.status == TaskStatus.DONE

        # Delete the completed task
        result = manager.delete_task(task.id)

        assert result is True
        assert manager.get_task_by_id(task.id) is None
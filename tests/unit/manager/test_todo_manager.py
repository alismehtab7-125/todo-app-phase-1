"""
Unit tests for the TodoManager in the Todo In-Memory Python Console App.
"""
import pytest
from src.manager.todo_manager import TodoManager
from src.models.todo_model import Task, TaskStatus


class TestTodoManager:
    """Test cases for the TodoManager."""

    def test_initial_state(self):
        """Test that TodoManager starts with empty task list and ID=1."""
        manager = TodoManager()

        assert len(manager.get_all_tasks()) == 0
        assert manager.get_next_id() == 1

    def test_add_task_creates_task_with_correct_attributes(self):
        """Test that adding a task creates it with correct attributes."""
        manager = TodoManager()

        task = manager.add_task("Test task")

        assert task.id == 1
        assert task.title == "Test task"
        assert task.status == TaskStatus.PENDING
        assert len(manager.get_all_tasks()) == 1

    def test_add_task_increments_id(self):
        """Test that adding multiple tasks increments the ID."""
        manager = TodoManager()

        task1 = manager.add_task("First task")
        task2 = manager.add_task("Second task")

        assert task1.id == 1
        assert task2.id == 2
        assert manager.get_next_id() == 3

    def test_add_task_with_empty_title_raises_error(self):
        """Test that adding a task with empty title raises ValueError."""
        manager = TodoManager()

        with pytest.raises(ValueError, match="Task title cannot be empty"):
            manager.add_task("")

    def test_add_task_with_whitespace_only_title_raises_error(self):
        """Test that adding a task with whitespace-only title raises ValueError."""
        manager = TodoManager()

        with pytest.raises(ValueError, match="Task title cannot be empty"):
            manager.add_task("   ")

    def test_add_task_with_long_title_raises_error(self):
        """Test that adding a task with title exceeding 500 chars raises ValueError."""
        manager = TodoManager()
        long_title = "x" * 501

        with pytest.raises(ValueError, match="Task title cannot exceed 500 characters"):
            manager.add_task(long_title)

    def test_get_all_tasks_returns_copy_of_list(self):
        """Test that get_all_tasks returns a copy of the internal list."""
        manager = TodoManager()
        manager.add_task("Test task")

        tasks = manager.get_all_tasks()
        tasks.clear()  # This should not affect the internal list

        assert len(manager.get_all_tasks()) == 1

    def test_get_task_by_id_returns_correct_task(self):
        """Test that get_task_by_id returns the correct task."""
        manager = TodoManager()
        task = manager.add_task("Test task")

        retrieved_task = manager.get_task_by_id(task.id)

        assert retrieved_task is not None
        assert retrieved_task.id == task.id
        assert retrieved_task.title == task.title

    def test_get_task_by_id_returns_none_for_nonexistent_id(self):
        """Test that get_task_by_id returns None for non-existent ID."""
        manager = TodoManager()
        manager.add_task("Test task")

        retrieved_task = manager.get_task_by_id(999)

        assert retrieved_task is None

    def test_update_task_title_updates_correctly(self):
        """Test that update_task_title updates the task title correctly."""
        manager = TodoManager()
        task = manager.add_task("Old title")

        result = manager.update_task_title(task.id, "New title")

        assert result is True
        updated_task = manager.get_task_by_id(task.id)
        assert updated_task.title == "New title"

    def test_update_task_title_returns_false_for_nonexistent_id(self):
        """Test that update_task_title returns False for non-existent ID."""
        manager = TodoManager()
        manager.add_task("Test task")

        result = manager.update_task_title(999, "New title")

        assert result is False

    def test_update_task_title_with_empty_title_raises_error(self):
        """Test that updating a task with empty title raises ValueError."""
        manager = TodoManager()
        task = manager.add_task("Test title")

        with pytest.raises(ValueError, match="Task title cannot be empty"):
            manager.update_task_title(task.id, "")

    def test_mark_task_done_updates_status(self):
        """Test that mark_task_done updates the task status to DONE."""
        manager = TodoManager()
        task = manager.add_task("Test task")

        result = manager.mark_task_done(task.id)

        assert result is True
        updated_task = manager.get_task_by_id(task.id)
        assert updated_task.status == TaskStatus.DONE

    def test_mark_task_done_returns_false_for_nonexistent_id(self):
        """Test that mark_task_done returns False for non-existent ID."""
        manager = TodoManager()
        manager.add_task("Test task")

        result = manager.mark_task_done(999)

        assert result is False

    def test_delete_task_removes_task(self):
        """Test that delete_task removes the task from the list."""
        manager = TodoManager()
        task = manager.add_task("Test task")

        result = manager.delete_task(task.id)

        assert result is True
        assert manager.get_task_by_id(task.id) is None
        assert len(manager.get_all_tasks()) == 0

    def test_delete_task_returns_false_for_nonexistent_id(self):
        """Test that delete_task returns False for non-existent ID."""
        manager = TodoManager()
        manager.add_task("Test task")

        result = manager.delete_task(999)

        assert result is False

    def test_get_tasks_by_status_filters_correctly(self):
        """Test that get_tasks_by_status returns tasks with matching status."""
        manager = TodoManager()
        pending_task = manager.add_task("Pending task")
        done_task = manager.add_task("Done task")
        manager.mark_task_done(done_task.id)

        pending_tasks = manager.get_tasks_by_status(TaskStatus.PENDING)
        done_tasks = manager.get_tasks_by_status(TaskStatus.DONE)

        assert len(pending_tasks) == 1
        assert pending_tasks[0].id == pending_task.id
        assert len(done_tasks) == 1
        assert done_tasks[0].id == done_task.id

    def test_multiple_operations_on_same_manager(self):
        """Test multiple operations on the same manager instance."""
        manager = TodoManager()

        # Add tasks
        task1 = manager.add_task("First task")
        task2 = manager.add_task("Second task")
        task3 = manager.add_task("Third task")

        # Verify all tasks exist
        all_tasks = manager.get_all_tasks()
        assert len(all_tasks) == 3

        # Update a task
        manager.update_task_title(task2.id, "Updated task")
        updated_task = manager.get_task_by_id(task2.id)
        assert updated_task.title == "Updated task"

        # Mark a task as done
        manager.mark_task_done(task1.id)
        done_task = manager.get_task_by_id(task1.id)
        assert done_task.status == TaskStatus.DONE

        # Delete a task
        manager.delete_task(task3.id)
        assert manager.get_task_by_id(task3.id) is None
        assert len(manager.get_all_tasks()) == 2
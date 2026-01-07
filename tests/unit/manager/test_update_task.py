"""
Unit tests for the update task functionality in the Todo In-Memory Python Console App.
"""
import pytest
from src.manager.todo_manager import TodoManager
from src.models.todo_model import Task, TaskStatus


class TestUpdateTask:
    """Test cases for the update task functionality."""

    def test_update_task_title_successfully(self):
        """Test that updating a task's title works successfully."""
        manager = TodoManager()
        task = manager.add_task("Original title")

        result = manager.update_task_title(task.id, "New title")

        assert result is True
        updated_task = manager.get_task_by_id(task.id)
        assert updated_task.title == "New title"

    def test_update_task_title_returns_false_for_nonexistent_task(self):
        """Test that updating a non-existent task returns False."""
        manager = TodoManager()
        manager.add_task("Existing task")

        result = manager.update_task_title(999, "New title")

        assert result is False

    def test_update_task_title_with_empty_title_raises_error(self):
        """Test that updating a task with empty title raises ValueError."""
        manager = TodoManager()
        task = manager.add_task("Original title")

        with pytest.raises(ValueError, match="Task title cannot be empty"):
            manager.update_task_title(task.id, "")

    def test_update_task_title_with_whitespace_only_raises_error(self):
        """Test that updating a task with whitespace-only title raises ValueError."""
        manager = TodoManager()
        task = manager.add_task("Original title")

        with pytest.raises(ValueError, match="Task title cannot be empty"):
            manager.update_task_title(task.id, "   ")

    def test_update_task_title_with_long_title_raises_error(self):
        """Test that updating a task with title exceeding 500 chars raises ValueError."""
        manager = TodoManager()
        task = manager.add_task("Original title")
        long_title = "x" * 501

        with pytest.raises(ValueError, match="Task title cannot exceed 500 characters"):
            manager.update_task_title(task.id, long_title)

    def test_update_task_title_preserves_other_attributes(self):
        """Test that updating a task's title preserves other attributes like status."""
        manager = TodoManager()
        original_task = manager.add_task("Original title")
        manager.mark_task_done(original_task.id)  # Mark as done first

        result = manager.update_task_title(original_task.id, "Updated title")

        assert result is True
        updated_task = manager.get_task_by_id(original_task.id)
        assert updated_task.title == "Updated title"
        assert updated_task.id == original_task.id  # ID should remain the same
        assert updated_task.status == TaskStatus.DONE  # Status should be preserved

    def test_update_task_title_multiple_times(self):
        """Test that a task's title can be updated multiple times."""
        manager = TodoManager()
        task = manager.add_task("Original title")

        # Update the title multiple times
        result1 = manager.update_task_title(task.id, "First update")
        assert result1 is True

        result2 = manager.update_task_title(task.id, "Second update")
        assert result2 is True

        result3 = manager.update_task_title(task.id, "Final update")
        assert result3 is True

        # Verify final title
        updated_task = manager.get_task_by_id(task.id)
        assert updated_task.title == "Final update"

    def test_update_task_title_only_affects_targeted_task(self):
        """Test that updating one task's title doesn't affect other tasks."""
        manager = TodoManager()
        task1 = manager.add_task("Task 1")
        task2 = manager.add_task("Task 2")
        task3 = manager.add_task("Task 3")

        # Update only task2's title
        result = manager.update_task_title(task2.id, "Updated task 2")

        assert result is True

        # Verify other tasks are unaffected
        t1 = manager.get_task_by_id(task1.id)
        t2 = manager.get_task_by_id(task2.id)
        t3 = manager.get_task_by_id(task3.id)

        assert t1.title == "Task 1"
        assert t2.title == "Updated task 2"
        assert t3.title == "Task 3"

    def test_update_task_title_with_special_characters(self):
        """Test that updating a task's title with special characters works."""
        manager = TodoManager()
        task = manager.add_task("Original title")
        special_title = "Title with special chars: !@#$%^&*()_+-=[]{}|;':\",./<>?"

        result = manager.update_task_title(task.id, special_title)

        assert result is True
        updated_task = manager.get_task_by_id(task.id)
        assert updated_task.title == special_title

    def test_update_task_title_with_unicode_characters(self):
        """Test that updating a task's title with Unicode characters works."""
        manager = TodoManager()
        task = manager.add_task("Original title")
        unicode_title = "Title with unicode: café, naïve, résumé, 寿司"

        result = manager.update_task_title(task.id, unicode_title)

        assert result is True
        updated_task = manager.get_task_by_id(task.id)
        assert updated_task.title == unicode_title

    def test_update_task_title_then_verify_through_get_all_tasks(self):
        """Test that updated task title is reflected when retrieved via get_all_tasks."""
        manager = TodoManager()
        task = manager.add_task("Original title")

        # Update the title
        manager.update_task_title(task.id, "Updated title")

        # Get all tasks and verify the update
        all_tasks = manager.get_all_tasks()
        updated_task = next((t for t in all_tasks if t.id == task.id), None)

        assert updated_task is not None
        assert updated_task.title == "Updated title"

    def test_update_task_title_validation_prevents_changes(self):
        """Test that validation errors prevent title changes."""
        manager = TodoManager()
        original_task = manager.add_task("Original title")

        # Try to update with invalid title (empty)
        try:
            manager.update_task_title(original_task.id, "")
            assert False, "Expected ValueError was not raised"
        except ValueError:
            pass  # Expected

        # Verify the original title is preserved
        preserved_task = manager.get_task_by_id(original_task.id)
        assert preserved_task.title == "Original title"
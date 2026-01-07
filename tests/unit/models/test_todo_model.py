"""
Unit tests for the Task model in the Todo In-Memory Python Console App.
"""
import pytest
from src.models.todo_model import Task, TaskStatus


class TestTaskModel:
    """Test cases for the Task model."""

    def test_create_task_with_valid_data(self):
        """Test creating a task with valid data."""
        task = Task(id=1, title="Test task", status=TaskStatus.PENDING)

        assert task.id == 1
        assert task.title == "Test task"
        assert task.status == TaskStatus.PENDING

    def test_create_task_defaults_to_pending(self):
        """Test that a task defaults to pending status if not specified."""
        task = Task(id=1, title="Test task")

        assert task.status == TaskStatus.PENDING

    def test_create_task_with_done_status(self):
        """Test creating a task with done status."""
        task = Task(id=1, title="Test task", status=TaskStatus.DONE)

        assert task.status == TaskStatus.DONE

    def test_mark_task_done(self):
        """Test marking a task as done."""
        task = Task(id=1, title="Test task", status=TaskStatus.PENDING)

        task.mark_done()

        assert task.status == TaskStatus.DONE

    def test_update_task_title(self):
        """Test updating a task's title."""
        task = Task(id=1, title="Old title", status=TaskStatus.PENDING)

        task.update_title("New title")

        assert task.title == "New title"

    def test_update_task_title_strips_whitespace(self):
        """Test that updating a task's title strips leading/trailing whitespace."""
        task = Task(id=1, title="Old title", status=TaskStatus.PENDING)

        task.update_title("  New title with spaces  ")

        assert task.title == "New title with spaces"

    def test_create_task_with_empty_title_raises_error(self):
        """Test that creating a task with an empty title raises ValueError."""
        with pytest.raises(ValueError, match="Task title cannot be empty"):
            Task(id=1, title="", status=TaskStatus.PENDING)

    def test_create_task_with_whitespace_only_title_raises_error(self):
        """Test that creating a task with whitespace-only title raises ValueError."""
        with pytest.raises(ValueError, match="Task title cannot be empty"):
            Task(id=1, title="   ", status=TaskStatus.PENDING)

    def test_create_task_with_long_title_raises_error(self):
        """Test that creating a task with a title exceeding 500 chars raises ValueError."""
        long_title = "x" * 501

        with pytest.raises(ValueError, match="Task title cannot exceed 500 characters"):
            Task(id=1, title=long_title, status=TaskStatus.PENDING)

    def test_update_task_with_empty_title_raises_error(self):
        """Test that updating a task with an empty title raises ValueError."""
        task = Task(id=1, title="Valid title", status=TaskStatus.PENDING)

        with pytest.raises(ValueError, match="Task title cannot be empty"):
            task.update_title("")

    def test_update_task_with_whitespace_only_title_raises_error(self):
        """Test that updating a task with whitespace-only title raises ValueError."""
        task = Task(id=1, title="Valid title", status=TaskStatus.PENDING)

        with pytest.raises(ValueError, match="Task title cannot be empty"):
            task.update_title("   ")

    def test_update_task_with_long_title_raises_error(self):
        """Test that updating a task with a title exceeding 500 chars raises ValueError."""
        task = Task(id=1, title="Valid title", status=TaskStatus.PENDING)
        long_title = "x" * 501

        with pytest.raises(ValueError, match="Task title cannot exceed 500 characters"):
            task.update_title(long_title)

    def test_to_dict_returns_correct_format(self):
        """Test that to_dict returns the correct dictionary format."""
        task = Task(id=1, title="Test task", status=TaskStatus.DONE)
        expected_dict = {
            "id": 1,
            "title": "Test task",
            "status": "done"
        }

        result = task.to_dict()

        assert result == expected_dict
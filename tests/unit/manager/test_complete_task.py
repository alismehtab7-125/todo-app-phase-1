"""
Unit tests for the complete task functionality in the Todo In-Memory Python Console App.
"""
import pytest
from src.manager.todo_manager import TodoManager
from src.models.todo_model import Task, TaskStatus


class TestCompleteTask:
    """Test cases for the complete task functionality."""

    def test_mark_task_done_changes_status_from_pending_to_done(self):
        """Test that marking a task as done changes its status from pending to done."""
        manager = TodoManager()
        task = manager.add_task("Test task")

        # Verify initial status
        assert task.status == TaskStatus.PENDING

        # Mark as done
        result = manager.mark_task_done(task.id)

        # Verify result and status change
        assert result is True
        updated_task = manager.get_task_by_id(task.id)
        assert updated_task.status == TaskStatus.DONE

    def test_mark_task_done_returns_false_for_nonexistent_task(self):
        """Test that marking a non-existent task as done returns False."""
        manager = TodoManager()
        manager.add_task("Test task")

        # Try to mark a task with an ID that doesn't exist
        result = manager.mark_task_done(999)

        assert result is False

    def test_mark_task_done_works_multiple_times_on_same_task(self):
        """Test that marking an already done task as done works correctly."""
        manager = TodoManager()
        task = manager.add_task("Test task")

        # Mark as done first time
        result1 = manager.mark_task_done(task.id)
        assert result1 is True

        # Mark as done again (should still work)
        result2 = manager.mark_task_done(task.id)
        assert result2 is True

        # Verify the task is still done
        updated_task = manager.get_task_by_id(task.id)
        assert updated_task.status == TaskStatus.DONE

    def test_mark_task_done_only_affects_targeted_task(self):
        """Test that marking one task as done doesn't affect other tasks."""
        manager = TodoManager()
        task1 = manager.add_task("Task 1")
        task2 = manager.add_task("Task 2")
        task3 = manager.add_task("Task 3")

        # Mark only task2 as done
        result = manager.mark_task_done(task2.id)
        assert result is True

        # Verify task statuses
        updated_task1 = manager.get_task_by_id(task1.id)
        updated_task2 = manager.get_task_by_id(task2.id)
        updated_task3 = manager.get_task_by_id(task3.id)

        assert updated_task1.status == TaskStatus.PENDING
        assert updated_task2.status == TaskStatus.DONE
        assert updated_task3.status == TaskStatus.PENDING

    def test_mark_task_done_with_multiple_tasks_of_different_statuses(self):
        """Test marking a task as done when other tasks have different statuses."""
        manager = TodoManager()
        task1 = manager.add_task("Pending task")
        task2 = manager.add_task("Another pending task")
        task3 = manager.add_task("Task to be completed")
        task4 = manager.add_task("Already done task")
        manager.mark_task_done(task4.id)  # Mark this one as done first

        # Mark task3 as done
        result = manager.mark_task_done(task3.id)
        assert result is True

        # Verify all statuses
        t1 = manager.get_task_by_id(task1.id)
        t2 = manager.get_task_by_id(task2.id)
        t3 = manager.get_task_by_id(task3.id)
        t4 = manager.get_task_by_id(task4.id)

        assert t1.status == TaskStatus.PENDING
        assert t2.status == TaskStatus.PENDING
        assert t3.status == TaskStatus.DONE
        assert t4.status == TaskStatus.DONE

    def test_mark_task_done_persists_through_get_all_tasks(self):
        """Test that completed tasks remain marked as done when retrieved via get_all_tasks."""
        manager = TodoManager()
        task = manager.add_task("Task to complete")

        # Mark as done
        manager.mark_task_done(task.id)

        # Get all tasks and verify status
        all_tasks = manager.get_all_tasks()
        completed_task = next((t for t in all_tasks if t.id == task.id), None)

        assert completed_task is not None
        assert completed_task.status == TaskStatus.DONE

    def test_get_tasks_by_status_after_marking_done(self):
        """Test that get_tasks_by_status correctly categorizes completed tasks."""
        manager = TodoManager()
        pending_task = manager.add_task("Pending task")
        task_to_complete = manager.add_task("Task to complete")

        # Mark one task as done
        manager.mark_task_done(task_to_complete.id)

        # Get tasks by status
        pending_tasks = manager.get_tasks_by_status(TaskStatus.PENDING)
        done_tasks = manager.get_tasks_by_status(TaskStatus.DONE)

        # Verify categorization
        assert len(pending_tasks) == 1
        assert pending_tasks[0].id == pending_task.id

        assert len(done_tasks) == 1
        assert done_tasks[0].id == task_to_complete.id

    def test_task_model_mark_done_method_directly(self):
        """Test the mark_done method directly on the Task model."""
        task = Task(id=1, title="Test task", status=TaskStatus.PENDING)

        # Mark as done directly
        task.mark_done()

        # Verify status changed
        assert task.status == TaskStatus.DONE

    def test_mark_done_on_already_done_task(self):
        """Test that marking an already done task as done doesn't cause issues."""
        task = Task(id=1, title="Test task", status=TaskStatus.DONE)

        # Mark as done again
        task.mark_done()

        # Verify status is still done
        assert task.status == TaskStatus.DONE
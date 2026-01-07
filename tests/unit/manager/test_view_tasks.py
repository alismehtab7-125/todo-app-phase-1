"""
Unit tests for the view tasks functionality in the Todo In-Memory Python Console App.
"""
import pytest
from src.manager.todo_manager import TodoManager
from src.models.todo_model import Task, TaskStatus


class TestViewTasks:
    """Test cases for viewing tasks functionality."""

    def test_get_all_tasks_returns_empty_list_when_no_tasks(self):
        """Test that get_all_tasks returns an empty list when there are no tasks."""
        manager = TodoManager()

        tasks = manager.get_all_tasks()

        assert len(tasks) == 0

    def test_get_all_tasks_returns_all_added_tasks(self):
        """Test that get_all_tasks returns all tasks that have been added."""
        manager = TodoManager()

        # Add some tasks
        task1 = manager.add_task("First task")
        task2 = manager.add_task("Second task")
        task3 = manager.add_task("Third task")

        # Get all tasks
        tasks = manager.get_all_tasks()

        # Verify all tasks are returned
        assert len(tasks) == 3
        task_ids = [task.id for task in tasks]
        assert task1.id in task_ids
        assert task2.id in task_ids
        assert task3.id in task_ids

    def test_get_all_tasks_returns_tasks_with_correct_attributes(self):
        """Test that get_all_tasks returns tasks with correct attributes."""
        manager = TodoManager()

        # Add tasks with different statuses
        task1 = manager.add_task("Pending task")
        task2 = manager.add_task("Another pending task")
        task3 = manager.add_task("Done task")
        manager.mark_task_done(task3.id)

        # Get all tasks
        tasks = manager.get_all_tasks()

        # Find the specific tasks and verify their attributes
        retrieved_task1 = next((t for t in tasks if t.id == task1.id), None)
        retrieved_task2 = next((t for t in tasks if t.id == task2.id), None)
        retrieved_task3 = next((t for t in tasks if t.id == task3.id), None)

        assert retrieved_task1 is not None
        assert retrieved_task1.title == "Pending task"
        assert retrieved_task1.status == TaskStatus.PENDING

        assert retrieved_task2 is not None
        assert retrieved_task2.title == "Another pending task"
        assert retrieved_task2.status == TaskStatus.PENDING

        assert retrieved_task3 is not None
        assert retrieved_task3.title == "Done task"
        assert retrieved_task3.status == TaskStatus.DONE

    def test_get_all_tasks_returns_copy_not_reference(self):
        """Test that get_all_tasks returns a copy of the internal list, not a reference."""
        manager = TodoManager()

        # Add a task
        original_task = manager.add_task("Original task")

        # Get all tasks
        tasks = manager.get_all_tasks()

        # Modify the returned list
        tasks.clear()

        # Verify the internal list is unchanged
        internal_tasks = manager.get_all_tasks()
        assert len(internal_tasks) == 1
        assert internal_tasks[0].id == original_task.id

    def test_get_all_tasks_after_modifications(self):
        """Test that get_all_tasks reflects all modifications made to tasks."""
        manager = TodoManager()

        # Add tasks
        task1 = manager.add_task("Original task 1")
        task2 = manager.add_task("Original task 2")

        # Update a task
        manager.update_task_title(task1.id, "Updated task 1")

        # Mark a task as done
        manager.mark_task_done(task2.id)

        # Get all tasks
        tasks = manager.get_all_tasks()

        # Verify modifications are reflected
        updated_task1 = next((t for t in tasks if t.id == task1.id), None)
        updated_task2 = next((t for t in tasks if t.id == task2.id), None)

        assert updated_task1 is not None
        assert updated_task1.title == "Updated task 1"
        assert updated_task1.status == TaskStatus.PENDING

        assert updated_task2 is not None
        assert updated_task2.title == "Original task 2"
        assert updated_task2.status == TaskStatus.DONE

    def test_get_all_tasks_after_deletions(self):
        """Test that get_all_tasks reflects deletions."""
        manager = TodoManager()

        # Add tasks
        task1 = manager.add_task("Task 1")
        task2 = manager.add_task("Task 2")
        task3 = manager.add_task("Task 3")

        # Delete one task
        manager.delete_task(task2.id)

        # Get all tasks
        tasks = manager.get_all_tasks()

        # Verify only non-deleted tasks are returned
        assert len(tasks) == 2
        task_ids = [task.id for task in tasks]
        assert task1.id in task_ids
        assert task2.id not in task_ids  # This task was deleted
        assert task3.id in task_ids

    def test_get_tasks_by_status_returns_correct_tasks(self):
        """Test that get_tasks_by_status returns tasks with the specified status."""
        manager = TodoManager()

        # Add tasks with different statuses
        pending_task1 = manager.add_task("Pending task 1")
        pending_task2 = manager.add_task("Pending task 2")
        done_task = manager.add_task("Done task")
        manager.mark_task_done(done_task.id)

        # Get pending tasks
        pending_tasks = manager.get_tasks_by_status(TaskStatus.PENDING)
        done_tasks = manager.get_tasks_by_status(TaskStatus.DONE)

        # Verify correct tasks are returned
        assert len(pending_tasks) == 2
        assert len(done_tasks) == 1

        pending_ids = [task.id for task in pending_tasks]
        assert pending_task1.id in pending_ids
        assert pending_task2.id in pending_ids

        done_ids = [task.id for task in done_tasks]
        assert done_task.id in done_ids

    def test_get_tasks_by_status_returns_empty_list_when_no_matches(self):
        """Test that get_tasks_by_status returns an empty list when no tasks match the status."""
        manager = TodoManager()

        # Add only pending tasks
        manager.add_task("Pending task 1")
        manager.add_task("Pending task 2")

        # Get done tasks (should be empty)
        done_tasks = manager.get_tasks_by_status(TaskStatus.DONE)

        assert len(done_tasks) == 0
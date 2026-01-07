"""
Integration tests for the list tasks functionality in the Todo In-Memory Python Console App.
"""
from src.manager.todo_manager import TodoManager
from src.models.todo_model import TaskStatus


class TestListTasksIntegration:
    """Integration tests for the list tasks functionality."""

    def test_list_all_tasks_after_adding_multiple(self):
        """Test listing all tasks after adding multiple tasks."""
        manager = TodoManager()

        # Add multiple tasks
        task1 = manager.add_task("First task")
        task2 = manager.add_task("Second task")
        task3 = manager.add_task("Third task")

        # Get all tasks
        all_tasks = manager.get_all_tasks()

        # Verify all tasks are returned
        assert len(all_tasks) == 3
        task_ids = [task.id for task in all_tasks]
        assert task1.id in task_ids
        assert task2.id in task_ids
        assert task3.id in task_ids

    def test_list_all_tasks_with_different_statuses(self):
        """Test listing all tasks with different statuses."""
        manager = TodoManager()

        # Add tasks with different statuses
        pending_task1 = manager.add_task("Pending task 1")
        pending_task2 = manager.add_task("Pending task 2")
        done_task = manager.add_task("Done task")
        manager.mark_task_done(done_task.id)

        # Get all tasks
        all_tasks = manager.get_all_tasks()

        # Verify all tasks are returned with correct statuses
        assert len(all_tasks) == 3

        pending_tasks = [t for t in all_tasks if t.status == TaskStatus.PENDING]
        done_tasks = [t for t in all_tasks if t.status == TaskStatus.DONE]

        assert len(pending_tasks) == 2
        assert len(done_tasks) == 1

        pending_ids = [t.id for t in pending_tasks]
        assert pending_task1.id in pending_ids
        assert pending_task2.id in pending_ids

        done_ids = [t.id for t in done_tasks]
        assert done_task.id in done_ids

    def test_list_all_tasks_after_modifications(self):
        """Test listing all tasks after various modifications."""
        manager = TodoManager()

        # Add tasks
        task1 = manager.add_task("Original task 1")
        task2 = manager.add_task("Original task 2")

        # Modify tasks
        manager.update_task_title(task1.id, "Updated task 1")
        manager.mark_task_done(task2.id)

        # Get all tasks
        all_tasks = manager.get_all_tasks()

        # Verify modifications are reflected in the list
        updated_task1 = next((t for t in all_tasks if t.id == task1.id), None)
        updated_task2 = next((t for t in all_tasks if t.id == task2.id), None)

        assert updated_task1 is not None
        assert updated_task1.title == "Updated task 1"
        assert updated_task1.status == TaskStatus.PENDING

        assert updated_task2 is not None
        assert updated_task2.title == "Original task 2"
        assert updated_task2.status == TaskStatus.DONE

    def test_list_all_tasks_after_deletions(self):
        """Test listing all tasks after some have been deleted."""
        manager = TodoManager()

        # Add tasks
        task1 = manager.add_task("Task 1")
        task2 = manager.add_task("Task 2")
        task3 = manager.add_task("Task 3")

        # Delete one task
        manager.delete_task(task2.id)

        # Get all tasks
        all_tasks = manager.get_all_tasks()

        # Verify only non-deleted tasks are in the list
        assert len(all_tasks) == 2

        task_ids = [task.id for task in all_tasks]
        assert task1.id in task_ids
        assert task2.id not in task_ids  # This task was deleted
        assert task3.id in task_ids

    def test_list_empty_tasks_when_no_tasks_exist(self):
        """Test that listing returns empty list when no tasks exist."""
        manager = TodoManager()

        # Get all tasks (should be empty)
        all_tasks = manager.get_all_tasks()

        assert len(all_tasks) == 0

    def test_list_tasks_filter_by_status_integration(self):
        """Test filtering tasks by status as part of the listing functionality."""
        manager = TodoManager()

        # Add tasks with different statuses
        pending_task1 = manager.add_task("Pending task 1")
        pending_task2 = manager.add_task("Pending task 2")
        done_task1 = manager.add_task("Done task 1")
        done_task2 = manager.add_task("Done task 2")
        manager.mark_task_done(done_task1.id)
        manager.mark_task_done(done_task2.id)

        # Get all tasks
        all_tasks = manager.get_all_tasks()
        pending_tasks = manager.get_tasks_by_status(TaskStatus.PENDING)
        done_tasks = manager.get_tasks_by_status(TaskStatus.DONE)

        # Verify counts
        assert len(all_tasks) == 4
        assert len(pending_tasks) == 2
        assert len(done_tasks) == 2

        # Verify correct tasks in each category
        pending_ids = [t.id for t in pending_tasks]
        done_ids = [t.id for t in done_tasks]

        assert pending_task1.id in pending_ids
        assert pending_task2.id in pending_ids
        assert done_task1.id in done_ids
        assert done_task2.id in done_ids

    def test_complete_workflow_list_after_various_operations(self):
        """Test listing tasks after a complete workflow of operations."""
        manager = TodoManager()

        # Start with empty list
        initial_tasks = manager.get_all_tasks()
        assert len(initial_tasks) == 0

        # Add tasks
        task1 = manager.add_task("Task to update")
        task2 = manager.add_task("Task to complete")
        task3 = manager.add_task("Task to delete")

        # Verify tasks are listed
        tasks_after_add = manager.get_all_tasks()
        assert len(tasks_after_add) == 3

        # Update a task
        manager.update_task_title(task1.id, "Updated task")
        tasks_after_update = manager.get_all_tasks()
        updated_task = next((t for t in tasks_after_update if t.id == task1.id), None)
        assert updated_task.title == "Updated task"

        # Mark a task as done
        manager.mark_task_done(task2.id)
        tasks_after_completion = manager.get_all_tasks()
        completed_task = next((t for t in tasks_after_completion if t.id == task2.id), None)
        assert completed_task.status == TaskStatus.DONE

        # Delete a task
        manager.delete_task(task3.id)
        final_tasks = manager.get_all_tasks()
        assert len(final_tasks) == 2  # Only 2 tasks should remain

        # Verify the correct tasks remain
        final_ids = [t.id for t in final_tasks]
        assert task1.id in final_ids  # Updated task
        assert task2.id in final_ids  # Completed task
        assert task3.id not in final_ids  # Deleted task
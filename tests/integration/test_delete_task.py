"""
Integration tests for the delete task functionality in the Todo In-Memory Python Console App.
"""
from src.manager.todo_manager import TodoManager
from src.models.todo_model import TaskStatus


class TestDeleteTaskIntegration:
    """Integration tests for the delete task functionality."""

    def test_delete_task_integration_flow(self):
        """Test the complete workflow for deleting a task."""
        manager = TodoManager()

        # Add a task
        task = manager.add_task("Task to delete")

        # Verify it exists
        assert manager.get_task_by_id(task.id) is not None
        assert len(manager.get_all_tasks()) == 1

        # Delete the task
        result = manager.delete_task(task.id)
        assert result is True

        # Verify it's gone
        assert manager.get_task_by_id(task.id) is None
        assert len(manager.get_all_tasks()) == 0

    def test_delete_task_then_list_integration(self):
        """Test deleting a task and then listing all tasks."""
        manager = TodoManager()

        # Add multiple tasks
        task1 = manager.add_task("Task 1")
        task2 = manager.add_task("Task 2")
        task3 = manager.add_task("Task 3")

        # Delete task2
        result = manager.delete_task(task2.id)
        assert result is True

        # List all tasks and verify only task1 and task3 remain
        all_tasks = manager.get_all_tasks()
        assert len(all_tasks) == 2

        task_ids = [t.id for t in all_tasks]
        assert task1.id in task_ids
        assert task2.id not in task_ids  # Deleted
        assert task3.id in task_ids

    def test_delete_task_then_update_remaining_integration(self):
        """Test deleting a task and then updating remaining tasks."""
        manager = TodoManager()

        # Add tasks
        task1 = manager.add_task("Task 1")
        task2 = manager.add_task("Task 2")
        task3 = manager.add_task("Task 3")

        # Delete task2
        manager.delete_task(task2.id)

        # Update remaining tasks
        result1 = manager.update_task_title(task1.id, "Updated Task 1")
        result3 = manager.update_task_title(task3.id, "Updated Task 3")

        assert result1 is True
        assert result3 is True

        # Verify final state
        all_tasks = manager.get_all_tasks()
        assert len(all_tasks) == 2

        updated_task1 = next((t for t in all_tasks if t.id == task1.id), None)
        updated_task3 = next((t for t in all_tasks if t.id == task3.id), None)

        assert updated_task1 is not None
        assert updated_task1.title == "Updated Task 1"

        assert updated_task3 is not None
        assert updated_task3.title == "Updated Task 3"

    def test_delete_task_then_complete_remaining_integration(self):
        """Test deleting a task and then completing remaining tasks."""
        manager = TodoManager()

        # Add tasks
        task1 = manager.add_task("Task 1")
        task2 = manager.add_task("Task 2")
        task3 = manager.add_task("Task 3")

        # Delete task2
        manager.delete_task(task2.id)

        # Complete remaining tasks
        result1 = manager.mark_task_done(task1.id)
        result3 = manager.mark_task_done(task3.id)

        assert result1 is True
        assert result3 is True

        # Verify final state
        all_tasks = manager.get_all_tasks()
        assert len(all_tasks) == 2

        for task in all_tasks:
            assert task.status == TaskStatus.DONE

    def test_delete_nonexistent_task_integration(self):
        """Test attempting to delete a non-existent task."""
        manager = TodoManager()

        # Add one task
        existing_task = manager.add_task("Existing task")

        # Try to delete a non-existent task
        result = manager.delete_task(999)
        assert result is False

        # Verify the existing task is unaffected
        all_tasks = manager.get_all_tasks()
        assert len(all_tasks) == 1
        assert all_tasks[0].id == existing_task.id
        assert all_tasks[0].title == "Existing task"

    def test_delete_all_tasks_integration(self):
        """Test deleting all tasks."""
        manager = TodoManager()

        # Add multiple tasks
        task1 = manager.add_task("Task 1")
        task2 = manager.add_task("Task 2")
        task3 = manager.add_task("Task 3")

        # Verify they exist
        assert len(manager.get_all_tasks()) == 3

        # Delete all tasks
        result1 = manager.delete_task(task1.id)
        result2 = manager.delete_task(task2.id)
        result3 = manager.delete_task(task3.id)

        assert result1 is True
        assert result2 is True
        assert result3 is True

        # Verify all are gone
        assert len(manager.get_all_tasks()) == 0
        assert manager.get_task_by_id(task1.id) is None
        assert manager.get_task_by_id(task2.id) is None
        assert manager.get_task_by_id(task3.id) is None

    def test_delete_task_with_complex_workflow_integration(self):
        """Test deleting tasks in a complex workflow with multiple operations."""
        manager = TodoManager()

        # Add tasks
        task1 = manager.add_task("Task 1")
        task2 = manager.add_task("Task 2")
        task3 = manager.add_task("Task 3")
        task4 = manager.add_task("Task 4")

        # Update some tasks
        manager.update_task_title(task1.id, "Updated Task 1")
        manager.update_task_title(task3.id, "Updated Task 3")

        # Complete some tasks
        manager.mark_task_done(task2.id)
        manager.mark_task_done(task4.id)

        # Delete some tasks
        manager.delete_task(task1.id)  # Updated pending task
        manager.delete_task(task2.id)  # Completed task

        # Verify final state
        all_tasks = manager.get_all_tasks()
        assert len(all_tasks) == 2  # task3 and task4 should remain

        # Check remaining tasks
        remaining_task3 = next((t for t in all_tasks if t.id == task3.id), None)
        remaining_task4 = next((t for t in all_tasks if t.id == task4.id), None)

        assert remaining_task3 is not None
        assert remaining_task3.title == "Updated Task 3"  # Updated but still pending
        assert remaining_task3.status == TaskStatus.PENDING

        assert remaining_task4 is not None
        assert remaining_task4.title == "Task 4"  # Not updated
        assert remaining_task4.status == TaskStatus.DONE  # Still completed

    def test_delete_task_then_add_new_integration(self):
        """Test deleting a task and then adding new tasks."""
        manager = TodoManager()

        # Add tasks
        task1 = manager.add_task("Task 1")
        task2 = manager.add_task("Task 2")

        # Delete task1
        manager.delete_task(task1.id)

        # Add new tasks
        new_task = manager.add_task("New task")

        # Verify final state
        all_tasks = manager.get_all_tasks()
        assert len(all_tasks) == 2  # task2 and new_task

        task_ids = [t.id for t in all_tasks]
        assert task1.id not in task_ids  # Deleted
        assert task2.id in task_ids  # Remains
        assert new_task.id in task_ids  # New task

    def test_delete_task_with_filtering_integration(self):
        """Test deleting tasks and then using status filtering."""
        manager = TodoManager()

        # Add tasks with different statuses
        pending_task1 = manager.add_task("Pending task 1")
        pending_task2 = manager.add_task("Pending task 2")
        done_task = manager.add_task("Done task")
        manager.mark_task_done(done_task.id)

        # Delete the done task
        result = manager.delete_task(done_task.id)
        assert result is True

        # Use status filtering
        pending_tasks = manager.get_tasks_by_status(TaskStatus.PENDING)
        done_tasks = manager.get_tasks_by_status(TaskStatus.DONE)

        assert len(pending_tasks) == 2  # Both pending tasks remain
        assert len(done_tasks) == 0  # Done task was deleted

        pending_ids = [t.id for t in pending_tasks]
        assert pending_task1.id in pending_ids
        assert pending_task2.id in pending_ids

    def test_delete_task_preserves_operation_integrity_integration(self):
        """Test that deleting tasks doesn't break other operations."""
        manager = TodoManager()

        # Add tasks
        task1 = manager.add_task("Task 1")
        task2 = manager.add_task("Task 2")
        task3 = manager.add_task("Task 3")

        # Perform various operations
        manager.update_task_title(task1.id, "Updated 1")
        manager.mark_task_done(task2.id)
        manager.update_task_title(task2.id, "Updated 2")
        # task3 remains unchanged

        # Delete task1
        manager.delete_task(task1.id)

        # Perform more operations on remaining tasks
        manager.update_task_title(task3.id, "Updated 3")
        manager.mark_task_done(task3.id)

        # Verify final state
        all_tasks = manager.get_all_tasks()
        assert len(all_tasks) == 2  # task2 and task3 remain

        task2_final = next((t for t in all_tasks if t.id == task2.id), None)
        task3_final = next((t for t in all_tasks if t.id == task3.id), None)

        assert task2_final is not None
        assert task2_final.title == "Updated 2"
        assert task2_final.status == TaskStatus.DONE

        assert task3_final is not None
        assert task3_final.title == "Updated 3"
        assert task3_final.status == TaskStatus.DONE
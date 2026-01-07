"""
Integration tests for the update task functionality in the Todo In-Memory Python Console App.
"""
from src.manager.todo_manager import TodoManager
from src.models.todo_model import TaskStatus


class TestUpdateTaskIntegration:
    """Integration tests for the update task functionality."""

    def test_update_task_integration_flow(self):
        """Test the complete workflow for updating a task's title."""
        manager = TodoManager()

        # Add a task
        task = manager.add_task("Original title")

        # Update the title
        result = manager.update_task_title(task.id, "Updated title")
        assert result is True

        # Verify the update
        updated_task = manager.get_task_by_id(task.id)
        assert updated_task.title == "Updated title"

        # Verify through get_all_tasks
        all_tasks = manager.get_all_tasks()
        retrieved_task = next((t for t in all_tasks if t.id == task.id), None)
        assert retrieved_task.title == "Updated title"

    def test_update_task_then_complete_integration(self):
        """Test updating a task's title and then marking it as done."""
        manager = TodoManager()

        # Add a task
        task = manager.add_task("Original title")

        # Update the title
        manager.update_task_title(task.id, "Updated title")

        # Mark as done
        manager.mark_task_done(task.id)

        # Verify both changes
        final_task = manager.get_task_by_id(task.id)
        assert final_task.title == "Updated title"
        assert final_task.status == TaskStatus.DONE

    def test_update_task_then_list_integration(self):
        """Test updating a task and then listing all tasks."""
        manager = TodoManager()

        # Add multiple tasks
        task1 = manager.add_task("Task 1")
        task2 = manager.add_task("Task 2")
        task3 = manager.add_task("Task 3")

        # Update task2's title
        manager.update_task_title(task2.id, "Updated Task 2")

        # List all tasks and verify the update
        all_tasks = manager.get_all_tasks()
        updated_task = next((t for t in all_tasks if t.id == task2.id), None)

        assert updated_task is not None
        assert updated_task.title == "Updated Task 2"

        # Verify other tasks are unchanged
        task1_in_list = next((t for t in all_tasks if t.id == task1.id), None)
        task3_in_list = next((t for t in all_tasks if t.id == task3.id), None)

        assert task1_in_list.title == "Task 1"
        assert task3_in_list.title == "Task 3"

    def test_update_nonexistent_task_integration(self):
        """Test attempting to update a non-existent task."""
        manager = TodoManager()

        # Add one task
        existing_task = manager.add_task("Existing task")

        # Try to update a non-existent task
        try:
            result = manager.update_task_title(999, "New title")
            assert result is False
        except ValueError:
            # If a ValueError is raised instead of returning False, that's also acceptable
            # depending on implementation
            pass

        # Verify the existing task is unaffected
        all_tasks = manager.get_all_tasks()
        assert len(all_tasks) == 1
        assert all_tasks[0].title == "Existing task"

    def test_update_task_validation_integration(self):
        """Test that validation rules are enforced during update operations."""
        manager = TodoManager()

        # Add a task
        task = manager.add_task("Original title")

        # Try to update with empty title (should fail)
        try:
            manager.update_task_title(task.id, "")
            assert False, "Expected ValueError was not raised"
        except ValueError as e:
            assert "Task title cannot be empty" in str(e)

        # Try to update with long title (should fail)
        try:
            long_title = "x" * 501
            manager.update_task_title(task.id, long_title)
            assert False, "Expected ValueError was not raised"
        except ValueError as e:
            assert "Task title cannot exceed 500 characters" in str(e)

        # Verify original title is preserved
        preserved_task = manager.get_task_by_id(task.id)
        assert preserved_task.title == "Original title"

    def test_update_task_after_other_operations_integration(self):
        """Test updating a task after other operations have been performed."""
        manager = TodoManager()

        # Add tasks
        task1 = manager.add_task("Task 1")
        task2 = manager.add_task("Task 2")

        # Complete task1
        manager.mark_task_done(task1.id)

        # Update task2's title
        result = manager.update_task_title(task2.id, "Updated task 2")
        assert result is True

        # Verify both operations are reflected
        all_tasks = manager.get_all_tasks()
        completed_task = next((t for t in all_tasks if t.id == task1.id), None)
        updated_task = next((t for t in all_tasks if t.id == task2.id), None)

        assert completed_task is not None
        assert completed_task.status == TaskStatus.DONE
        assert completed_task.title == "Task 1"  # Title unchanged

        assert updated_task is not None
        assert updated_task.status == TaskStatus.PENDING  # Status unchanged
        assert updated_task.title == "Updated task 2"  # Title updated

    def test_update_task_then_delete_integration(self):
        """Test updating a task and then deleting it."""
        manager = TodoManager()

        # Add a task
        task = manager.add_task("Original title")

        # Update the title
        result = manager.update_task_title(task.id, "Updated title")
        assert result is True

        # Delete the task
        delete_result = manager.delete_task(task.id)
        assert delete_result is True

        # Verify the task is gone
        all_tasks = manager.get_all_tasks()
        assert len(all_tasks) == 0

        # Verify get_task_by_id returns None
        retrieved_task = manager.get_task_by_id(task.id)
        assert retrieved_task is None

    def test_update_task_with_various_operations_integration(self):
        """Test updating tasks in a complex workflow with multiple operations."""
        manager = TodoManager()

        # Add multiple tasks
        task1 = manager.add_task("Task 1")
        task2 = manager.add_task("Task 2")
        task3 = manager.add_task("Task 3")

        # Update task1's title
        manager.update_task_title(task1.id, "Updated Task 1")

        # Complete task2
        manager.mark_task_done(task2.id)

        # Update task2's title (should still work even though it's done)
        manager.update_task_title(task2.id, "Updated Completed Task 2")

        # Delete task3
        manager.delete_task(task3.id)

        # Verify final state
        all_tasks = manager.get_all_tasks()
        assert len(all_tasks) == 2  # task3 was deleted

        # Find the remaining tasks
        updated_task1 = next((t for t in all_tasks if t.id == task1.id), None)
        updated_completed_task2 = next((t for t in all_tasks if t.id == task2.id), None)

        assert updated_task1 is not None
        assert updated_task1.title == "Updated Task 1"
        assert updated_task1.status == TaskStatus.PENDING

        assert updated_completed_task2 is not None
        assert updated_completed_task2.title == "Updated Completed Task 2"
        assert updated_completed_task2.status == TaskStatus.DONE

    def test_update_task_with_status_preservation_integration(self):
        """Test that updating a task's title preserves its status through various operations."""
        manager = TodoManager()

        # Add tasks with different initial statuses
        pending_task = manager.add_task("Pending task")
        done_task = manager.add_task("Done task")
        manager.mark_task_done(done_task.id)

        # Update both tasks' titles
        result1 = manager.update_task_title(pending_task.id, "Updated pending task")
        result2 = manager.update_task_title(done_task.id, "Updated done task")

        assert result1 is True
        assert result2 is True

        # Verify statuses are preserved
        updated_pending = manager.get_task_by_id(pending_task.id)
        updated_done = manager.get_task_by_id(done_task.id)

        assert updated_pending.status == TaskStatus.PENDING
        assert updated_pending.title == "Updated pending task"

        assert updated_done.status == TaskStatus.DONE
        assert updated_done.title == "Updated done task"
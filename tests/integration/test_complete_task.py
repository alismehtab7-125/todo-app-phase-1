"""
Integration tests for the complete task functionality in the Todo In-Memory Python Console App.
"""
from src.manager.todo_manager import TodoManager
from src.models.todo_model import TaskStatus


class TestCompleteTaskIntegration:
    """Integration tests for the complete task functionality."""

    def test_complete_task_integration_flow(self):
        """Test the complete workflow for marking a task as done."""
        manager = TodoManager()

        # Add a task
        task = manager.add_task("Task to complete")

        # Verify initial state
        initial_task = manager.get_task_by_id(task.id)
        assert initial_task.status == TaskStatus.PENDING

        # Mark as done
        result = manager.mark_task_done(task.id)
        assert result is True

        # Verify the task is now done
        completed_task = manager.get_task_by_id(task.id)
        assert completed_task.status == TaskStatus.DONE

        # Verify through get_all_tasks
        all_tasks = manager.get_all_tasks()
        retrieved_task = next((t for t in all_tasks if t.id == task.id), None)
        assert retrieved_task.status == TaskStatus.DONE

    def test_complete_task_with_multiple_tasks_integration(self):
        """Test completing one task among multiple tasks."""
        manager = TodoManager()

        # Add multiple tasks
        task1 = manager.add_task("Task 1 - keep pending")
        task2 = manager.add_task("Task 2 - to complete")
        task3 = manager.add_task("Task 3 - keep pending")

        # Complete only task2
        result = manager.mark_task_done(task2.id)
        assert result is True

        # Verify statuses
        all_tasks = manager.get_all_tasks()
        for task in all_tasks:
            if task.id == task1.id:
                assert task.status == TaskStatus.PENDING
            elif task.id == task2.id:
                assert task.status == TaskStatus.DONE
            elif task.id == task3.id:
                assert task.status == TaskStatus.PENDING

    def test_complete_task_then_list_integration(self):
        """Test completing a task and then listing all tasks."""
        manager = TodoManager()

        # Add tasks
        pending_task = manager.add_task("Pending task")
        task_to_complete = manager.add_task("Task to complete")

        # Complete one task
        manager.mark_task_done(task_to_complete.id)

        # List all tasks and verify statuses
        all_tasks = manager.get_all_tasks()
        pending_tasks = manager.get_tasks_by_status(TaskStatus.PENDING)
        done_tasks = manager.get_tasks_by_status(TaskStatus.DONE)

        assert len(all_tasks) == 2
        assert len(pending_tasks) == 1
        assert len(done_tasks) == 1

        assert pending_tasks[0].id == pending_task.id
        assert done_tasks[0].id == task_to_complete.id

    def test_complete_nonexistent_task_integration(self):
        """Test attempting to complete a non-existent task."""
        manager = TodoManager()

        # Add one task
        existing_task = manager.add_task("Existing task")

        # Try to complete a non-existent task
        result = manager.mark_task_done(999)
        assert result is False

        # Verify the existing task is unaffected
        all_tasks = manager.get_all_tasks()
        assert len(all_tasks) == 1
        assert all_tasks[0].id == existing_task.id
        assert all_tasks[0].status == TaskStatus.PENDING

    def test_complete_task_after_other_operations_integration(self):
        """Test completing a task after other operations have been performed."""
        manager = TodoManager()

        # Add tasks
        task1 = manager.add_task("Task 1")
        task2 = manager.add_task("Task 2")

        # Update task1's title
        manager.update_task_title(task1.id, "Updated task 1")

        # Mark task2 as done
        result = manager.mark_task_done(task2.id)
        assert result is True

        # Verify both operations are reflected
        all_tasks = manager.get_all_tasks()
        updated_task = next((t for t in all_tasks if t.id == task1.id), None)
        completed_task = next((t for t in all_tasks if t.id == task2.id), None)

        assert updated_task is not None
        assert updated_task.title == "Updated task 1"
        assert updated_task.status == TaskStatus.PENDING

        assert completed_task is not None
        assert completed_task.title == "Task 2"
        assert completed_task.status == TaskStatus.DONE

    def test_complete_task_then_update_title_integration(self):
        """Test that a completed task can still have its title updated."""
        manager = TodoManager()

        # Add and complete a task
        task = manager.add_task("Original title")
        manager.mark_task_done(task.id)

        # Update the title of the completed task
        result = manager.update_task_title(task.id, "Updated completed title")
        assert result is True

        # Verify both status and title are correct
        updated_task = manager.get_task_by_id(task.id)
        assert updated_task.status == TaskStatus.DONE
        assert updated_task.title == "Updated completed title"

    def test_complete_all_tasks_integration(self):
        """Test completing all tasks."""
        manager = TodoManager()

        # Add multiple tasks
        task1 = manager.add_task("Task 1")
        task2 = manager.add_task("Task 2")
        task3 = manager.add_task("Task 3")

        # Complete all tasks
        manager.mark_task_done(task1.id)
        manager.mark_task_done(task2.id)
        manager.mark_task_done(task3.id)

        # Verify all are done
        all_tasks = manager.get_all_tasks()
        for task in all_tasks:
            assert task.status == TaskStatus.DONE

        # Verify through status filtering
        pending_tasks = manager.get_tasks_by_status(TaskStatus.PENDING)
        done_tasks = manager.get_tasks_by_status(TaskStatus.DONE)

        assert len(pending_tasks) == 0
        assert len(done_tasks) == 3

    def test_complete_task_workflow_with_deletion_integration(self):
        """Test completing tasks in a workflow that also includes deletions."""
        manager = TodoManager()

        # Add tasks
        task1 = manager.add_task("Task to complete and keep")
        task2 = manager.add_task("Task to delete")
        task3 = manager.add_task("Another task to complete")

        # Complete task1
        manager.mark_task_done(task1.id)

        # Delete task2
        manager.delete_task(task2.id)

        # Complete task3
        manager.mark_task_done(task3.id)

        # Verify final state
        all_tasks = manager.get_all_tasks()
        assert len(all_tasks) == 2  # task2 was deleted

        # Verify remaining tasks are completed
        for task in all_tasks:
            assert task.status == TaskStatus.DONE

        task_ids = [t.id for t in all_tasks]
        assert task1.id in task_ids
        assert task2.id not in task_ids  # Was deleted
        assert task3.id in task_ids
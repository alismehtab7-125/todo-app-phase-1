"""
TodoManager for the Todo In-Memory Python Console App.

This module manages the collection of tasks in memory with CRUD operations.
"""
from typing import List, Optional
from ..models.todo_model import Task, TaskStatus


class TodoManager:
    """
    Manages the collection of tasks in memory.

    Provides methods for CRUD operations on tasks and maintains the in-memory store.
    """

    def __init__(self):
        """Initialize the TodoManager with an empty task list."""
        self._tasks: List[Task] = []
        self._next_id: int = 1

    def add_task(self, title: str) -> Task:
        """
        Add a new task with the given title.

        Args:
            title (str): The title of the new task

        Returns:
            Task: The newly created task with auto-generated ID and pending status

        Raises:
            ValueError: If the title is invalid
        """
        # Validate the title before creating the task
        if not title or not title.strip():
            raise ValueError("Task title cannot be empty")
        if len(title) > 500:
            raise ValueError("Task title cannot exceed 500 characters")

        # Create the task with auto-generated ID
        task = Task(id=self._next_id, title=title.strip())
        self._tasks.append(task)

        # Increment the next ID for the next task
        self._next_id += 1

        return task

    def get_all_tasks(self) -> List[Task]:
        """
        Get all tasks in the collection.

        Returns:
            List[Task]: A copy of the list of all tasks
        """
        return self._tasks.copy()

    def get_task_by_id(self, task_id: int) -> Optional[Task]:
        """
        Get a task by its ID.

        Args:
            task_id (int): The ID of the task to retrieve

        Returns:
            Optional[Task]: The task if found, None otherwise
        """
        for task in self._tasks:
            if task.id == task_id:
                return task
        return None

    def update_task_title(self, task_id: int, new_title: str) -> bool:
        """
        Update the title of a task by its ID.

        Args:
            task_id (int): The ID of the task to update
            new_title (str): The new title for the task

        Returns:
            bool: True if the task was updated, False if task was not found

        Raises:
            ValueError: If the new title is invalid
        """
        task = self.get_task_by_id(task_id)
        if task is None:
            return False

        # Validate the new title
        if not new_title or not new_title.strip():
            raise ValueError("Task title cannot be empty")
        if len(new_title) > 500:
            raise ValueError("Task title cannot exceed 500 characters")

        task.update_title(new_title)
        return True

    def mark_task_done(self, task_id: int) -> bool:
        """
        Mark a task as done by its ID.

        Args:
            task_id (int): The ID of the task to mark as done

        Returns:
            bool: True if the task was marked as done, False if task was not found
        """
        task = self.get_task_by_id(task_id)
        if task is None:
            return False

        task.mark_done()
        return True

    def delete_task(self, task_id: int) -> bool:
        """
        Delete a task by its ID.

        Args:
            task_id (int): The ID of the task to delete

        Returns:
            bool: True if the task was deleted, False if task was not found
        """
        task = self.get_task_by_id(task_id)
        if task is None:
            return False

        self._tasks.remove(task)
        return True

    def get_tasks_by_status(self, status: TaskStatus) -> List[Task]:
        """
        Get all tasks with a specific status.

        Args:
            status (TaskStatus): The status to filter by

        Returns:
            List[Task]: A list of tasks with the specified status
        """
        return [task for task in self._tasks if task.status == status]

    def get_next_id(self) -> int:
        """
        Get the next available ID for a new task.

        Returns:
            int: The next available ID
        """
        return self._next_id
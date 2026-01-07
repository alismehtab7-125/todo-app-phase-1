"""
Task model for the Todo In-Memory Python Console App.

This module defines the Task dataclass that represents a single todo item
with ID, title, and status.
"""
from dataclasses import dataclass
from enum import Enum
from typing import Optional


class TaskStatus(Enum):
    """Enum representing the possible statuses of a task."""
    PENDING = "pending"
    DONE = "done"


@dataclass
class Task:
    """
    Represents a single todo item with ID, title, and status.

    Attributes:
        id (int): Auto-generated unique identifier for the task
        title (str): The description of the task
        status (TaskStatus): Current status of the task (pending/done)
    """

    id: int
    title: str
    status: TaskStatus = TaskStatus.PENDING

    def __post_init__(self):
        """Validate the task after initialization."""
        if not self.title or not self.title.strip():
            raise ValueError("Task title cannot be empty")
        if len(self.title) > 500:
            raise ValueError("Task title cannot exceed 500 characters")
        if not isinstance(self.status, TaskStatus):
            raise ValueError("Status must be a valid TaskStatus")

    def mark_done(self) -> None:
        """Mark the task as done."""
        self.status = TaskStatus.DONE

    def update_title(self, new_title: str) -> None:
        """Update the task title after validation."""
        if not new_title or not new_title.strip():
            raise ValueError("Task title cannot be empty")
        if len(new_title) > 500:
            raise ValueError("Task title cannot exceed 500 characters")
        self.title = new_title.strip()

    def to_dict(self) -> dict:
        """Convert the task to a dictionary representation."""
        return {
            "id": self.id,
            "title": self.title,
            "status": self.status.value
        }
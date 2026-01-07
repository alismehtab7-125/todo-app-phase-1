"""
CLI interface for the Todo In-Memory Python Console App.

This module provides a command-line interface for interacting with the todo list.
"""
import argparse
import sys
from typing import List
from ..manager.todo_manager import TodoManager
from ..models.todo_model import Task, TaskStatus


def display_tasks(tasks: List[Task]) -> None:
    """
    Display a list of tasks in a formatted table.

    Args:
        tasks (List[Task]): The list of tasks to display
    """
    if not tasks:
        print("No tasks found.")
        return

    print(f"{'ID':<4} {'Title':<30} {'Status':<10}")
    print("-" * 46)
    for task in tasks:
        status = "Done" if task.status == TaskStatus.DONE else "Pending"
        print(f"{task.id:<4} {task.title[:28]:<30} {status:<10}")


def add_task(manager: TodoManager, title: str) -> None:
    """
    Add a new task with the given title.

    Args:
        manager (TodoManager): The TodoManager instance
        title (str): The title of the task to add
    """
    try:
        task = manager.add_task(title)
        print(f"Task added successfully:")
        print(f"ID: {task.id}")
        print(f"Title: {task.title}")
        print(f"Status: {task.status.value}")
    except ValueError as e:
        print(f"Error: {e}", file=sys.stderr)


def list_tasks(manager: TodoManager) -> None:
    """
    List all tasks.

    Args:
        manager (TodoManager): The TodoManager instance
    """
    tasks = manager.get_all_tasks()
    if not tasks:
        print("No tasks found.")
    else:
        print("All Tasks:")
        display_tasks(tasks)


def update_task(manager: TodoManager, task_id: int, new_title: str) -> None:
    """
    Update a task's title.

    Args:
        manager (TodoManager): The TodoManager instance
        task_id (int): The ID of the task to update
        new_title (str): The new title for the task
    """
    try:
        success = manager.update_task_title(task_id, new_title)
        if success:
            task = manager.get_task_by_id(task_id)
            if task:
                print(f"Task updated successfully:")
                print(f"ID: {task.id}")
                print(f"Title: {task.title}")
                print(f"Status: {task.status.value}")
        else:
            print(f"Error: Task with ID {task_id} not found", file=sys.stderr)
    except ValueError as e:
        print(f"Error: {e}", file=sys.stderr)


def complete_task(manager: TodoManager, task_id: int) -> None:
    """
    Mark a task as complete.

    Args:
        manager (TodoManager): The TodoManager instance
        task_id (int): The ID of the task to mark as complete
    """
    success = manager.mark_task_done(task_id)
    if success:
        task = manager.get_task_by_id(task_id)
        if task:
            print(f"Task marked as complete:")
            print(f"ID: {task.id}")
            print(f"Title: {task.title}")
            print(f"Status: {task.status.value}")
    else:
        print(f"Error: Task with ID {task_id} not found", file=sys.stderr)


def delete_task(manager: TodoManager, task_id: int) -> None:
    """
    Delete a task.

    Args:
        manager (TodoManager): The TodoManager instance
        task_id (int): The ID of the task to delete
    """
    success = manager.delete_task(task_id)
    if success:
        task = manager.get_task_by_id(task_id)
        if task:
            print(f"Task deleted successfully:")
            print(f"ID: {task.id}")
            print(f"Title: {task.title}")
            print(f"Status: {task.status.value}")
    else:
        print(f"Error: Task with ID {task_id} not found", file=sys.stderr)


def create_parser() -> argparse.ArgumentParser:
    """
    Create the argument parser for the CLI.

    Returns:
        argparse.ArgumentParser: The configured argument parser
    """
    parser = argparse.ArgumentParser(
        description="Todo In-Memory Python Console App",
        prog="todo"
    )
    subparsers = parser.add_subparsers(dest="command", help="Available commands")

    # Add command
    add_parser = subparsers.add_parser("add", help="Add a new task")
    add_parser.add_argument("title", help="The title of the task", nargs="+")

    # List command
    list_parser = subparsers.add_parser("list", help="List all tasks")

    # Update command
    update_parser = subparsers.add_parser("update", help="Update a task title")
    update_parser.add_argument("id", type=int, help="The ID of the task")
    update_parser.add_argument("title", help="The new title of the task", nargs="+")

    # Complete command
    complete_parser = subparsers.add_parser("complete", help="Mark a task as complete")
    complete_parser.add_argument("id", type=int, help="The ID of the task")

    # Delete command
    delete_parser = subparsers.add_parser("delete", help="Delete a task")
    delete_parser.add_argument("id", type=int, help="The ID of the task")

    return parser


def main() -> None:
    """
    Main entry point for the CLI application.
    """
    parser = create_parser()
    args = parser.parse_args()

    # Create the TodoManager instance
    manager = TodoManager()

    # Handle commands
    if args.command == "add":
        title = " ".join(args.title)
        add_task(manager, title)
    elif args.command == "list":
        list_tasks(manager)
    elif args.command == "update":
        title = " ".join(args.title)
        update_task(manager, args.id, title)
    elif args.command == "complete":
        complete_task(manager, args.id)
    elif args.command == "delete":
        delete_task(manager, args.id)
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
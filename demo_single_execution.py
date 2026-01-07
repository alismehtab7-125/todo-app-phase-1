"""
Demo script showing the todo app functionality in a single execution
"""
from src.manager.todo_manager import TodoManager
from src.cli.todo_cli import display_tasks, add_task, list_tasks, update_task, complete_task, delete_task

def demo_single_execution():
    print("=== Todo App Demo in Single Execution ===\n")

    # Create a manager instance
    manager = TodoManager()

    print("1. Adding tasks:")
    add_task(manager, "Buy groceries")
    print()

    add_task(manager, "Walk the dog")
    print()

    add_task(manager, "Finish report")
    print()

    print("2. Listing all tasks:")
    list_tasks(manager)
    print()

    print("3. Updating a task:")
    update_task(manager, 2, "Walk the cat instead")
    print()

    print("4. Marking a task as complete:")
    complete_task(manager, 1)
    print()

    print("5. Final list:")
    list_tasks(manager)
    print()

    print("6. Deleting a task:")
    delete_task(manager, 3)
    print()

    print("7. Final list after deletion:")
    list_tasks(manager)

if __name__ == "__main__":
    demo_single_execution()
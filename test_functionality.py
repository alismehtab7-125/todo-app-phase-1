"""
Test script to verify the todo functionality works correctly
"""
from src.manager.todo_manager import TodoManager

def test_todo_functionality():
    # Create a manager instance
    manager = TodoManager()

    print("Testing add functionality:")
    task1 = manager.add_task("Buy groceries")
    print(f"Added task: ID={task1.id}, Title='{task1.title}', Status={task1.status.value}")

    task2 = manager.add_task("Walk the dog")
    print(f"Added task: ID={task2.id}, Title='{task2.title}', Status={task2.status.value}")

    print("\nTesting list functionality:")
    all_tasks = manager.get_all_tasks()
    for task in all_tasks:
        print(f"Task: ID={task.id}, Title='{task.title}', Status={task.status.value}")

    print("\nTesting update functionality:")
    success = manager.update_task_title(1, "Buy groceries and cook dinner")
    if success:
        updated_task = manager.get_task_by_id(1)
        print(f"Updated task: ID={updated_task.id}, Title='{updated_task.title}', Status={updated_task.status.value}")

    print("\nTesting complete functionality:")
    success = manager.mark_task_done(1)
    if success:
        completed_task = manager.get_task_by_id(1)
        print(f"Completed task: ID={completed_task.id}, Title='{completed_task.title}', Status={completed_task.status.value}")

    print("\nTesting delete functionality:")
    success = manager.delete_task(2)
    if success:
        print("Successfully deleted task with ID=2")

    print("\nFinal list after deletion:")
    all_tasks = manager.get_all_tasks()
    for task in all_tasks:
        print(f"Task: ID={task.id}, Title='{task.title}', Status={task.status.value}")

if __name__ == "__main__":
    test_todo_functionality()
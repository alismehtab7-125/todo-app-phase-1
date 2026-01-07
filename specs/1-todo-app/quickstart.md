# Quickstart Guide: Todo In-Memory Python Console App

**Feature**: 1-todo-app
**Date**: 2026-01-06

## Overview
This guide provides instructions for setting up and using the Todo In-Memory Python Console App. The application allows users to manage tasks through a command-line interface with in-memory storage.

## Prerequisites
- Python 3.13 or higher
- UV package manager (as per constitution)

## Setup
1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd <repository-name>
   ```

2. Install dependencies using UV:
   ```bash
   uv sync
   ```

3. Activate the virtual environment:
   ```bash
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   ```

## Running the Application
```bash
cd src
python -m cli.todo_cli
```

## Available Commands
Once the application is running, you can use the following commands:

### Add a Task
```bash
python -m cli.todo_cli add "Task title here"
```
- Creates a new task with auto-generated ID
- Initial status is "pending"

### View All Tasks
```bash
python -m cli.todo_cli list
```
- Displays all tasks with their ID, title, and status

### Update Task Title
```bash
python -m cli.todo_cli update <task_id> "New title here"
```
- Updates the title of the task with the specified ID

### Complete a Task
```bash
python -m cli.todo_cli complete <task_id>
```
- Marks the task with the specified ID as "done"

### Delete a Task
```bash
python -m cli.todo_cli delete <task_id>
```
- Removes the task with the specified ID from the list

## Example Usage
```bash
# Add tasks
python -m cli.todo_cli add "Buy groceries"
python -m cli.todo_cli add "Walk the dog"

# View all tasks
python -m cli.todo_cli list

# Complete a task (assuming it has ID 1)
python -m cli.todo_cli complete 1

# Update a task (assuming it has ID 2)
python -m cli.todo_cli update 2 "Walk the cat instead"

# Delete a task (assuming it has ID 2)
python -m cli.todo_cli delete 2
```

## Error Handling
- Invalid task IDs will result in appropriate error messages
- Empty task titles are not allowed
- Commands with insufficient arguments will show usage instructions

## Limitations
- Data is stored in-memory only and will be lost when the application exits
- No persistence to disk (as per constitution requirements)
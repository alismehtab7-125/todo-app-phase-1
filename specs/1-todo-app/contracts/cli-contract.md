# CLI Interface Contract: Todo In-Memory Python Console App

**Feature**: 1-todo-app
**Date**: 2026-01-06

## Overview
This document defines the contract for the command-line interface of the Todo application, specifying the available commands, their parameters, and expected behavior.

## Command Definitions

### Add Task Command
**Command**: `add`
**Description**: Creates a new task with the provided title.
**Parameters**:
- `title` (string, required): The title of the task to be added

**Behavior**:
- Creates a new task with auto-generated unique ID
- Sets initial status to "pending"
- Returns the created task details

**Example**:
```bash
python -m cli.todo_cli add "Buy groceries"
```

**Success Response**:
```
Task added successfully:
ID: 1
Title: Buy groceries
Status: pending
```

**Error Responses**:
- If title is empty: "Error: Task title cannot be empty"
- If system error: "Error: Failed to add task"

### List Tasks Command
**Command**: `list`
**Description**: Displays all tasks with their ID, title, and status.
**Parameters**: None

**Behavior**:
- Retrieves all tasks from the in-memory store
- Displays them in a formatted list

**Example**:
```bash
python -m cli.todo_cli list
```

**Success Response**:
```
All Tasks:
ID  Title              Status
1   Buy groceries      pending
2   Walk the dog       pending
3   Call mom           done
```

**Error Responses**:
- If no tasks exist: "No tasks found"

### Update Task Command
**Command**: `update`
**Description**: Updates the title of an existing task.
**Parameters**:
- `task_id` (int, required): The ID of the task to update
- `new_title` (string, required): The new title for the task

**Behavior**:
- Updates the title of the task with the specified ID
- Returns the updated task details

**Example**:
```bash
python -m cli.todo_cli update 1 "Buy groceries and cook dinner"
```

**Success Response**:
```
Task updated successfully:
ID: 1
Title: Buy groceries and cook dinner
Status: pending
```

**Error Responses**:
- If task_id does not exist: "Error: Task with ID X not found"
- If new_title is empty: "Error: Task title cannot be empty"

### Complete Task Command
**Command**: `complete`
**Description**: Marks a task as completed.
**Parameters**:
- `task_id` (int, required): The ID of the task to mark as complete

**Behavior**:
- Changes the status of the specified task to "done"
- Returns the updated task details

**Example**:
```bash
python -m cli.todo_cli complete 1
```

**Success Response**:
```
Task marked as complete:
ID: 1
Title: Buy groceries
Status: done
```

**Error Responses**:
- If task_id does not exist: "Error: Task with ID X not found"

### Delete Task Command
**Command**: `delete`
**Description**: Removes a task from the list.
**Parameters**:
- `task_id` (int, required): The ID of the task to delete

**Behavior**:
- Removes the task with the specified ID from the store
- Returns confirmation of deletion

**Example**:
```bash
python -m cli.todo_cli delete 1
```

**Success Response**:
```
Task deleted successfully:
ID: 1
Title: Buy groceries
Status: pending
```

**Error Responses**:
- If task_id does not exist: "Error: Task with ID X not found"

## Common Error Responses

### Invalid Command
**Trigger**: User enters an unrecognized command
**Response**:
```
Error: Unknown command 'command_name'
Usage: python -m cli.todo_cli [add|list|update|complete|delete] [args...]
```

### Missing Arguments
**Trigger**: User provides insufficient arguments for a command
**Response**:
```
Error: Missing required arguments for 'command_name'
Usage: [specific usage instructions for the command]
```

### Invalid Task ID Format
**Trigger**: User provides a non-integer value for task_id
**Response**:
```
Error: Task ID must be a valid integer
```

## Input Validation

### Task Title Validation
- Must not be empty or None
- Maximum length: 500 characters
- Should not contain only whitespace

### Task ID Validation
- Must be a positive integer
- Must exist in the current task collection
- Must not be zero or negative

## Return Codes
- `0`: Success
- `1`: General error
- `2`: Invalid arguments
- `3`: Resource not found
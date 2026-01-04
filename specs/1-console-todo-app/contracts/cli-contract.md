# CLI Interface Contract: Console Todo Application

**Feature**: 1-console-todo-app
**Date**: 2026-01-03
**Version**: 1.0

## Overview

This document defines the contract for the command-line interface of the todo application, specifying the commands, parameters, and expected behaviors.

## Command Interface

### Add Task Command
- **Command**: `add` or `1`
- **Parameters**: `description` (string, required)
- **Usage**: `add "task description"` or select option 1 from menu
- **Behavior**: Creates a new TodoTask with the provided description and adds it to the TodoList
- **Success Response**: Confirmation message showing the added task
- **Error Cases**:
  - Empty description: Returns error message
  - Invalid format: Returns usage help

### View Tasks Command
- **Command**: `view` or `2`
- **Parameters**: None
- **Usage**: `view` or select option 2 from menu
- **Behavior**: Displays all tasks in the TodoList with their completion status and index numbers
- **Success Response**: Formatted list of all tasks
- **Error Cases**: None (shows empty list if no tasks exist)

### Update Task Command
- **Command**: `update` or `3`
- **Parameters**: `index` (integer, required), `new_description` (string, required)
- **Usage**: `update 1 "new description"` or select option 3 from menu
- **Behavior**: Updates the description of the TodoTask at the specified index
- **Success Response**: Confirmation message showing the updated task
- **Error Cases**:
  - Invalid index: Returns error message
  - Empty new description: Returns error message
  - Index out of range: Returns error message

### Mark Complete Command
- **Command**: `complete` or `4`
- **Parameters**: `index` (integer, required)
- **Usage**: `complete 1` or select option 4 from menu
- **Behavior**: Marks the TodoTask at the specified index as complete
- **Success Response**: Confirmation message showing the completed task
- **Error Cases**:
  - Invalid index: Returns error message
  - Index out of range: Returns error message

### Delete Task Command
- **Command**: `delete` or `5`
- **Parameters**: `index` (integer, required)
- **Usage**: `delete 1` or select option 5 from menu
- **Behavior**: Removes the TodoTask at the specified index from the TodoList
- **Success Response**: Confirmation message showing the deleted task
- **Error Cases**:
  - Invalid index: Returns error message
  - Index out of range: Returns error message

### Help Command
- **Command**: `help` or `6`
- **Parameters**: None
- **Usage**: `help` or select option 6 from menu
- **Behavior**: Displays help information with available commands
- **Success Response**: List of available commands with usage examples
- **Error Cases**: None

### Exit Command
- **Command**: `exit` or `7` or `quit`
- **Parameters**: None
- **Usage**: `exit` or select option 7 from menu
- **Behavior**: Terminates the application gracefully
- **Success Response**: None (application exits)
- **Error Cases**: None

## Data Format Contract

### TodoTask Representation
```
{
  "id": integer,
  "description": string,
  "completed": boolean
}
```

### Display Format
Tasks will be displayed in the format:
```
[INDEX]. [STATUS] [DESCRIPTION]
```
Where:
- INDEX is a 1-based number
- STATUS is "[x]" for completed tasks, "[ ]" for incomplete tasks
- DESCRIPTION is the task description text

## Error Handling Contract

All error conditions will result in user-friendly error messages that:
1. Clearly explain what went wrong
2. Suggest how to correct the issue
3. Allow the application to continue running

## Performance Contract

- All operations should complete within 200ms
- Application should respond to commands immediately
- Display operations should handle up to 1000 tasks efficiently
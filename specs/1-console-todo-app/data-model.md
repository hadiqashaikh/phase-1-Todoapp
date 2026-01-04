# Data Model: Console Todo Application

**Feature**: 1-console-todo-app
**Date**: 2026-01-03
**Status**: Complete

## Overview

This document defines the data structures for the in-memory Python console todo application based on the feature specification requirements.

## Entity: TodoTask

**Description**: Represents a single todo task with an ID, description, and completion status.

**Fields**:
- `id`: Integer (auto-incremented unique identifier)
- `description`: String (the task description text)
- `completed`: Boolean (whether the task is marked as complete)

**Validation Rules**:
- `id` must be a positive integer
- `description` must not be empty or None
- `completed` must be a boolean value (True/False)

**State Transitions**:
- `incomplete` → `completed`: When user marks task as complete
- `completed` → `incomplete`: When user unmarks task as complete (optional)

## Entity: TodoList

**Description**: Collection of TodoTask objects that supports add, view, update, delete, and mark complete operations.

**Fields**:
- `tasks`: List of TodoTask objects (the collection of tasks)

**Operations**:
- `add_task(description: str)`: Adds a new TodoTask to the list
- `get_all_tasks()`: Returns all TodoTask objects in the list
- `get_task_by_index(index: int)`: Returns a TodoTask at the specified index
- `update_task_description(index: int, new_description: str)`: Updates description of a TodoTask
- `mark_task_complete(index: int)`: Marks a TodoTask as complete
- `delete_task(index: int)`: Removes a TodoTask from the list
- `get_next_id()`: Returns the next available ID for a new task

**Validation Rules**:
- Index parameters must be within the valid range of the task list
- Description parameters must not be empty
- Operations on non-existent indices should return appropriate error handling

## Relationships

- TodoList "contains" multiple TodoTask objects
- Each TodoTask belongs to one TodoList (the application's single in-memory list)

## Constraints

- All data is stored in-memory only (no persistence)
- Task IDs are auto-incremented starting from 1
- Task indices in user interactions are 1-based (not 0-based) for better user experience
- Maximum recommended number of tasks: 1000 (to maintain performance with in-memory storage)
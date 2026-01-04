# Console Todo Application

A simple, clean CLI Todo application with in-memory storage built in Python.

## Overview

This is a console-based todo application that allows users to manage their tasks through a command-line interface. All data is stored in-memory only and will be lost when the application exits.

## Features

- Add new todo tasks
- View all existing tasks
- Update task descriptions
- Mark tasks as complete
- Delete tasks
- Simple menu-driven interface
- Direct command support

## Prerequisites

- Python 3.13 or higher
- UV package manager (optional, for dependency management)

## Installation

1. Clone the repository
2. Install dependencies (if any):
   ```bash
   uv sync  # or pip install -e .
   ```

## Usage

Run the application:

```bash
python -m src.todo_app
```

Or if installed as a package:
```bash
todo-app
```

## Commands

The application supports both menu selection and direct commands:

- `add "description"` - Add a new task
- `view` - Show all tasks
- `update index "new description"` - Update task description
- `complete index` - Mark task as complete
- `delete index` - Delete a task
- `help` - Show available commands
- `exit` - Exit the application

## Example Workflow

1. Start the application
2. Add a task: `add "Buy groceries"`
3. View tasks: `view`
4. Mark a task complete: `complete 1`
5. Exit: `exit`

## Architecture

The application follows a clean architecture with separation of concerns:

- **Models**: Data structures (TodoTask, TodoList)
- **Services**: Business logic (TodoService)
- **CLI**: User interface and command parsing
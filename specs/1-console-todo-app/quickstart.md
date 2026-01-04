# Quickstart Guide: Console Todo Application

**Feature**: 1-console-todo-app
**Date**: 2026-01-03

## Overview

This guide provides instructions for setting up and running the in-memory Python console todo application.

## Prerequisites

- Python 3.13+ installed on your system
- UV package manager installed (for dependency management)

## Setup

1. **Clone or create the project directory**
   ```bash
   mkdir todo-app
   cd todo-app
   ```

2. **Initialize the project with UV**
   ```bash
   uv init
   ```

3. **Create the directory structure**
   ```bash
   mkdir -p src/todo_app/{models,services,cli}
   ```

## Installation

1. **Install dependencies** (if any are added later):
   ```bash
   uv sync
   ```

2. **Or install in development mode**:
   ```bash
   uv develop
   ```

## Running the Application

### Method 1: Direct Python execution
```bash
python -m src.todo_app.cli.main
```

### Method 2: Using the module entry point
```bash
python -m src.todo_app
```

### Method 3: If a console script is defined in pyproject.toml
```bash
todo-app
```

## Basic Usage

Once the application is running, you will see a menu with options:

```
Todo Application
1. Add Task
2. View Tasks
3. Update Task
4. Mark Complete
5. Delete Task
6. Help
7. Exit

Enter your choice:
```

### Available Commands

- **Add Task**: Enter task description when prompted
- **View Tasks**: Shows all tasks with their completion status
- **Update Task**: Select task by number and enter new description
- **Mark Complete**: Select task by number to mark as complete
- **Delete Task**: Select task by number to remove from list
- **Help**: Shows available commands and usage
- **Exit**: Quits the application

### Direct Command Mode (Alternative Interface)

Instead of menu options, you can also use direct commands:
- `add "Task description"` - Add a new task
- `view` - Show all tasks
- `update 1 "New description"` - Update task #1
- `complete 1` - Mark task #1 as complete
- `delete 1` - Delete task #1
- `help` - Show command help
- `exit` - Exit the application

## Example Workflow

1. Start the application
2. Choose "1. Add Task" and enter "Buy groceries"
3. Choose "1. Add Task" again and enter "Walk the dog"
4. Choose "2. View Tasks" to see both tasks
5. Choose "4. Mark Complete" and select task 2 to mark "Walk the dog" as complete
6. Choose "2. View Tasks" again to see the updated status
7. Choose "7. Exit" to quit

## Troubleshooting

- **Python version**: Ensure you're using Python 3.13 or higher
- **Module not found**: Make sure you're running from the project root directory
- **Command not recognized**: Check that you're using the correct command syntax

## Development

For developers looking to modify the application:

1. The main entry point is in `src/todo_app/cli/main.py`
2. Data models are defined in `src/todo_app/models/`
3. Business logic is in `src/todo_app/services/`
4. CLI interface logic is in `src/todo_app/cli/`

The application follows a clean architecture with separation between models, services, and the CLI interface.
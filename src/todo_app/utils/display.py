"""
Display utilities for the todo application.
This module contains functions for formatting task output per contract.
"""


def format_task_list(tasks):
    """
    Format a list of tasks for display according to the contract specification.

    Args:
        tasks: List of task objects with id, description, and completed attributes

    Returns:
        str: Formatted string representation of the task list
    """
    if not tasks:
        return "No tasks in the list."

    formatted_tasks = []
    for i, task in enumerate(tasks, 1):
        status = "[x]" if getattr(task, 'completed', False) else "[ ]"
        description = getattr(task, 'description', 'No description')
        formatted_task = f"{i}. {status} {description}"
        formatted_tasks.append(formatted_task)

    return "\n".join(formatted_tasks)


def format_single_task(task, index=None):
    """
    Format a single task for display.

    Args:
        task: A task object with id, description, and completed attributes
        index: Optional index to display with the task

    Returns:
        str: Formatted string representation of the task
    """
    status = "[x]" if getattr(task, 'completed', False) else "[ ]"
    description = getattr(task, 'description', 'No description')

    if index is not None:
        return f"{index}. {status} {description}"
    else:
        return f"{status} {description}"


def print_menu():
    """
    Print the main menu options for the todo application.
    """
    print("\nTodo Application")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Update Task")
    print("4. Mark Complete")
    print("5. Delete Task")
    print("6. Help")
    print("7. Exit")
    print()


def print_help():
    """
    Print help information with available commands and usage examples.
    """
    help_text = """
Available Commands:
  add "description"     - Add a new task
  view                - Show all tasks
  update index "desc" - Update task description
  complete index      - Mark task as complete
  delete index        - Delete a task
  help                - Show this help message
  exit                - Exit the application

Menu Options:
  1-7                 - Select by number

Examples:
  add "Buy groceries"
  update 1 "Buy weekly groceries"
  complete 1
  delete 1
  view
"""
    print(help_text)
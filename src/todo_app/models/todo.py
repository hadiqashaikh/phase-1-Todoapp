"""
Todo application data models.
This module defines the core data structures for the todo application.
"""

from typing import List, Optional


class TodoTask:
    """
    Represents a single todo task with an ID, description, and completion status.
    """

    def __init__(self, task_id: int, description: str, completed: bool = False):
        """
        Initialize a TodoTask.

        Args:
            task_id (int): Unique identifier for the task
            description (str): The task description text
            completed (bool): Whether the task is marked as complete (default: False)
        """
        if not isinstance(task_id, int) or task_id <= 0:
            raise ValueError("task_id must be a positive integer")
        if not description or not isinstance(description, str):
            raise ValueError("description must be a non-empty string")
        if not isinstance(completed, bool):
            raise ValueError("completed must be a boolean value")

        self.id = task_id
        self.description = description
        self.completed = completed

    def __str__(self) -> str:
        """String representation of the task."""
        status = "[x]" if self.completed else "[ ]"
        return f"{status} {self.description}"

    def __repr__(self) -> str:
        """Developer representation of the task."""
        return f"TodoTask(id={self.id}, description='{self.description}', completed={self.completed})"


class TodoList:
    """
    Collection of TodoTask objects that supports add, view, update, delete, and mark complete operations.
    """

    def __init__(self):
        """Initialize an empty todo list."""
        self.tasks: List[TodoTask] = []
        self._next_id = 1

    def add_task(self, description: str) -> TodoTask:
        """
        Add a new task to the list.

        Args:
            description (str): The task description

        Returns:
            TodoTask: The newly created task

        Raises:
            ValueError: If description is empty
        """
        if not description or not isinstance(description, str):
            raise ValueError("Task description must be a non-empty string")

        task = TodoTask(self._next_id, description, False)
        self.tasks.append(task)
        self._next_id += 1
        return task

    def get_all_tasks(self) -> List[TodoTask]:
        """
        Get all tasks in the list.

        Returns:
            List[TodoTask]: All tasks in the list
        """
        return self.tasks.copy()

    def get_task_by_index(self, index: int) -> TodoTask:
        """
        Get a task by its 1-based index.

        Args:
            index (int): 1-based index of the task

        Returns:
            TodoTask: The task at the specified index

        Raises:
            IndexError: If index is out of range
        """
        if not isinstance(index, int) or index < 1 or index > len(self.tasks):
            raise IndexError(f"Task index {index} is out of range")

        return self.tasks[index - 1]

    def update_task_description(self, index: int, new_description: str) -> TodoTask:
        """
        Update the description of a task at the specified index.

        Args:
            index (int): 1-based index of the task
            new_description (str): New description for the task

        Returns:
            TodoTask: The updated task

        Raises:
            IndexError: If index is out of range
            ValueError: If new description is empty
        """
        if not isinstance(index, int) or index < 1 or index > len(self.tasks):
            raise IndexError(f"Task index {index} is out of range")
        if not new_description or not isinstance(new_description, str):
            raise ValueError("Task description must be a non-empty string")

        task = self.tasks[index - 1]
        task.description = new_description
        return task

    def mark_task_complete(self, index: int) -> TodoTask:
        """
        Mark a task as complete.

        Args:
            index (int): 1-based index of the task

        Returns:
            TodoTask: The updated task

        Raises:
            IndexError: If index is out of range
        """
        if not isinstance(index, int) or index < 1 or index > len(self.tasks):
            raise IndexError(f"Task index {index} is out of range")

        task = self.tasks[index - 1]
        task.completed = True
        return task

    def delete_task(self, index: int) -> TodoTask:
        """
        Delete a task from the list.

        Args:
            index (int): 1-based index of the task

        Returns:
            TodoTask: The deleted task

        Raises:
            IndexError: If index is out of range
        """
        if not isinstance(index, int) or index < 1 or index > len(self.tasks):
            raise IndexError(f"Task index {index} is out of range")

        return self.tasks.pop(index - 1)

    def get_next_id(self) -> int:
        """
        Get the next available ID for a new task.

        Returns:
            int: The next available ID
        """
        return self._next_id

    def is_empty(self) -> bool:
        """
        Check if the todo list is empty.

        Returns:
            bool: True if the list is empty, False otherwise
        """
        return len(self.tasks) == 0
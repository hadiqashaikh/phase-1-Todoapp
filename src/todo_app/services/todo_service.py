"""
Todo application business logic service.
This module contains the business logic for todo operations.
"""

from typing import List
from ..models.todo import TodoList, TodoTask


class TodoService:
    """
    Service class that handles all business logic for todo operations.
    """

    def __init__(self):
        """Initialize the todo service with an empty todo list."""
        self.todo_list = TodoList()

    def add_task(self, description: str) -> TodoTask:
        """
        Add a new task to the todo list.

        Args:
            description (str): The task description

        Returns:
            TodoTask: The newly created task

        Raises:
            ValueError: If description is empty
        """
        return self.todo_list.add_task(description)

    def get_all_tasks(self) -> List[TodoTask]:
        """
        Get all tasks from the todo list.

        Returns:
            List[TodoTask]: All tasks in the list
        """
        return self.todo_list.get_all_tasks()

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
        return self.todo_list.update_task_description(index, new_description)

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
        return self.todo_list.mark_task_complete(index)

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
        return self.todo_list.delete_task(index)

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
        return self.todo_list.get_task_by_index(index)

    def is_empty(self) -> bool:
        """
        Check if the todo list is empty.

        Returns:
            bool: True if the list is empty, False otherwise
        """
        return self.todo_list.is_empty()
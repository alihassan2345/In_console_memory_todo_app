"""
Task service for the In-Memory Todo Console Application.

This module provides business logic for task operations.
"""
from typing import List, Optional, Dict
from src.models.task import Task


class TaskService:
    """
    Service class that handles all task-related operations.

    This class manages in-memory storage and provides methods for
    adding, updating, deleting, and retrieving tasks.
    """

    def __init__(self):
        """
        Initialize the TaskService with an empty task list and ID counter.
        """
        self.tasks: List[Task] = []
        self.next_id: int = 1

    def get_next_id(self) -> int:
        """
        Generate and return the next unique task ID.

        Returns:
            int: The next unique task ID
        """
        current_id = self.next_id
        self.next_id += 1
        return current_id

    def add_task(self, title: str, description: str = "") -> Task:
        """
        Add a new task with the given title and description.

        Args:
            title (str): Title of the task
            description (str): Optional description of the task

        Returns:
            Task: The newly created task

        Raises:
            ValueError: If title is empty
        """
        if not title.strip():
            raise ValueError("Task title cannot be empty")

        task_id = self.get_next_id()
        task = Task(task_id, title.strip(), description.strip())
        self.tasks.append(task)
        return task

    def find_task_by_id(self, task_id: int) -> Optional[Task]:
        """
        Find a task by its ID.

        Args:
            task_id (int): The ID of the task to find

        Returns:
            Task or None: The task if found, None otherwise
        """
        for task in self.tasks:
            if task.id == task_id:
                return task
        return None

    def get_all_tasks(self) -> List[Task]:
        """
        Get all tasks.

        Returns:
            List[Task]: List of all tasks
        """
        return self.tasks.copy()

    def list_tasks(self) -> List[Task]:
        """
        Get all tasks in a format suitable for display.

        Returns:
            List[Task]: List of all tasks
        """
        return self.get_all_tasks()

    def has_tasks(self) -> bool:
        """
        Check if there are any tasks.

        Returns:
            bool: True if there are tasks, False otherwise
        """
        return len(self.tasks) > 0

    def update_task(self, task_id: int, title: Optional[str] = None, description: Optional[str] = None) -> bool:
        """
        Update an existing task's title or description by ID.

        Args:
            task_id (int): The ID of the task to update
            title (str, optional): New title for the task
            description (str, optional): New description for the task

        Returns:
            bool: True if the task was updated, False if the task was not found

        Raises:
            ValueError: If title is provided but is empty
        """
        task = self.find_task_by_id(task_id)
        if task is None:
            return False

        if title is not None:
            if not title.strip():
                raise ValueError("Task title cannot be empty")
            task.title = title.strip()

        if description is not None:
            task.description = description.strip()

        return True

    def delete_task(self, task_id: int) -> bool:
        """
        Delete a task by its ID.

        Args:
            task_id (int): The ID of the task to delete

        Returns:
            bool: True if the task was deleted, False if the task was not found
        """
        task = self.find_task_by_id(task_id)
        if task is None:
            return False

        self.tasks.remove(task)
        return True

    def toggle_task_status(self, task_id: int) -> bool:
        """
        Toggle the completion status of a task by its ID.

        Args:
            task_id (int): The ID of the task to update

        Returns:
            bool: True if the task status was toggled, False if the task was not found
        """
        task = self.find_task_by_id(task_id)
        if task is None:
            return False

        task.completed = not task.completed
        return True
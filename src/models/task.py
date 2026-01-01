"""
Task data model for the In-Memory Todo Console Application.

This module defines the Task class and in-memory storage for tasks.
"""
from typing import Dict, List, Optional


class Task:
    """
    Represents a single todo task with ID, title, description, and completion status.

    Attributes:
        id (int): Unique identifier for the task
        title (str): Title of the task
        description (str): Optional description of the task
        completed (bool): Status indicating if the task is completed
    """

    def __init__(self, task_id: int, title: str, description: str = "", completed: bool = False):
        """
        Initialize a new Task instance.

        Args:
            task_id (int): Unique identifier for the task
            title (str): Title of the task
            description (str): Optional description of the task (default: "")
            completed (bool): Completion status (default: False)
        """
        self.id = task_id
        self.title = title
        self.description = description
        self.completed = completed

    def __str__(self) -> str:
        """
        Return a string representation of the task.

        Returns:
            str: Formatted string with task details
        """
        status = "Completed" if self.completed else "Pending"
        return f"[{self.id}] {self.title} - {status}\n    Description: {self.description or 'No description'}"

    def to_dict(self) -> Dict:
        """
        Convert the task to a dictionary representation.

        Returns:
            dict: Dictionary containing task attributes
        """
        return {
            "id": self.id,
            "title": self.title,
            "description": self.description,
            "completed": self.completed
        }

    @classmethod
    def from_dict(cls, data: Dict) -> 'Task':
        """
        Create a Task instance from a dictionary.

        Args:
            data (dict): Dictionary containing task attributes

        Returns:
            Task: New Task instance
        """
        return cls(
            task_id=data["id"],
            title=data["title"],
            description=data.get("description", ""),
            completed=data.get("completed", False)
        )
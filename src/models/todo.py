"""
Todo model representing a single task with properties: ID, title, and completion status.
"""
from dataclasses import dataclass


@dataclass
class Todo:
    """
    Represents a single todo item with id, title, and completion status.
    
    Attributes:
        id (int): Unique identifier for the todo item
        title (str): The description/text of the todo item
        completed (bool): Status indicating if the todo is completed
    """
    id: int
    title: str
    completed: bool = False
    
    def __post_init__(self):
        """Validate the Todo object after initialization."""
        if not isinstance(self.id, int) or self.id < 0:
            raise ValueError(f"ID must be a non-negative integer, got {self.id}")
        
        if not isinstance(self.title, str) or not self.title.strip():
            raise ValueError(f"Title must be a non-empty string, got {self.title}")
        
        if not isinstance(self.completed, bool):
            raise ValueError(f"Completed status must be a boolean, got {self.completed}")
    
    def mark_completed(self):
        """Mark the todo item as completed."""
        self.completed = True
        
    def mark_incomplete(self):
        """Mark the todo item as incomplete."""
        self.completed = False
        
    def update_title(self, new_title: str):
        """Update the title of the todo item after validation."""
        if not isinstance(new_title, str) or not new_title.strip():
            raise ValueError(f"Title must be a non-empty string, got {new_title}")
        self.title = new_title.strip()
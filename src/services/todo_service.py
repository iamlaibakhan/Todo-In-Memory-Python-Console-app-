"""
Service layer for business logic related to Todo items.
"""
from typing import List, Optional, Tuple
from src.models.todo import Todo
from src.repositories.todo_repository import TodoRepository
from utils.validators import validate_and_sanitize_title, validate_todo_id, validate_completion_status


class TodoService:
    """
    Service class containing business logic for managing Todo items.
    
    Attributes:
        repository (TodoRepository): The repository for data access
    """
    
    def __init__(self, repository: TodoRepository):
        """
        Initialize the service with a repository.
        
        Args:
            repository (TodoRepository): The repository to use for data access
        """
        self.repository = repository
    
    def add_todo(self, title: str) -> int:
        """
        Adds a new todo item to the in-memory store.
        
        Args:
            title (str): The description of the todo item
            
        Returns:
            int: The ID of the newly created todo
            
        Raises:
            ValueError: If title is empty after trimming
        """
        # Validate and sanitize the title
        sanitized_title = validate_and_sanitize_title(title)
        
        # Create a new Todo object
        new_todo = Todo(id=0, title=sanitized_title, completed=False)  # ID will be set by repository
        
        # Add to repository and return the assigned ID
        return self.repository.add(new_todo)
    
    def get_all_todos(self) -> List[Tuple[int, str, bool]]:
        """
        Retrieves all todo items from the store.
        
        Returns:
            List[Tuple[int, str, bool]]: List of tuples containing (id, title, completed) for each todo
        """
        todos = self.repository.get_all()
        return [(todo.id, todo.title, todo.completed) for todo in todos]
    
    def get_todo_by_id(self, todo_id: int) -> Optional[Tuple[int, str, bool]]:
        """
        Retrieves a specific todo item by its ID.
        
        Args:
            todo_id (int): The ID of the todo to retrieve
            
        Returns:
            Optional[Tuple[int, str, bool]]: Tuple containing (id, title, completed) or None if not found
        """
        if not validate_todo_id(todo_id):
            return None
        
        todo = self.repository.get_by_id(todo_id)
        if todo:
            return (todo.id, todo.title, todo.completed)
        return None
    
    def update_todo(self, todo_id: int, new_title: str = None, completed: bool = None) -> bool:
        """
        Updates an existing todo item.
        
        Args:
            todo_id (int): The ID of the todo to update
            new_title (str, optional): New title for the todo
            completed (bool, optional): New completion status
            
        Returns:
            bool: True if update was successful, False if todo not found
            
        Raises:
            ValueError: If new_title is empty after trimming
        """
        if not validate_todo_id(todo_id):
            return False
        
        # Get the existing todo
        existing_todo = self.repository.get_by_id(todo_id)
        if not existing_todo:
            return False
        
        # Validate and sanitize new title if provided
        if new_title is not None:
            new_title = validate_and_sanitize_title(new_title)
        
        # Validate completion status if provided
        if completed is not None and not validate_completion_status(completed):
            raise ValueError(f"Invalid completion status: {completed}. Must be a boolean value.")
        
        # Create updated todo with new values or keep existing ones
        updated_title = new_title if new_title is not None else existing_todo.title
        updated_completed = completed if completed is not None else existing_todo.completed
        
        # Create new Todo object with updated values
        updated_todo = Todo(id=todo_id, title=updated_title, completed=updated_completed)
        
        # Update in repository
        return self.repository.update(todo_id, updated_todo)
    
    def delete_todo(self, todo_id: int) -> bool:
        """
        Deletes a todo item by its ID.
        
        Args:
            todo_id (int): The ID of the todo to delete
            
        Returns:
            bool: True if deletion was successful, False if todo not found
        """
        if not validate_todo_id(todo_id):
            return False
        
        return self.repository.delete(todo_id)
    
    def mark_complete(self, todo_id: int) -> bool:
        """
        Marks a todo item as complete.
        
        Args:
            todo_id (int): The ID of the todo to mark complete
            
        Returns:
            bool: True if operation was successful, False if todo not found
        """
        if not validate_todo_id(todo_id):
            return False
        
        # Get the existing todo
        existing_todo = self.repository.get_by_id(todo_id)
        if not existing_todo:
            return False
        
        # Update the completion status
        return self.update_todo(todo_id, completed=True)
    
    def mark_incomplete(self, todo_id: int) -> bool:
        """
        Marks a todo item as incomplete.
        
        Args:
            todo_id (int): The ID of the todo to mark incomplete
            
        Returns:
            bool: True if operation was successful, False if todo not found
        """
        if not validate_todo_id(todo_id):
            return False
        
        # Get the existing todo
        existing_todo = self.repository.get_by_id(todo_id)
        if not existing_todo:
            return False
        
        # Update the completion status
        return self.update_todo(todo_id, completed=False)
"""
In-memory repository for storing and managing Todo objects.
"""
from typing import List, Optional
from src.models.todo import Todo


class TodoRepository:
    """
    Repository class for managing Todo objects in memory.
    
    Attributes:
        todos (List[Todo]): A list containing all Todo entities in memory
        next_id (int): Counter for generating unique IDs (starts at 1)
    """
    
    def __init__(self):
        """Initialize the repository with an empty list and ID counter."""
        self.todos: List[Todo] = []
        self.next_id: int = 1
    
    def add(self, todo: Todo) -> int:
        """
        Adds a new todo to the list.
        
        Args:
            todo (Todo): The todo item to add
            
        Returns:
            int: The ID of the newly added todo
        """
        # Set the ID for the new todo
        todo.id = self.next_id
        self.todos.append(todo)
        # Increment the ID counter for the next todo
        self.next_id += 1
        return todo.id
    
    def get_all(self) -> List[Todo]:
        """
        Returns all todos.
        
        Returns:
            List[Todo]: All todo items in the repository
        """
        return self.todos.copy()  # Return a copy to prevent external modification
    
    def get_by_id(self, todo_id: int) -> Optional[Todo]:
        """
        Returns a specific todo by ID.
        
        Args:
            todo_id (int): The ID of the todo to retrieve
            
        Returns:
            Optional[Todo]: The todo item if found, None otherwise
        """
        for todo in self.todos:
            if todo.id == todo_id:
                return todo
        return None
    
    def update(self, todo_id: int, updated_todo: Todo) -> bool:
        """
        Updates an existing todo.
        
        Args:
            todo_id (int): The ID of the todo to update
            updated_todo (Todo): The updated todo object
            
        Returns:
            bool: True if update was successful, False if todo not found
        """
        for i, todo in enumerate(self.todos):
            if todo.id == todo_id:
                # Preserve the ID from the original todo
                updated_todo.id = todo_id
                self.todos[i] = updated_todo
                return True
        return False
    
    def delete(self, todo_id: int) -> bool:
        """
        Removes a todo by ID.
        
        Args:
            todo_id (int): The ID of the todo to delete
            
        Returns:
            bool: True if deletion was successful, False if todo not found
        """
        for i, todo in enumerate(self.todos):
            if todo.id == todo_id:
                del self.todos[i]
                return True
        return False
    
    def clear(self):
        """
        Clears all todos (resets store).
        """
        self.todos.clear()
        self.next_id = 1
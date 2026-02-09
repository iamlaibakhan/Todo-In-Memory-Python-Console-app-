"""
Unit tests for TodoRepository.
"""
import pytest
from src.models.todo import Todo
from src.repositories.todo_repository import TodoRepository


class TestTodoRepository:
    """Test cases for TodoRepository methods."""
    
    def setup_method(self):
        """Set up a fresh repository for each test."""
        self.repo = TodoRepository()
    
    def test_initial_state(self):
        """Test the initial state of the repository."""
        assert len(self.repo.todos) == 0
        assert self.repo.next_id == 1
    
    def test_add_todo(self):
        """Test adding a todo to the repository."""
        todo = Todo(id=0, title="Test task", completed=False)
        returned_id = self.repo.add(todo)
        
        # Check that the returned ID matches the assigned ID
        assert returned_id == 1
        assert todo.id == 1  # The ID should be set by the repository
        
        # Check that the todo is in the repository
        assert len(self.repo.todos) == 1
        assert self.repo.todos[0] == todo
    
    def test_add_multiple_todos_assigns_sequential_ids(self):
        """Test that multiple todos get sequential IDs."""
        todo1 = Todo(id=0, title="First task", completed=False)
        todo2 = Todo(id=0, title="Second task", completed=True)
        
        id1 = self.repo.add(todo1)
        id2 = self.repo.add(todo2)
        
        assert id1 == 1
        assert id2 == 2
        assert todo1.id == 1
        assert todo2.id == 2
        assert len(self.repo.todos) == 2
    
    def test_get_all_empty(self):
        """Test getting all todos when the repository is empty."""
        todos = self.repo.get_all()
        
        assert todos == []
    
    def test_get_all_with_items(self):
        """Test getting all todos when there are items in the repository."""
        # Add some todos
        todo1 = Todo(id=0, title="First task", completed=False)
        todo2 = Todo(id=0, title="Second task", completed=True)
        
        self.repo.add(todo1)
        self.repo.add(todo2)
        
        todos = self.repo.get_all()
        
        assert len(todos) == 2
        assert todo1 in todos
        assert todo2 in todos
    
    def test_get_by_id_exists(self):
        """Test getting a todo by ID when it exists."""
        # Add a todo
        todo = Todo(id=0, title="Test task", completed=False)
        expected_id = self.repo.add(todo)
        
        # Retrieve by ID
        retrieved = self.repo.get_by_id(expected_id)
        
        assert retrieved is not None
        assert retrieved == todo
        assert retrieved.id == expected_id
    
    def test_get_by_id_not_exists(self):
        """Test getting a todo by ID when it doesn't exist."""
        result = self.repo.get_by_id(999)  # Non-existent ID
        
        assert result is None
    
    def test_update_success(self):
        """Test updating an existing todo successfully."""
        # Add a todo
        original_todo = Todo(id=0, title="Original task", completed=False)
        todo_id = self.repo.add(original_todo)
        
        # Create updated todo
        updated_todo = Todo(id=todo_id, title="Updated task", completed=True)
        
        # Perform update
        success = self.repo.update(todo_id, updated_todo)
        
        assert success is True
        
        # Verify the update
        retrieved = self.repo.get_by_id(todo_id)
        assert retrieved is not None
        assert retrieved.title == "Updated task"
        assert retrieved.completed is True
        # The ID should remain the same
        assert retrieved.id == todo_id
    
    def test_update_id_preserved(self):
        """Test that the ID is preserved during update even if different in the update object."""
        # Add a todo
        original_todo = Todo(id=0, title="Original task", completed=False)
        original_id = self.repo.add(original_todo)
        
        # Create updated todo with a different ID (this should be overridden)
        updated_todo = Todo(id=999, title="Updated task", completed=True)
        
        # Perform update
        success = self.repo.update(original_id, updated_todo)
        
        assert success is True
        
        # Verify the update and that the original ID is preserved
        retrieved = self.repo.get_by_id(original_id)
        assert retrieved is not None
        assert retrieved.title == "Updated task"
        assert retrieved.completed is True
        assert retrieved.id == original_id  # Original ID should be preserved
    
    def test_update_not_exists(self):
        """Test updating a todo that doesn't exist."""
        todo = Todo(id=0, title="Test task", completed=False)
        success = self.repo.update(999, todo)  # Non-existent ID
        
        assert success is False
    
    def test_delete_success(self):
        """Test deleting a todo successfully."""
        # Add a todo
        todo = Todo(id=0, title="Test task", completed=False)
        todo_id = self.repo.add(todo)
        
        # Verify it exists
        assert self.repo.get_by_id(todo_id) is not None
        
        # Delete it
        success = self.repo.delete(todo_id)
        
        assert success is True
        
        # Verify it's gone
        assert self.repo.get_by_id(todo_id) is None
        assert len(self.repo.todos) == 0
    
    def test_delete_not_exists(self):
        """Test deleting a todo that doesn't exist."""
        success = self.repo.delete(999)  # Non-existent ID
        
        assert success is False
    
    def test_clear(self):
        """Test clearing all todos from the repository."""
        # Add some todos
        todo1 = Todo(id=0, title="First task", completed=False)
        todo2 = Todo(id=0, title="Second task", completed=True)
        
        self.repo.add(todo1)
        self.repo.add(todo2)
        
        # Verify they're there
        assert len(self.repo.todos) == 2
        
        # Clear the repository
        self.repo.clear()
        
        # Verify it's empty
        assert len(self.repo.todos) == 0
        assert self.repo.next_id == 1  # Should reset to 1
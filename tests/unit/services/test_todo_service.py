"""
Unit tests for TodoService.
"""
import pytest
from src.models.todo import Todo
from src.services.todo_service import TodoService
from src.repositories.todo_repository import TodoRepository


class TestTodoService:
    """Test cases for TodoService methods."""
    
    def setup_method(self):
        """Set up a fresh repository and service for each test."""
        self.repo = TodoRepository()
        self.service = TodoService(self.repo)
    
    def test_add_todo_success(self):
        """Test adding a new todo successfully."""
        title = "Buy groceries"
        todo_id = self.service.add_todo(title)
        
        assert todo_id == 1  # First todo should get ID 1
        
        # Verify the todo was added to the repository
        todos = self.repo.get_all()
        assert len(todos) == 1
        assert todos[0].id == 1
        assert todos[0].title == title
        assert todos[0].completed is False
    
    def test_add_todo_empty_title_error(self):
        """Test that adding a todo with empty title raises ValueError."""
        with pytest.raises(ValueError):
            self.service.add_todo("")
        
        with pytest.raises(ValueError):
            self.service.add_todo("   ")  # Only whitespace
    
    def test_get_all_todos_empty(self):
        """Test getting all todos when the list is empty."""
        todos = self.service.get_all_todos()
        
        assert todos == []
    
    def test_get_all_todos_with_items(self):
        """Test getting all todos when there are items in the list."""
        # Add some todos
        id1 = self.service.add_todo("First task")
        id2 = self.service.add_todo("Second task")
        
        todos = self.service.get_all_todos()
        
        assert len(todos) == 2
        assert (id1, "First task", False) in todos
        assert (id2, "Second task", False) in todos
    
    def test_get_todo_by_id_exists(self):
        """Test getting a todo by ID when it exists."""
        # Add a todo
        expected_id = self.service.add_todo("Test task")
        
        result = self.service.get_todo_by_id(expected_id)
        
        assert result is not None
        assert result[0] == expected_id
        assert result[1] == "Test task"
        assert result[2] is False  # Should be incomplete by default
    
    def test_get_todo_by_id_not_exists(self):
        """Test getting a todo by ID when it doesn't exist."""
        result = self.service.get_todo_by_id(999)  # Non-existent ID
        
        assert result is None
    
    def test_get_todo_by_id_invalid(self):
        """Test getting a todo by invalid ID."""
        result = self.service.get_todo_by_id(-1)  # Invalid ID
        
        assert result is None
        
        result = self.service.get_todo_by_id(0)  # Invalid ID
        
        assert result is None
    
    def test_update_todo_title_success(self):
        """Test updating a todo's title successfully."""
        # Add a todo
        todo_id = self.service.add_todo("Original task")
        
        # Update the title
        success = self.service.update_todo(todo_id, new_title="Updated task")
        
        assert success is True
        
        # Verify the update
        updated_todo = self.service.get_todo_by_id(todo_id)
        assert updated_todo is not None
        assert updated_todo[1] == "Updated task"
    
    def test_update_todo_completion_success(self):
        """Test updating a todo's completion status successfully."""
        # Add a todo
        todo_id = self.service.add_todo("Test task")
        
        # Update the completion status
        success = self.service.update_todo(todo_id, completed=True)
        
        assert success is True
        
        # Verify the update
        updated_todo = self.service.get_todo_by_id(todo_id)
        assert updated_todo is not None
        assert updated_todo[2] is True  # Should be completed
    
    def test_update_todo_both_fields_success(self):
        """Test updating both title and completion status successfully."""
        # Add a todo
        todo_id = self.service.add_todo("Original task")
        
        # Update both fields
        success = self.service.update_todo(todo_id, new_title="Updated task", completed=True)
        
        assert success is True
        
        # Verify the updates
        updated_todo = self.service.get_todo_by_id(todo_id)
        assert updated_todo is not None
        assert updated_todo[1] == "Updated task"
        assert updated_todo[2] is True
    
    def test_update_todo_not_exists(self):
        """Test updating a todo that doesn't exist."""
        success = self.service.update_todo(999, new_title="New title")
        
        assert success is False
    
    def test_update_todo_invalid_id(self):
        """Test updating a todo with invalid ID."""
        success = self.service.update_todo(-1, new_title="New title")
        
        assert success is False
    
    def test_update_todo_empty_title_error(self):
        """Test that updating a todo with empty title raises ValueError."""
        # Add a todo
        todo_id = self.service.add_todo("Original task")
        
        # Attempt to update with empty title
        with pytest.raises(ValueError):
            self.service.update_todo(todo_id, new_title="")
    
    def test_delete_todo_success(self):
        """Test deleting a todo successfully."""
        # Add a todo
        todo_id = self.service.add_todo("Test task")
        
        # Verify it exists
        assert self.service.get_todo_by_id(todo_id) is not None
        
        # Delete it
        success = self.service.delete_todo(todo_id)
        
        assert success is True
        
        # Verify it's gone
        assert self.service.get_todo_by_id(todo_id) is None
    
    def test_delete_todo_not_exists(self):
        """Test deleting a todo that doesn't exist."""
        success = self.service.delete_todo(999)
        
        assert success is False
    
    def test_delete_todo_invalid_id(self):
        """Test deleting a todo with invalid ID."""
        success = self.service.delete_todo(-1)
        
        assert success is False
    
    def test_mark_complete_success(self):
        """Test marking a todo as complete successfully."""
        # Add a todo
        todo_id = self.service.add_todo("Test task")
        
        # Verify it's initially incomplete
        todo = self.service.get_todo_by_id(todo_id)
        assert todo is not None
        assert todo[2] is False  # Should be incomplete
        
        # Mark as complete
        success = self.service.mark_complete(todo_id)
        
        assert success is True
        
        # Verify it's now complete
        updated_todo = self.service.get_todo_by_id(todo_id)
        assert updated_todo is not None
        assert updated_todo[2] is True  # Should be complete
    
    def test_mark_complete_not_exists(self):
        """Test marking a non-existent todo as complete."""
        success = self.service.mark_complete(999)
        
        assert success is False
    
    def test_mark_incomplete_success(self):
        """Test marking a todo as incomplete successfully."""
        # Add a todo and mark it as complete
        todo_id = self.service.add_todo("Test task")
        self.service.mark_complete(todo_id)
        
        # Verify it's initially complete
        todo = self.service.get_todo_by_id(todo_id)
        assert todo is not None
        assert todo[2] is True  # Should be complete
        
        # Mark as incomplete
        success = self.service.mark_incomplete(todo_id)
        
        assert success is True
        
        # Verify it's now incomplete
        updated_todo = self.service.get_todo_by_id(todo_id)
        assert updated_todo is not None
        assert updated_todo[2] is False  # Should be incomplete
    
    def test_mark_incomplete_not_exists(self):
        """Test marking a non-existent todo as incomplete."""
        success = self.service.mark_incomplete(999)
        
        assert success is False
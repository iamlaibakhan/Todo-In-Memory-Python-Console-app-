"""
Integration tests for session state maintenance.
"""
from src.models.todo import Todo
from src.repositories.todo_repository import TodoRepository
from src.services.todo_service import TodoService


class TestSessionState:
    """Test cases for session state maintenance."""
    
    def test_session_state_maintained_within_session(self):
        """Test that state is maintained during a session."""
        # Create repository and service
        repo = TodoRepository()
        service = TodoService(repo)
        
        # Add some todos
        id1 = service.add_todo("First task")
        id2 = service.add_todo("Second task")
        
        # Verify they exist
        todos = service.get_all_todos()
        assert len(todos) == 2
        
        # Update one
        service.update_todo(id1, new_title="Updated first task")
        
        # Verify update
        updated_todo = service.get_todo_by_id(id1)
        assert updated_todo is not None
        assert updated_todo[1] == "Updated first task"
        
        # Mark one as complete
        service.mark_complete(id2)
        
        # Verify completion
        completed_todo = service.get_todo_by_id(id2)
        assert completed_todo is not None
        assert completed_todo[2] is True
        
        # Verify all state changes are maintained
        all_todos = service.get_all_todos()
        assert len(all_todos) == 2
        
        # Find the updated and completed todos
        updated_found = False
        completed_found = False
        
        for todo_id, title, completed in all_todos:
            if todo_id == id1 and title == "Updated first task":
                updated_found = True
            if todo_id == id2 and completed is True:
                completed_found = True
        
        assert updated_found is True
        assert completed_found is True
    
    def test_no_persistence_between_sessions_simulation(self):
        """Test that state is not persisted between sessions (simulated by creating new instances)."""
        # First "session" - add some todos
        repo1 = TodoRepository()
        service1 = TodoService(repo1)
        
        id1 = service1.add_todo("Task from first session")
        id2 = service1.add_todo("Another task from first session")
        
        # Verify they exist in first session
        todos_first_session = service1.get_all_todos()
        assert len(todos_first_session) == 2
        
        # Get the actual todo objects from the first session for comparison
        first_session_todo1 = service1.get_todo_by_id(id1)
        first_session_todo2 = service1.get_todo_by_id(id2)
        assert first_session_todo1 is not None
        assert first_session_todo2 is not None
        
        # Simulate ending the first session and starting a new one
        # (by creating new instances of repo and service)
        repo2 = TodoRepository()
        service2 = TodoService(repo2)
        
        # Verify that no todos from the first session exist in the new session
        todos_second_session = service2.get_all_todos()
        assert len(todos_second_session) == 0
        
        # Verify that trying to access todos from first session fails in the new session
        todo_from_first_session = service2.get_todo_by_id(id1)
        assert todo_from_first_session is None
        
        # Add a todo in the new session (which will get ID 1 again, since it's a fresh repository)
        new_id = service2.add_todo("Task from second session")
        
        # The new todo should have ID 1 (restarting from the beginning)
        assert new_id == 1
        
        # Verify it exists in the new session
        todos_second_session = service2.get_all_todos()
        assert len(todos_second_session) == 1
        new_session_todo = service2.get_todo_by_id(new_id)
        assert new_session_todo is not None
        assert new_session_todo[1] == "Task from second session"  # Check the title
        
        # The new session should not have access to the first session's todos
        # Even though the ID might be reused, the content should be different
        if new_id == id1:  # If IDs are the same (which they will be in this case)
            # The content should be different
            assert new_session_todo[1] != first_session_todo1[1]  # Different titles
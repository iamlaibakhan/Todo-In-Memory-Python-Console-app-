"""
Unit tests for CLIInterface.
"""
import pytest
from unittest.mock import Mock
from src.cli.cli_interface import CLIInterface


class TestCLIInterface:
    """Test cases for CLIInterface methods."""
    
    def setup_method(self):
        """Set up a CLI interface for each test."""
        self.mock_service = Mock()
        self.cli = CLIInterface(self.mock_service)
    
    def test_parse_command_simple(self):
        """Test parsing simple commands without arguments."""
        command, args = self.cli.parse_command("list")
        
        assert command == "list"
        assert args == []
    
    def test_parse_command_with_args(self):
        """Test parsing commands with arguments."""
        command, args = self.cli.parse_command("add buy groceries")
        
        assert command == "add"
        assert args == ["buy", "groceries"]
    
    def test_parse_command_with_quoted_args(self):
        """Test parsing commands with quoted arguments."""
        command, args = self.cli.parse_command('add "buy groceries and milk"')
        
        assert command == "add"
        assert args == ["buy groceries and milk"]
    
    def test_parse_command_with_mixed_args(self):
        """Test parsing commands with mixed quoted and unquoted arguments."""
        command, args = self.cli.parse_command('update 1 "new description"')
        
        assert command == "update"
        assert args == ["1", "new description"]
    
    def test_parse_command_empty_input(self):
        """Test parsing empty input."""
        command, args = self.cli.parse_command("")
        
        assert command == ""
        assert args == []
    
    def test_parse_command_whitespace_only(self):
        """Test parsing whitespace-only input."""
        command, args = self.cli.parse_command("   ")
        
        assert command == ""
        assert args == []
    
    def test_render_todo_list_empty(self):
        """Test rendering an empty todo list."""
        todos = []
        result = self.cli.render_todo_list(todos)
        
        assert result == "No todos found."
    
    def test_render_todo_list_single_item(self):
        """Test rendering a todo list with a single item."""
        todos = [(1, "Buy groceries", False)]
        result = self.cli.render_todo_list(todos)
        
        expected = "1. [ ] Buy groceries"
        assert result == expected
    
    def test_render_todo_list_multiple_items(self):
        """Test rendering a todo list with multiple items."""
        todos = [
            (1, "Buy groceries", False),
            (2, "Walk the dog", True),
            (3, "Finish report", False)
        ]
        result = self.cli.render_todo_list(todos)
        
        expected = "1. [ ] Buy groceries\n2. [x] Walk the dog\n3. [ ] Finish report"
        assert result == expected
    
    def test_render_todo_list_completed_items(self):
        """Test rendering a todo list with completed items."""
        todos = [(1, "Completed task", True), (2, "Incomplete task", False)]
        result = self.cli.render_todo_list(todos)
        
        expected = "1. [x] Completed task\n2. [ ] Incomplete task"
        assert result == expected
    
    def test_handle_add_success(self):
        """Test handling the add command successfully."""
        self.mock_service.add_todo.return_value = 1
        
        result = self.cli.handle_add(["buy groceries"])
        
        self.mock_service.add_todo.assert_called_once_with("buy groceries")
        assert result == 'Added todo: "buy groceries" (ID: 1)'
    
    def test_handle_add_missing_args(self):
        """Test handling the add command with missing arguments."""
        result = self.cli.handle_add([])
        
        assert "Error: Please provide a description for the new todo item." in result
    
    def test_handle_list_success(self):
        """Test handling the list command successfully."""
        mock_todos = [(1, "Task 1", False), (2, "Task 2", True)]
        self.mock_service.get_all_todos.return_value = mock_todos
        
        result = self.cli.handle_list([])
        
        self.mock_service.get_all_todos.assert_called_once()
        assert "1. [ ] Task 1" in result
        assert "2. [x] Task 2" in result
    
    def test_handle_list_with_args_error(self):
        """Test handling the list command with unexpected arguments."""
        result = self.cli.handle_list(["unexpected", "args"])
        
        assert "Error: 'list' command takes no arguments." in result
    
    def test_handle_update_success(self):
        """Test handling the update command successfully."""
        self.mock_service.update_todo.return_value = True
        
        result = self.cli.handle_update(["1", "updated description"])
        
        self.mock_service.update_todo.assert_called_once_with(1, new_title="updated description")
        assert "Updated todo 1:" in result
    
    def test_handle_update_missing_args(self):
        """Test handling the update command with missing arguments."""
        result = self.cli.handle_update(["1"])
        
        assert "Error: Please provide an ID and a new description." in result
    
    def test_handle_update_invalid_id(self):
        """Test handling the update command with an invalid ID."""
        result = self.cli.handle_update(["invalid", "description"])
        
        assert "Error: Invalid ID 'invalid'. Please provide a numeric ID." in result
    
    def test_handle_update_todo_not_found(self):
        """Test handling the update command when todo is not found."""
        self.mock_service.update_todo.return_value = False
        
        result = self.cli.handle_update(["1", "updated description"])
        
        assert "Error: Todo with ID 1 not found." in result
    
    def test_handle_delete_success(self):
        """Test handling the delete command successfully."""
        self.mock_service.delete_todo.return_value = True
        
        result = self.cli.handle_delete(["1"])
        
        self.mock_service.delete_todo.assert_called_once_with(1)
        assert "Deleted todo 1." in result
    
    def test_handle_delete_wrong_number_of_args(self):
        """Test handling the delete command with wrong number of arguments."""
        result = self.cli.handle_delete(["1", "extra"])
        
        assert "Error: Please provide exactly one ID." in result
    
    def test_handle_delete_invalid_id(self):
        """Test handling the delete command with an invalid ID."""
        result = self.cli.handle_delete(["invalid"])
        
        assert "Error: Invalid ID 'invalid'. Please provide a numeric ID." in result
    
    def test_handle_delete_todo_not_found(self):
        """Test handling the delete command when todo is not found."""
        self.mock_service.delete_todo.return_value = False
        
        result = self.cli.handle_delete(["1"])
        
        assert "Error: Todo with ID 1 not found." in result
    
    def test_handle_complete_success(self):
        """Test handling the complete command successfully."""
        self.mock_service.mark_complete.return_value = True
        
        result = self.cli.handle_complete(["1"])
        
        self.mock_service.mark_complete.assert_called_once_with(1)
        assert "Marked todo 1 as complete." in result
    
    def test_handle_complete_wrong_number_of_args(self):
        """Test handling the complete command with wrong number of arguments."""
        result = self.cli.handle_complete(["1", "extra"])
        
        assert "Error: Please provide exactly one ID." in result
    
    def test_handle_complete_invalid_id(self):
        """Test handling the complete command with an invalid ID."""
        result = self.cli.handle_complete(["invalid"])
        
        assert "Error: Invalid ID 'invalid'. Please provide a numeric ID." in result
    
    def test_handle_complete_todo_not_found(self):
        """Test handling the complete command when todo is not found."""
        self.mock_service.mark_complete.return_value = False
        
        result = self.cli.handle_complete(["1"])
        
        assert "Error: Todo with ID 1 not found." in result
    
    def test_handle_incomplete_success(self):
        """Test handling the incomplete command successfully."""
        self.mock_service.mark_incomplete.return_value = True
        
        result = self.cli.handle_incomplete(["1"])
        
        self.mock_service.mark_incomplete.assert_called_once_with(1)
        assert "Marked todo 1 as incomplete." in result
    
    def test_handle_incomplete_wrong_number_of_args(self):
        """Test handling the incomplete command with wrong number of arguments."""
        result = self.cli.handle_incomplete(["1", "extra"])
        
        assert "Error: Please provide exactly one ID." in result
    
    def test_handle_incomplete_invalid_id(self):
        """Test handling the incomplete command with an invalid ID."""
        result = self.cli.handle_incomplete(["invalid"])
        
        assert "Error: Invalid ID 'invalid'. Please provide a numeric ID." in result
    
    def test_handle_incomplete_todo_not_found(self):
        """Test handling the incomplete command when todo is not found."""
        self.mock_service.mark_incomplete.return_value = False
        
        result = self.cli.handle_incomplete(["1"])
        
        assert "Error: Todo with ID 1 not found." in result
    
    def test_handle_command_unknown(self):
        """Test handling an unknown command."""
        result = self.cli.handle_command("unknown_command", [])
        
        assert "Unknown command: unknown_command" in result
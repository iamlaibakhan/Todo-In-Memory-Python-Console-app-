"""
CLI interface for parsing user input and rendering output.
"""
import sys
from typing import Tuple, List
from src.services.todo_service import TodoService


class CLIInterface:
    """
    CLI interface class for handling user input/output and command routing.
    
    Attributes:
        service (TodoService): The service for business logic
    """
    
    def __init__(self, service: TodoService):
        """
        Initialize the CLI interface with a service.
        
        Args:
            service (TodoService): The service to use for business logic
        """
        self.service = service
    
    def display_help(self) -> None:
        """
        Displays help information with available commands.
        """
        help_text = """
Available commands:
  add "task description"    - Add a new todo item
  list                      - Display all todo items
  update <id> "new desc"    - Update an existing todo item
  delete <id>               - Delete a todo item
  complete <id>             - Mark a todo item as complete
  incomplete <id>           - Mark a todo item as incomplete
  help                      - Display this help message
  exit                      - Exit the application
        """
        print(help_text)
    
    def parse_command(self, user_input: str) -> Tuple[str, List[str]]:
        """
        Parses user input into command and arguments.
        
        Args:
            user_input (str): Raw user input string
            
        Returns:
            Tuple[str, List[str]]: Tuple containing (command, arguments list)
        """
        if not user_input.strip():
            return "", []
        
        # Split the input into parts
        parts = user_input.strip().split()
        
        if not parts:
            return "", []
        
        command = parts[0].lower()
        args = parts[1:] if len(parts) > 1 else []
        
        # Handle quoted arguments
        if '"' in user_input or "'" in user_input:
            # For quoted arguments, we'll use a more sophisticated parsing
            args = self._parse_with_quotes(user_input, command)
        
        return command, args
    
    def _parse_with_quotes(self, user_input: str, command: str) -> List[str]:
        """
        Helper method to parse arguments that may contain quoted strings.
        
        Args:
            user_input (str): The full user input
            command (str): The command part
            
        Returns:
            List[str]: List of parsed arguments
        """
        # Find the position after the command
        pos = len(command)
        # Skip any whitespace after the command
        while pos < len(user_input) and user_input[pos] == ' ':
            pos += 1
        
        if pos >= len(user_input):
            return []
        
        # Extract the rest of the input
        remainder = user_input[pos:]
        
        # Parse arguments considering quotes
        args = []
        current_arg = ""
        in_quotes = False
        quote_char = None
        
        i = 0
        while i < len(remainder):
            char = remainder[i]
            
            # Handle quotes
            if char in ['"', "'"] and not in_quotes:
                in_quotes = True
                quote_char = char
            elif char == quote_char and in_quotes:
                in_quotes = False
                quote_char = None
            # Handle spaces outside of quotes
            elif char == ' ' and not in_quotes:
                if current_arg:
                    args.append(current_arg)
                    current_arg = ""
            # Add character to current argument
            else:
                current_arg += char
            
            i += 1
        
        # Add the last argument if it exists
        if current_arg:
            args.append(current_arg)
        
        return args
    
    def render_todo_list(self, todos: List[Tuple[int, str, bool]]) -> str:
        """
        Formats the todo list for display.
        
        Args:
            todos (List[Tuple[int, str, bool]]): List of todos to format
            
        Returns:
            str: Formatted string representation of the todo list
        """
        if not todos:
            return "No todos found."
        
        output_lines = []
        for todo_id, title, completed in todos:
            status = "x" if completed else " "
            output_lines.append(f"{todo_id}. [{status}] {title}")
        
        return "\n".join(output_lines)
    
    def handle_add(self, args: List[str]) -> str:
        """
        Handle the 'add' command.
        
        Args:
            args (List[str]): Arguments for the command
            
        Returns:
            str: Result message
        """
        if len(args) < 1:
            return "Error: Please provide a description for the new todo item.\nUsage: add \"task description\""
        
        description = " ".join(args)
        try:
            todo_id = self.service.add_todo(description)
            return f"Added todo: \"{description}\" (ID: {todo_id})"
        except ValueError as e:
            return f"Error: {str(e)}"
    
    def handle_list(self, args: List[str]) -> str:
        """
        Handle the 'list' command.
        
        Args:
            args (List[str]): Arguments for the command
            
        Returns:
            str: Result message
        """
        if args:
            return "Error: 'list' command takes no arguments.\nUsage: list"
        
        todos = self.service.get_all_todos()
        return self.render_todo_list(todos)
    
    def handle_update(self, args: List[str]) -> str:
        """
        Handle the 'update' command.
        
        Args:
            args (List[str]): Arguments for the command
            
        Returns:
            str: Result message
        """
        if len(args) < 2:
            return "Error: Please provide an ID and a new description.\nUsage: update <id> \"new description\""
        
        try:
            todo_id = int(args[0])
        except ValueError:
            return f"Error: Invalid ID '{args[0]}'. Please provide a numeric ID."
        
        new_description = " ".join(args[1:])
        
        try:
            success = self.service.update_todo(todo_id, new_title=new_description)
            if success:
                return f"Updated todo {todo_id}: \"{new_description}\""
            else:
                return f"Error: Todo with ID {todo_id} not found."
        except ValueError as e:
            return f"Error: {str(e)}"
    
    def handle_delete(self, args: List[str]) -> str:
        """
        Handle the 'delete' command.
        
        Args:
            args (List[str]): Arguments for the command
            
        Returns:
            str: Result message
        """
        if len(args) != 1:
            return "Error: Please provide exactly one ID.\nUsage: delete <id>"
        
        try:
            todo_id = int(args[0])
        except ValueError:
            return f"Error: Invalid ID '{args[0]}'. Please provide a numeric ID."
        
        success = self.service.delete_todo(todo_id)
        if success:
            return f"Deleted todo {todo_id}."
        else:
            return f"Error: Todo with ID {todo_id} not found."
    
    def handle_complete(self, args: List[str]) -> str:
        """
        Handle the 'complete' command.
        
        Args:
            args (List[str]): Arguments for the command
            
        Returns:
            str: Result message
        """
        if len(args) != 1:
            return "Error: Please provide exactly one ID.\nUsage: complete <id>"
        
        try:
            todo_id = int(args[0])
        except ValueError:
            return f"Error: Invalid ID '{args[0]}'. Please provide a numeric ID."
        
        success = self.service.mark_complete(todo_id)
        if success:
            return f"Marked todo {todo_id} as complete."
        else:
            return f"Error: Todo with ID {todo_id} not found."
    
    def handle_incomplete(self, args: List[str]) -> str:
        """
        Handle the 'incomplete' command.
        
        Args:
            args (List[str]): Arguments for the command
            
        Returns:
            str: Result message
        """
        if len(args) != 1:
            return "Error: Please provide exactly one ID.\nUsage: incomplete <id>"
        
        try:
            todo_id = int(args[0])
        except ValueError:
            return f"Error: Invalid ID '{args[0]}'. Please provide a numeric ID."
        
        success = self.service.mark_incomplete(todo_id)
        if success:
            return f"Marked todo {todo_id} as incomplete."
        else:
            return f"Error: Todo with ID {todo_id} not found."
    
    def handle_command(self, command: str, args: List[str]) -> str:
        """
        Route commands to appropriate handlers.
        
        Args:
            command (str): The command to handle
            args (List[str]): Arguments for the command
            
        Returns:
            str: Result message
        """
        if command == "add":
            return self.handle_add(args)
        elif command == "list":
            return self.handle_list(args)
        elif command == "update":
            return self.handle_update(args)
        elif command == "delete":
            return self.handle_delete(args)
        elif command == "complete":
            return self.handle_complete(args)
        elif command == "incomplete":
            return self.handle_incomplete(args)
        elif command == "help":
            self.display_help()
            return ""
        elif command == "exit":
            print("Goodbye!")
            sys.exit(0)
        else:
            return f"Unknown command: {command}\nType 'help' for available commands."
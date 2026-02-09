"""
Main entry point for the console todo application.
"""
from src.repositories.todo_repository import TodoRepository
from src.services.todo_service import TodoService
from src.cli.cli_interface import CLIInterface


def main():
    """
    Main function to run the console todo application.
    """
    print("Welcome to the Console Todo App!")
    print("Type 'help' for available commands or 'exit' to quit.")
    
    # Initialize the application components
    repository = TodoRepository()
    service = TodoService(repository)
    cli = CLIInterface(service)
    
    # Main application loop
    while True:
        try:
            # Get user input
            user_input = input("\n> ").strip()
            
            # Parse the command
            command, args = cli.parse_command(user_input)
            
            # Handle the command
            result = cli.handle_command(command, args)
            
            # Display the result if there is one
            if result:
                print(result)
                
        except KeyboardInterrupt:
            print("\n\nGoodbye!")
            break
        except EOFError:
            print("\n\nGoodbye!")
            break


if __name__ == "__main__":
    main()
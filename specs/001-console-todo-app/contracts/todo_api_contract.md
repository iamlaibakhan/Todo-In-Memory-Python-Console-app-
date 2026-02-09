# API Contracts: Console Todo App

## Todo Service Interface

### add_todo(title: str) -> int
**Description**: Adds a new todo item to the in-memory store
**Parameters**: 
- title (str): The description of the todo item
**Returns**: int - The ID of the newly created todo
**Errors**: ValueError if title is empty after trimming
**Side Effects**: Increments the global ID counter

### get_all_todos() -> List[Tuple[int, str, bool]]
**Description**: Retrieves all todo items from the store
**Returns**: List of tuples containing (id, title, completed) for each todo
**Errors**: None

### get_todo_by_id(todo_id: int) -> Optional[Tuple[int, str, bool]]
**Description**: Retrieves a specific todo item by its ID
**Parameters**: 
- todo_id (int): The ID of the todo to retrieve
**Returns**: Tuple containing (id, title, completed) or None if not found
**Errors**: None

### update_todo(todo_id: int, new_title: str = None, completed: bool = None) -> bool
**Description**: Updates an existing todo item
**Parameters**: 
- todo_id (int): The ID of the todo to update
- new_title (str, optional): New title for the todo
- completed (bool, optional): New completion status
**Returns**: bool - True if update was successful, False if todo not found
**Errors**: ValueError if new_title is empty after trimming

### delete_todo(todo_id: int) -> bool
**Description**: Deletes a todo item by its ID
**Parameters**: 
- todo_id (int): The ID of the todo to delete
**Returns**: bool - True if deletion was successful, False if todo not found
**Errors**: None

### mark_complete(todo_id: int) -> bool
**Description**: Marks a todo item as complete
**Parameters**: 
- todo_id (int): The ID of the todo to mark complete
**Returns**: bool - True if operation was successful, False if todo not found
**Errors**: None

### mark_incomplete(todo_id: int) -> bool
**Description**: Marks a todo item as incomplete
**Parameters**: 
- todo_id (int): The ID of the todo to mark incomplete
**Returns**: bool - True if operation was successful, False if todo not found
**Errors**: None

## CLI Interface Functions

### display_help() -> None
**Description**: Displays help information with available commands
**Parameters**: None
**Returns**: None
**Errors**: None

### parse_command(user_input: str) -> Tuple[str, List[str]]
**Description**: Parses user input into command and arguments
**Parameters**: 
- user_input (str): Raw user input string
**Returns**: Tuple containing (command, arguments list)
**Errors**: None

### render_todo_list(todos: List[Tuple[int, str, bool]]) -> str
**Description**: Formats the todo list for display
**Parameters**: 
- todos (List[Tuple[int, str, bool]]): List of todos to format
**Returns**: str - Formatted string representation of the todo list
**Errors**: None
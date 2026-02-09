# Data Model: Console Todo App

## Todo Entity

**Attributes:**
- `id` (int): Unique identifier for the todo item (auto-generated sequence)
- `title` (str): The description/text of the todo item (required, non-empty)
- `completed` (bool): Status indicating if the todo is completed (default: False)

**Validation Rules:**
- `id` must be unique within the in-memory store
- `title` must be a non-empty string (after stripping whitespace)
- `completed` must be a boolean value

**State Transitions:**
- `active` → `completed`: When user marks todo as complete
- `completed` → `active`: When user marks todo as incomplete (update operation)

## In-Memory Store Structure

**Repository:**
- `todos` (list): A list containing all Todo entities in memory
- `next_id` (int): Counter for generating unique IDs (starts at 1)

**Operations Supported:**
- `add(todo)`: Adds a new todo to the list
- `get_all()`: Returns all todos
- `get_by_id(id)`: Returns a specific todo by ID
- `update(id, updated_todo)`: Updates an existing todo
- `delete(id)`: Removes a todo by ID
- `clear()`: Clears all todos (resets store)
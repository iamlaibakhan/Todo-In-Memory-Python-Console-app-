# Console Todo App

A simple in-memory console todo application built with Python 3.13+.

## Features

- Add, view, update, delete, and mark complete todo items
- In-memory storage (no files, no DB)
- Clean, modular Python project structure
- Deterministic CLI behavior with input validation
- Single-user, offline usage

## Requirements

- Python 3.13 or higher

## Installation

1. Clone or download the project
2. Navigate to the project directory
3. Install dependencies (if any) using pip

## Usage

Run the application:

```bash
python src/main.py
```

The application will start and display a welcome message with available commands.

### Available Commands

- `add "task description"` - Add a new todo item
- `list` - Display all todo items
- `update <id> "new description"` - Update an existing todo item
- `delete <id>` - Delete a todo item
- `complete <id>` - Mark a todo item as complete
- `incomplete <id>` - Mark a todo item as incomplete
- `help` - Display help information
- `exit` - Exit the application

### Example Usage

```
> add Buy groceries
Added todo: "Buy groceries" (ID: 1)

> add Call dentist
Added todo: "Call dentist" (ID: 2)

> list
1. [ ] Buy groceries
2. [ ] Call dentist

> complete 1
Marked todo 1 as complete

> list
1. [x] Buy groceries
2. [ ] Call dentist

> update 2 Schedule dentist appointment for next week
Updated todo 2: "Schedule dentist appointment for next week"

> list
1. [x] Buy groceries
2. [ ] Schedule dentist appointment for next week

> exit
Goodbye!
```

## Architecture

The application follows a clean architecture pattern with:

- **Models**: Represent the data structures (Todo)
- **Repositories**: Handle data storage (in-memory list)
- **Services**: Contain business logic (TodoService)
- **CLI**: Handle user input/output

## Testing

To run the tests:

```bash
pytest
```

Or for more detailed output:

```bash
pytest -v
```

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests for new functionality
5. Run the test suite
6. Submit a pull request

## License

This project is licensed under the MIT License.
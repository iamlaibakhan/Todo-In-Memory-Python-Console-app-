# Quickstart Guide: Console Todo App

## Overview
This guide will help you get started with the in-memory console todo application. The app allows you to manage your tasks through a simple command-line interface with no external dependencies.

## Prerequisites
- Python 3.13 or higher
- UV package manager (optional, for dependency management)

## Installation
1. Clone or download the project files
2. Navigate to the project directory
3. Ensure you have Python 3.13+ installed (`python --version`)

## Running the Application
1. Navigate to the project root directory
2. Run the application: `python src/main.py`
3. The application will start and display a welcome message with available commands

## Available Commands
- `add "task description"` - Add a new todo item
- `list` - Display all todo items
- `update <id> "new description"` - Update an existing todo item
- `delete <id>` - Delete a todo item
- `complete <id>` - Mark a todo item as complete
- `help` - Display help information
- `exit` - Exit the application

## Example Usage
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

## Troubleshooting
- If you get a Python version error, ensure you have Python 3.13+ installed
- If commands don't work, ensure you're typing them exactly as specified
- Invalid IDs will result in error messages - use the `list` command to see valid IDs

## Architecture
The application follows a clean architecture pattern with:
- Models: Represent the data structures (Todo)
- Repositories: Handle data storage (in-memory list)
- Services: Contain business logic (TodoService)
- CLI: Handle user input/output
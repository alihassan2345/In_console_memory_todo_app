# In-Memory Todo Console Application

A simple command-line todo application that manages tasks entirely in memory. The application demonstrates clean architecture and follows spec-driven development principles.

## Features

- Add tasks with title and description
- View all tasks with their ID, title, description, and completion status
- Update existing task's title or description by ID
- Delete tasks by ID
- Mark tasks as complete or incomplete by ID
- All data stored in memory only (no persistence)

## Requirements

- Python 3.13 or higher

## Setup

1. Clone or download this repository
2. Navigate to the project directory
3. Install dependencies (if any) with your preferred package manager

## Usage

Run the application with:

```bash
python src/cli/todo_app.py
```

Or if you have the project set up with a script:

```bash
python -m src.cli.todo_app
```

## How to Use

1. **Add a task**: Select option 1, enter a title and optional description
2. **View tasks**: Select option 2 to see all tasks with their status
3. **Update a task**: Select option 3, enter the task ID and new details
4. **Delete a task**: Select option 4, enter the task ID to remove
5. **Mark task complete/incomplete**: Select option 5, enter the task ID to toggle status
6. **Exit**: Select option 6 to quit the application

## Architecture

The application follows a clean architecture pattern:

- `src/models/task.py`: Defines the Task data model and in-memory storage
- `src/services/task_service.py`: Contains business logic for task operations
- `src/cli/todo_app.py`: Provides the console interface and user interaction

## Project Structure

```
src/
├── models/
│   └── task.py          # Task data model and in-memory storage
├── services/
│   └── task_service.py  # Core task operations (add, update, delete, etc.)
└── cli/
    └── todo_app.py      # Console interface and menu system
```

## Constraints

- All data exists only in runtime memory
- No file I/O or database persistence
- Console-only interface
- No external dependencies beyond Python standard library
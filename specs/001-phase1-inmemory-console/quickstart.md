# Quickstart: Phase I – In-Memory Console Todo

**Feature**: 001-phase1-inmemory-console
**Date**: 2025-12-27

## Prerequisites

- Python 3.13 or higher
- No additional packages required

## Installation

```bash
# Clone the repository
git clone https://github.com/hibameo/todo-app.git
cd todo-app

# Verify Python version
python --version  # Should be 3.13+
```

## Running the Application

```bash
# From repository root
python -m src.main

# Or directly
python src/main.py
```

## Usage Guide

### Main Menu

When you start the application, you'll see:

```
=== Todo Application ===

Main Menu:
1. Add Task
2. View Tasks
3. Update Task
4. Delete Task
5. Mark Complete
6. Mark Incomplete
7. Exit

Select option:
```

### Operations

#### 1. Add a Task

```
Select option: 1
Enter task title: Buy groceries
Task added successfully (ID: 1)
```

#### 2. View All Tasks

```
Select option: 2

Tasks:
[1] [ ] Buy groceries
[2] [X] Call dentist
[3] [ ] Write report
```

Legend:
- `[ ]` = Incomplete
- `[X]` = Complete

#### 3. Update a Task

```
Select option: 3
Enter task ID to update: 1
Enter new title: Buy organic groceries
Task updated successfully
```

#### 4. Delete a Task

```
Select option: 4
Enter task ID to delete: 2
Task deleted successfully
```

#### 5. Mark Task Complete

```
Select option: 5
Enter task ID: 1
Task marked as complete
```

#### 6. Mark Task Incomplete

```
Select option: 6
Enter task ID: 1
Task marked as incomplete
```

#### 7. Exit

```
Select option: 7
Goodbye!
```

## Error Handling

### Invalid Menu Option

```
Select option: 9
Invalid option. Please try again.
```

### Invalid Task ID

```
Select option: 3
Enter task ID to update: 99
Task not found: ID 99
```

### Empty Task Title

```
Select option: 1
Enter task title:
Task title cannot be empty
```

### Non-numeric ID Input

```
Select option: 3
Enter task ID to update: abc
Invalid ID format. Please enter a number.
```

## Keyboard Shortcuts

- **Ctrl+C**: Exit application gracefully

## Limitations (Phase I)

- Tasks are stored in memory only (lost when application exits)
- Single user, single session
- No persistence to files or database
- No search or filter functionality
- No task priorities or due dates

## Testing

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=src

# Run specific test file
pytest tests/unit/test_task_service.py
```

## Project Structure

```
todo-app/
├── src/
│   ├── __init__.py
│   ├── main.py              # Entry point
│   ├── models/
│   │   ├── __init__.py
│   │   └── task.py          # Task dataclass
│   ├── services/
│   │   ├── __init__.py
│   │   └── task_service.py  # Business logic
│   └── cli/
│       ├── __init__.py
│       └── menu.py          # CLI interface
├── tests/
│   ├── unit/
│   └── integration/
└── specs/
    └── 001-phase1-inmemory-console/
        ├── spec.md
        ├── plan.md
        └── tasks.md
```

## Troubleshooting

### "Python not found"

Ensure Python 3.13+ is installed and in your PATH:

```bash
# Windows
py --version

# macOS/Linux
python3 --version
```

### "Module not found"

Run from the repository root directory:

```bash
cd todo-app
python -m src.main
```

## Next Steps

After Phase I is complete, Phase II will add:
- File-based persistence
- Data survives application restart

See the project constitution for the full roadmap.

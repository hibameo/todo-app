# Evolution of Todo - Phase I

A progressive todo application demonstrating software evolution from simple console app to cloud-native distributed system.

## Current Phase: I - In-Memory Console Application

Phase I implements a basic Python console-based todo application with in-memory storage.

### Features

- Add tasks with title
- View all tasks with completion status
- Update task titles
- Delete tasks
- Mark tasks complete/incomplete
- Menu-driven CLI interface

### Requirements

- Python 3.13 or higher
- No additional dependencies for runtime

### Installation

```bash
git clone https://github.com/hibameo/todo-app.git
cd todo-app
```

### Running the Application

```bash
# From repository root
python src/main.py

# Or as a module
python -m src.main
```

### Usage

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

### Running Tests

```bash
# Install dev dependencies
pip install pytest pytest-cov

# Run all tests
pytest

# Run with coverage
pytest --cov=src
```

### Project Structure

```
todo-app/
├── src/
│   ├── __init__.py
│   ├── main.py              # Entry point
│   ├── exceptions.py        # Custom exceptions
│   ├── models/
│   │   └── task.py          # Task dataclass
│   ├── services/
│   │   └── task_service.py  # Business logic
│   └── cli/
│       └── menu.py          # CLI interface
├── tests/
│   ├── unit/
│   └── integration/
├── specs/                   # SDD artifacts
│   └── 001-phase1-inmemory-console/
└── .specify/                # SpecKit configuration
```

### Phase Roadmap

| Phase | Description | Status |
|-------|-------------|--------|
| I | In-memory console app | Current |
| II | File-based persistence | Planned |
| III | Database persistence (Neon DB) | Planned |
| IV | Web application (FastAPI + Next.js) | Planned |
| V | Cloud-native (Docker, K8s, Kafka) | Planned |

### Spec-Driven Development

This project follows Spec-Driven Development (SDD) methodology:

1. **Constitution** → Project principles and constraints
2. **Specification** → What to build (user stories, requirements)
3. **Plan** → How to build it (architecture, design)
4. **Tasks** → Atomic implementation steps
5. **Implementation** → Code following the plan

See `.specify/memory/constitution.md` for project governance.

### License

MIT

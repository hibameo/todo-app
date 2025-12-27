# Implementation Plan: Phase I – In-Memory Console Todo

**Branch**: `001-phase1-inmemory-console` | **Date**: 2025-12-27 | **Spec**: [spec.md](./spec.md)
**Input**: Feature specification from `/specs/001-phase1-inmemory-console/spec.md`

## Summary

Phase I implements a Python console-based todo application with in-memory storage. The application provides a menu-driven interface for basic task management: add, view, update, delete, and toggle completion status. No persistence, external dependencies, or advanced features are included per constitutional constraints.

## Technical Context

**Language/Version**: Python 3.13+
**Primary Dependencies**: None (standard library only)
**Storage**: In-memory (Python dict/list)
**Testing**: pytest (for unit tests)
**Target Platform**: Cross-platform console (Windows/macOS/Linux)
**Project Type**: Single Python application
**Performance Goals**: Instant response (<100ms) for all operations
**Constraints**: No file I/O, no databases, no network, no external packages
**Scale/Scope**: Single user, single session, ~100 tasks maximum practical limit

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

| Principle | Status | Notes |
|-----------|--------|-------|
| I. Spec-Driven Development | ✅ PASS | Plan derived from approved spec.md |
| II. Agent Behavior Rules | ✅ PASS | No feature invention; follows spec exactly |
| III. Phase Governance | ✅ PASS | Phase I scope only; no future features |
| IV. Technology Stack | ✅ PASS | Python 3.13+, no forbidden technologies |
| V. Quality Architecture | ✅ PASS | Clean separation: data/business/presentation |
| VI. Testing Discipline | ✅ PASS | Unit tests planned for business logic |

**Forbidden Technology Check**:
- [x] No databases
- [x] No file storage
- [x] No web frameworks
- [x] No external services
- [x] No authentication

## Project Structure

### Documentation (this feature)

```text
specs/001-phase1-inmemory-console/
├── spec.md              # Feature specification
├── plan.md              # This file
├── research.md          # Phase 0 output
├── data-model.md        # Phase 1 output
├── quickstart.md        # Phase 1 output
├── tasks.md             # Phase 2 output (/sp.tasks)
├── contracts/           # N/A for Phase I (no API)
└── checklists/
    └── requirements.md  # Spec validation checklist
```

### Source Code (repository root)

```text
src/
├── __init__.py          # Package marker
├── main.py              # Application entry point
├── models/
│   ├── __init__.py
│   └── task.py          # Task dataclass
├── services/
│   ├── __init__.py
│   └── task_service.py  # Task management business logic
└── cli/
    ├── __init__.py
    └── menu.py          # CLI menu and user interaction

tests/
├── __init__.py
├── unit/
│   ├── __init__.py
│   ├── test_task.py     # Task model tests
│   └── test_task_service.py  # Service logic tests
└── integration/
    ├── __init__.py
    └── test_cli.py      # End-to-end CLI tests
```

**Structure Decision**: Single project structure selected. Clean separation between:
- `models/`: Pure data structures (Task dataclass)
- `services/`: Business logic (TaskService for CRUD operations)
- `cli/`: User interface layer (menu display, input handling)

## Architecture Design

### Component Overview

```
┌─────────────────────────────────────────────────────────┐
│                    main.py (Entry Point)                 │
│                   Initializes and runs CLI               │
└─────────────────────┬───────────────────────────────────┘
                      │
┌─────────────────────▼───────────────────────────────────┐
│                    cli/menu.py                           │
│              Menu display, user input handling           │
│              Delegates operations to service             │
└─────────────────────┬───────────────────────────────────┘
                      │
┌─────────────────────▼───────────────────────────────────┐
│                 services/task_service.py                 │
│              Business logic: CRUD operations             │
│              Manages task collection in-memory           │
└─────────────────────┬───────────────────────────────────┘
                      │
┌─────────────────────▼───────────────────────────────────┐
│                   models/task.py                         │
│              Task dataclass with id, title, completed    │
└─────────────────────────────────────────────────────────┘
```

### Data Flow

1. **User Input** → `cli/menu.py` captures and validates input format
2. **Command Dispatch** → Menu calls appropriate `TaskService` method
3. **Business Logic** → `TaskService` performs operation, validates business rules
4. **Data Storage** → Tasks stored in `TaskService._tasks: dict[int, Task]`
5. **Response** → Result returned to CLI for display

### Key Design Decisions

| Decision | Choice | Rationale |
|----------|--------|-----------|
| Storage structure | `dict[int, Task]` | O(1) lookup by ID, simple deletion |
| ID generation | Auto-increment counter | Simple, never reused, predictable |
| Task model | `@dataclass` | Clean, immutable ID, built-in `__eq__` |
| Input validation | Two layers | Format in CLI, business rules in service |
| Error handling | Custom exceptions | Clear error types, testable |

## Task Data Model

### Task Entity

```python
@dataclass
class Task:
    id: int           # Unique, auto-incremented, immutable
    title: str        # 1-200 characters, mutable
    completed: bool   # Default False, mutable
```

### Validation Rules

| Field | Constraint | Error |
|-------|------------|-------|
| id | Positive integer, unique | System-assigned, never user-provided |
| title | 1-200 chars, non-whitespace | "Task title cannot be empty" |
| title | Max 200 chars | Truncate with warning |
| completed | Boolean | Default False |

## Task Service Design

### Interface

```python
class TaskService:
    def add_task(title: str) -> Task
    def get_task(task_id: int) -> Task | None
    def get_all_tasks() -> list[Task]
    def update_task(task_id: int, title: str) -> Task
    def delete_task(task_id: int) -> bool
    def mark_complete(task_id: int) -> Task
    def mark_incomplete(task_id: int) -> Task
```

### Error Handling Strategy

| Error Case | Exception | Message |
|------------|-----------|---------|
| Task not found | `TaskNotFoundError` | "Task not found: ID {id}" |
| Empty title | `ValidationError` | "Task title cannot be empty" |
| Invalid ID format | `ValueError` | "Invalid ID format. Please enter a number." |
| Invalid menu option | N/A (handled in CLI) | "Invalid option. Please try again." |

## CLI Design

### Menu Structure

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

Select option: _
```

### Input Handling

- Menu selection: Single digit 1-7
- Task ID: Positive integer
- Task title: Non-empty string up to 200 chars
- Keyboard interrupt (Ctrl+C): Graceful exit

### Output Formatting

**Task List Display**:
```
Tasks:
[1] [ ] Buy groceries
[2] [X] Call dentist
[3] [ ] Write report
```

**Success Messages**:
- "Task added successfully (ID: 1)"
- "Task updated successfully"
- "Task deleted successfully"
- "Task marked as complete"
- "Task marked as incomplete"

**Error Messages**:
- "Task not found: ID 5"
- "Task title cannot be empty"
- "Invalid option. Please try again."
- "Invalid ID format. Please enter a number."

## Complexity Tracking

> No constitution violations requiring justification. Design follows minimal complexity principle.

| Aspect | Complexity Level | Justification |
|--------|-----------------|---------------|
| Storage | Minimal (dict) | Simplest O(1) access structure |
| Architecture | 3 layers | Minimum for separation of concerns |
| Dependencies | Zero external | Per Phase I constraints |
| Error handling | Custom exceptions | Cleaner than string checks |

## Risk Analysis

| Risk | Impact | Mitigation |
|------|--------|------------|
| ID overflow | Low | Python int has no practical limit |
| Memory exhaustion | Low | ~100 tasks practical session limit |
| Input encoding | Low | UTF-8 standard, Python handles |
| Ctrl+C interruption | Medium | KeyboardInterrupt handler added |

## Implementation Notes

### Python Best Practices Applied

- Type hints throughout for clarity
- Dataclasses for clean model definition
- Property decorators where appropriate
- Context managers if needed (not anticipated for Phase I)
- f-strings for output formatting

### Testing Strategy

- **Unit tests**: Task model validation, TaskService CRUD operations
- **Integration tests**: Full CLI flow simulation with mock input
- **Edge cases**: Empty lists, invalid IDs, boundary title lengths

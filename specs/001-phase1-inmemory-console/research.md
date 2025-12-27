# Research: Phase I – In-Memory Console Todo

**Feature**: 001-phase1-inmemory-console
**Date**: 2025-12-27
**Purpose**: Resolve technical unknowns and document best practices

## Research Questions Addressed

### 1. In-Memory Storage Structure

**Question**: What is the optimal data structure for in-memory task storage?

**Decision**: `dict[int, Task]` with integer keys

**Rationale**:
- O(1) lookup, insertion, and deletion by ID
- Python dicts maintain insertion order (3.7+)
- Simple iteration for listing all tasks
- No external dependencies

**Alternatives Considered**:
| Option | Pros | Cons | Rejected Because |
|--------|------|------|------------------|
| `list[Task]` | Simple, ordered | O(n) lookup by ID, complex deletion | Poor performance at scale |
| `OrderedDict` | Explicit ordering | Unnecessary in Python 3.7+ | Built-in dict is ordered |
| SQLite in-memory | SQL queries | External dependency, overkill | Violates Phase I constraints |

### 2. ID Generation Strategy

**Question**: How should unique task IDs be generated?

**Decision**: Auto-incrementing integer counter in TaskService

**Rationale**:
- Simple and predictable
- Never reuses IDs (even after deletion)
- No collision risk
- Easy to track "next ID" state

**Implementation**:
```python
class TaskService:
    def __init__(self):
        self._tasks: dict[int, Task] = {}
        self._next_id: int = 1

    def add_task(self, title: str) -> Task:
        task = Task(id=self._next_id, title=title, completed=False)
        self._tasks[self._next_id] = task
        self._next_id += 1
        return task
```

**Alternatives Considered**:
| Option | Pros | Cons | Rejected Because |
|--------|------|------|------------------|
| UUID | Globally unique | Long, not user-friendly | Overkill for console app |
| Timestamp-based | Unique per time | Complex, hard to type | Poor UX |
| Reuse deleted IDs | Lower numbers | Confusing, complex logic | User confusion risk |

### 3. Input Validation Approach

**Question**: Where should input validation occur?

**Decision**: Two-layer validation

**Rationale**:
- **CLI Layer**: Format validation (is it a number? is it non-empty?)
- **Service Layer**: Business rule validation (does task exist? title constraints?)

**Benefits**:
- Early rejection of malformed input
- Service layer remains UI-agnostic
- Clear error messages at appropriate level
- Testable at each layer

### 4. Error Handling Pattern

**Question**: How should errors be communicated?

**Decision**: Custom exception classes

**Rationale**:
- Type-safe error handling
- Clear semantics in code
- Easy to test
- Extensible for future phases

**Implementation**:
```python
class TodoError(Exception):
    """Base exception for todo application."""
    pass

class TaskNotFoundError(TodoError):
    """Raised when task ID does not exist."""
    def __init__(self, task_id: int):
        self.task_id = task_id
        super().__init__(f"Task not found: ID {task_id}")

class ValidationError(TodoError):
    """Raised when input validation fails."""
    pass
```

### 5. CLI Loop Pattern

**Question**: How should the main menu loop be structured?

**Decision**: While-true loop with explicit exit condition

**Rationale**:
- Clean, readable control flow
- Single exit point
- Easy to handle KeyboardInterrupt
- Natural for menu-driven applications

**Implementation Pattern**:
```python
def run():
    service = TaskService()
    menu = Menu(service)

    print("=== Todo Application ===\n")

    while True:
        try:
            menu.display()
            choice = menu.get_choice()

            if choice == MenuOption.EXIT:
                print("Goodbye!")
                break

            menu.execute(choice)

        except KeyboardInterrupt:
            print("\nGoodbye!")
            break
```

## Best Practices Applied

### Python 3.13+ Features Used

- **Type hints**: Full type annotations for all functions and classes
- **Dataclasses**: Clean model definition with `@dataclass`
- **f-strings**: Modern string formatting
- **Enum**: Type-safe menu options
- **match-case**: Pattern matching for menu dispatch (Python 3.10+)

### Code Organization

- **Single Responsibility**: Each module has one clear purpose
- **Dependency Injection**: Service passed to CLI, not created inside
- **Immutable IDs**: Task ID cannot be changed after creation
- **Defensive Copying**: `get_all_tasks()` returns copy, not reference

## Phase I Constraints Verified

| Constraint | Status | Verification |
|------------|--------|--------------|
| No external packages | ✅ | Only stdlib used |
| No file I/O | ✅ | No `open()`, no `pathlib` operations |
| No databases | ✅ | In-memory dict only |
| No web frameworks | ✅ | Console only |
| No network | ✅ | No socket/http usage |
| Python 3.13+ | ✅ | Using modern syntax features |

## Conclusion

All technical questions resolved. No external research required. Implementation can proceed with the patterns documented above.

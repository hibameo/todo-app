# Data Model: Phase I – In-Memory Console Todo

**Feature**: 001-phase1-inmemory-console
**Date**: 2025-12-27

## Entities

### Task

The core entity representing a single todo item.

```python
from dataclasses import dataclass

@dataclass
class Task:
    """
    Represents a single task in the todo list.

    Attributes:
        id: Unique identifier, auto-assigned, immutable after creation
        title: Task description, 1-200 characters
        completed: Completion status, defaults to False
    """
    id: int
    title: str
    completed: bool = False
```

### Entity Attributes

| Attribute | Type | Constraints | Default | Mutable |
|-----------|------|-------------|---------|---------|
| `id` | `int` | Positive, unique, auto-increment | N/A (required) | No |
| `title` | `str` | 1-200 chars, non-whitespace-only | N/A (required) | Yes |
| `completed` | `bool` | True/False | `False` | Yes |

### Validation Rules

| Rule | Field | Constraint | Error Message |
|------|-------|------------|---------------|
| VR-001 | title | Length >= 1 | "Task title cannot be empty" |
| VR-002 | title | Length <= 200 | (Truncate with warning) |
| VR-003 | title | Not whitespace-only | "Task title cannot be empty" |
| VR-004 | id | Positive integer | System-enforced |
| VR-005 | id | Unique within session | System-enforced |

## Storage Structure

### In-Memory Repository

```python
class TaskRepository:
    """
    In-memory storage for Task entities.

    Storage: dict[int, Task] - O(1) access by ID
    ID Generation: Auto-incrementing counter, never reused
    """
    _tasks: dict[int, Task]
    _next_id: int
```

### Storage Operations

| Operation | Method | Complexity | Description |
|-----------|--------|------------|-------------|
| Create | `add(task)` | O(1) | Insert new task |
| Read One | `get(id)` | O(1) | Retrieve by ID |
| Read All | `get_all()` | O(n) | List all tasks |
| Update | `update(task)` | O(1) | Replace existing task |
| Delete | `delete(id)` | O(1) | Remove by ID |
| Exists | `exists(id)` | O(1) | Check ID exists |

## State Transitions

### Task Lifecycle

```
                    ┌─────────────────┐
                    │     Created     │
                    │ (completed=False)│
                    └────────┬────────┘
                             │
              ┌──────────────┼──────────────┐
              │              │              │
              ▼              ▼              ▼
        ┌──────────┐  ┌──────────┐  ┌──────────┐
        │  Update  │  │ Complete │  │  Delete  │
        │  Title   │  │          │  │          │
        └────┬─────┘  └────┬─────┘  └────┬─────┘
             │              │              │
             │              ▼              │
             │       ┌──────────┐          │
             │       │Completed │          │
             │       │(completed│          │
             │       │  =True)  │          │
             │       └────┬─────┘          │
             │              │              │
             │              ▼              │
             │       ┌──────────┐          │
             │       │Incomplete│◄─────────┤
             │       │(completed│          │
             │       │ =False)  │          │
             │       └──────────┘          │
             │                             │
             └─────────────────────────────┘
                             │
                             ▼
                    ┌─────────────────┐
                    │     Deleted     │
                    │  (removed from  │
                    │    storage)     │
                    └─────────────────┘
```

### Valid State Transitions

| From State | To State | Trigger | Reversible |
|------------|----------|---------|------------|
| Created | Updated | Update title | Yes |
| Incomplete | Complete | Mark complete | Yes |
| Complete | Incomplete | Mark incomplete | Yes |
| Any | Deleted | Delete task | No |

## Data Integrity Rules

### Invariants

1. **ID Uniqueness**: No two tasks may have the same ID within a session
2. **ID Immutability**: Task ID cannot be changed after creation
3. **ID Non-reuse**: Deleted task IDs are never reassigned
4. **Title Non-empty**: Task must always have a non-empty title
5. **Completion Boolean**: Completed field is always True or False

### Constraints Enforcement

| Constraint | Enforced By | When |
|------------|-------------|------|
| ID uniqueness | TaskService | On creation |
| ID immutability | Task dataclass | Always (no setter) |
| Title validation | TaskService | On create/update |
| Type safety | Python type hints | Runtime (optional) |

## Sample Data

### Example Tasks

```python
# Task 1: New incomplete task
Task(id=1, title="Buy groceries", completed=False)

# Task 2: Completed task
Task(id=2, title="Call dentist", completed=True)

# Task 3: Updated task
Task(id=3, title="Write quarterly report", completed=False)
# (originally: "Write report")
```

### Example Storage State

```python
_tasks = {
    1: Task(id=1, title="Buy groceries", completed=False),
    2: Task(id=2, title="Call dentist", completed=True),
    3: Task(id=3, title="Write quarterly report", completed=False),
}
_next_id = 4
```

## Future Considerations (Not for Phase I)

The following are documented for awareness but MUST NOT be implemented in Phase I:

- **Persistence**: Phase II will add file storage
- **Relationships**: Future phases may add categories, projects
- **Timestamps**: Future phases may add created_at, updated_at
- **Priority**: Future phases may add priority field
- **Due dates**: Future phases may add due_date field

These are explicitly out of scope per Phase I specification and constitution.

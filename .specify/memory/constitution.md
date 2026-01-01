<!-- SYNC IMPACT REPORT:
Version change: N/A -> 1.0.0
List of modified principles: N/A (new constitution)
Added sections: All sections (new constitution created)
Removed sections: N/A
Templates requiring updates:
- .specify/templates/plan-template.md ✅ updated
- .specify/templates/spec-template.md ✅ updated
- .specify/templates/tasks-template.md ✅ updated
- .specify/templates/commands/*.md ⚠ pending
- README.md ⚠ pending
Follow-up TODOs: None
-->

# In-Memory Todo Console Application Constitution

## Core Principles

### I. Spec-Driven Development Only
All development must follow approved specifications; no manual coding by humans without corresponding spec approval. Code changes require prior specification and explicit approval before implementation.

### II. Deterministic and Minimal Console Behavior
Console application behavior must be predictable and consistent; minimal output formatting with clear, human-readable interface. Every user interaction must have deterministic outcomes.

### III. Simplicity Over Abstraction
Prioritize simple, straightforward implementations over complex abstractions; maintain basic level project approach suitable for beginner-to-intermediate Python developers.

### IV. Clear Separation of Concerns
Strict separation between data management, business logic, and user interface/CLI components; each layer must have distinct responsibilities without cross-contamination.

### V. Readability and Maintainability
Code must prioritize readability and maintainability; follow Python best practices with clear function names, proper docstrings, and PEP8 compliance for beginner-to-intermediate developers.

### VI. In-Memory Storage Only
Task data must remain strictly in-memory with no external persistence; use Python lists and dictionaries only, no files or databases allowed.

## Technical Standards

### Language and Environment Requirements
- Language: Python 3.13+ required
- Environment: UV package manager required
- No external persistence or third-party task libraries
- Console (CLI) interface only, no GUI components

### Code Structure Requirements
- /src contains all executable Python code
- No logic inside main execution block except orchestration
- Task operations (add, update, delete, mark complete) must be isolated in dedicated functions or classes
- Each function must have a single responsibility
- All features must map directly to an approved specification

### Documentation Standards
- README.md must include setup and run instructions
- CLAUDE.md must define how Claude Code should implement and modify code
- specs/ folder must contain full history of spec iterations
- Every function must have appropriate docstrings

## Development Workflow

### Implementation Requirements
- Every function must have a single responsibility
- Console output must be human-readable and consistent
- Each task must have: unique ID, title, description, status
- Application must support Add, View, Update, Delete, Mark Complete operations
- Application must run without errors on Python 3.13+

### Quality Assurance
- All changes must match approved specification exactly
- Follow Python best practices (PEP8 naming, clear function names, docstrings)
- Behavior must match approved specification exactly
- Code must be testable and maintainable

## Governance

All development must comply with these constitutional principles. Changes to this constitution require explicit approval and documentation of rationale. All code reviews must verify compliance with these principles before approval. Any deviation from these principles must be justified and approved through the specification process.

**Version**: 1.0.0 | **Ratified**: 2025-12-29 | **Last Amended**: 2025-12-29
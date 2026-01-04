<!-- 
Sync Impact Report:
- Version change: N/A (initial version) → 1.0.0
- Modified principles: N/A (new document)
- Added sections: All sections (new document)
- Removed sections: N/A
- Templates requiring updates: 
  - .specify/templates/plan-template.md ✅ updated
  - .specify/templates/spec-template.md ✅ updated  
  - .specify/templates/tasks-template.md ✅ updated
  - .specify/templates/commands/*.md ✅ reviewed
- Follow-up TODOs: None
-->
# Todo CLI Constitution

## Core Principles

### I. Specification-Driven Development
All features must be explicitly specified before implementation. No assumptions beyond the spec. Each feature must be independently specifiable and testable. Follow spec-driven development at all times.

### II. CLI Interface
Command-Line Interface only; Text in/out protocol: stdin/args → stdout, errors → stderr. Support human-readable formats. No GUI or web interface in Phase I.

### III. Test-First (NON-NEGOTIABLE)
TDD mandatory: Tests written → User approved → Tests fail → Then implement; Red-Green-Refactor cycle strictly enforced. Every function must have corresponding tests.

### IV. In-Memory Storage
Storage: In-memory only (no files, no databases). No persistence to disk in Phase I. All data exists only during application runtime.

### V. Python Standard Library
Use Python 3.13+ standard library only. No external dependencies or frameworks. Prefer clarity, simplicity, and maintainability over cleverness.

### VI. Clean Architecture
Separate concerns clearly: Models (Data structures only), Services (Business logic), CLI (User interaction). Functions should do one thing only. No global mutable state except controlled in-memory task list.

## Additional Constraints

Technology stack requirements:
- Language: Python 3.13+
- Storage: In-memory only
- Interface: Command-Line Interface (CLI)
- Frameworks: None (standard library only)
- Package Manager: UV

Feature Scope (Phase I Only):
- Add Task
- View Task List
- Update Task
- Delete Task
- Mark Task as Complete / Incomplete

Forbidden Actions:
- No assumptions beyond the spec
- No hard-coded demo data
- No additional features or optimizations not requested
- No persistence, authentication, networking, or AI features

## Development Workflow

All code must be directly traceable to a written specification. Handle invalid input gracefully (e.g., non-existent task IDs). Never crash the application on user error. Add docstrings where intent is not obvious. Use meaningful variable and function names.

## Governance

Constitution supersedes all other practices. All PRs/reviews must verify compliance. Complexity must be justified. This constitution governs all development decisions for the Todo CLI application. Amendments require documentation, approval, and migration plan.

**Version**: 1.0.0 | **Ratified**: 2026-01-04 | **Last Amended**: 2026-01-04
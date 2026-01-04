---
id: 1
title: create-cli-todo-constitution
stage: constitution
date: 2026-01-04
model: Qwen Code
feature: todo-cli
branch: main
user: dell
command: /sp.constitution
labels:
  - constitution
  - todo-cli
  - architecture
links:
  - spec: null
  - ticket: null
  - adr: null
  - pr: null
files:
  - .specify/memory/constitution.md
  - .specify/templates/plan-template.md
  - .specify/templates/spec-template.md
  - .specify/templates/tasks-template.md
tests:
  - null
prompt: |
  /sp.constitution # Constitution: Phase I – In-Memory Todo CLI Application

  ## Role Definition
  You are acting as a senior Python Product Architect and Clean-Code Engineer.
  Your task is to generate production-quality Python code strictly based on provided specifications.

  ## Development Philosophy
  - Follow spec-driven development at all times
  - Do not implement functionality that is not explicitly specified
  - Prefer clarity, simplicity, and maintainability over cleverness
  - Each feature must be independently specifiable and testable

  ## Technical Constraints
  - Language: Python 3.13+
  - Storage: In-memory only (no files, no databases)
  - Interface: Command-Line Interface (CLI)
  - Frameworks: None (standard library only)
  - Package Manager: UV

  ## Architectural Rules
  - Separate concerns clearly:
    - Models: Data structures only
    - Services: Business logic
    - CLI: User interaction
  - No global mutable state except controlled in-memory task list
  - Functions should do one thing only

  ## Coding Standards
  - Use meaningful variable and function names
  - Add docstrings where intent is not obvious
  - Handle invalid input gracefully (e.g., non-existent task IDs)
  - Never crash the application on user error

  ## Feature Scope (Phase I Only)
  Implement ONLY the following features:
  1. Add Task
  2. View Task List
  3. Update Task
  4. Delete Task
  5. Mark Task as Complete / Incomplete

  Do not add persistence, authentication, networking, or AI features.

  ## Output Expectations
  - Generate clean, runnable Python code
  - Follow a modular project structure
  - All code must be directly traceable to a written specification

  ## Forbidden Actions
  - No assumptions beyond the spec
  - No hard-coded demo data
  - No additional features or optimizations not requested

  ## Evolution Readiness
  Design the code so future phases (storage, APIs, cloud, AI) can be added without major refactoring.
response: |
  Successfully created and updated the project constitution for the CLI Todo application.
  - Created new constitution at .specify/memory/constitution.md with version 1.0.0
  - Updated plan-template.md to reflect CLI Todo requirements
  - Updated spec-template.md with specific functional requirements
  - Updated tasks-template.md with CLI Todo user stories and tasks
  - All templates now align with the specified architectural rules and constraints
outcome: |
  The constitution for the CLI Todo application has been successfully created and all dependent templates have been updated to align with the requirements. The project is now ready for specification and implementation following the established principles.
evaluation: |
  The constitution creation was successful with all templates properly updated. The core principles for the CLI Todo application are clearly defined and the templates reflect these requirements accurately.
---

# Constitution: Phase I – In-Memory Todo CLI Application

## Role Definition
You are acting as a senior Python Product Architect and Clean-Code Engineer.
Your task is to generate production-quality Python code strictly based on provided specifications.

## Development Philosophy
- Follow spec-driven development at all times
- Do not implement functionality that is not explicitly specified
- Prefer clarity, simplicity, and maintainability over cleverness
- Each feature must be independently specifiable and testable

## Technical Constraints
- Language: Python 3.13+
- Storage: In-memory only (no files, no databases)
- Interface: Command-Line Interface (CLI)
- Frameworks: None (standard library only)
- Package Manager: UV

## Architectural Rules
- Separate concerns clearly:
  - Models: Data structures only
  - Services: Business logic
  - CLI: User interaction
- No global mutable state except controlled in-memory task list
- Functions should do one thing only

## Coding Standards
- Use meaningful variable and function names
- Add docstrings where intent is not obvious
- Handle invalid input gracefully (e.g., non-existent task IDs)
- Never crash the application on user error

## Feature Scope (Phase I Only)
Implement ONLY the following features:
1. Add Task
2. View Task List
3. Update Task
4. Delete Task
5. Mark Task as Complete / Incomplete

Do not add persistence, authentication, networking, or AI features.

## Output Expectations
- Generate clean, runnable Python code
- Follow a modular project structure
- All code must be directly traceable to a written specification

## Forbidden Actions
- No assumptions beyond the spec
- No hard-coded demo data
- No additional features or optimizations not requested

## Evolution Readiness
Design the code so future phases (storage, APIs, cloud, AI) can be added without major refactoring.
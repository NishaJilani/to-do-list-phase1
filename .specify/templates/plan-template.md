# Implementation Plan: [FEATURE]

**Branch**: `[###-feature-name]` | **Date**: [DATE] | **Spec**: [link]
**Input**: Feature specification from `/specs/[###-feature-name]/spec.md`

**Note**: This template is filled in by the `/sp.plan` command. See `.specify/templates/commands/plan.md` for the execution workflow.

## Summary

[Extract from feature spec: primary requirement + technical approach from research]

## Technical Context

<!--
  ACTION REQUIRED: Replace the content in this section with the technical details
  for the project. The structure here is presented in advisory capacity to guide
  the iteration process.
-->

**Language/Version**: Python 3.13+ (as specified in constitution)
**Primary Dependencies**: Python standard library only (as specified in constitution)
**Storage**: In-memory only (as specified in constitution)
**Testing**: pytest or unittest (Python standard testing framework)
**Target Platform**: Cross-platform CLI application
**Project Type**: Single project CLI application (as specified in constitution)
**Performance Goals**: Fast CLI response times, minimal memory usage
**Constraints**: No external dependencies, CLI-only interface, in-memory storage
**Scale/Scope**: Single-user, local application

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

[Gates determined based on constitution file]

## Project Structure

### Documentation (this feature)

```text
specs/[###-feature]/
├── plan.md              # This file (/sp.plan command output)
├── research.md          # Phase 0 output (/sp.plan command)
├── data-model.md        # Phase 1 output (/sp.plan command)
├── quickstart.md        # Phase 1 output (/sp.plan command)
├── contracts/           # Phase 1 output (/sp.plan command)
└── tasks.md             # Phase 2 output (/sp.tasks command - NOT created by /sp.plan)
```

### Source Code (repository root)
<!--
  ACTION REQUIRED: Replace the placeholder tree below with the concrete layout
  for this feature. Delete unused options and expand the chosen structure with
  real paths (e.g., apps/admin, packages/something). The delivered plan must
  not include Option labels.
-->

```text
# Option 1: CLI Todo Application (DEFAULT)
src/
├── models/
│   ├── __init__.py
│   └── task.py          # Task data model
├── services/
│   ├── __init__.py
│   └── task_service.py  # Business logic for task operations
├── cli/
│   ├── __init__.py
│   └── main.py          # CLI entry point and command handlers
└── lib/
    └── __init__.py

tests/
├── __init__.py
├── unit/
│   ├── __init__.py
│   ├── test_models/
│   │   ├── __init__.py
│   │   └── test_task.py
│   └── test_services/
│       ├── __init__.py
│       └── test_task_service.py
└── integration/
    ├── __init__.py
    └── test_cli.py      # Integration tests for CLI commands
```

**Structure Decision**: [Document the selected structure and reference the real
directories captured above]

## Complexity Tracking

> **Fill ONLY if Constitution Check has violations that must be justified**

| Violation | Why Needed | Simpler Alternative Rejected Because |
|-----------|------------|-------------------------------------|
| [e.g., 4th project] | [current need] | [why 3 projects insufficient] |
| [e.g., Repository pattern] | [specific problem] | [why direct DB access insufficient] |

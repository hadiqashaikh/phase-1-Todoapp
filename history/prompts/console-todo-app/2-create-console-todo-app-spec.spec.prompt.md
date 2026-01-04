---
id: 2
title: Create Console Todo App Spec
stage: spec
date: 2026-01-03
surface: agent
model: claude-sonnet-4-0250929
feature: console-todo-app
branch: 1-console-todo-app
user: Admin
command: /sp.specify
labels: ["spec", "todo", "console", "python"]
links:
  spec: specs/1-console-todo-app/spec.md
  ticket: null
  adr: null
  pr: null
files:
 - specs/1-console-todo-app/spec.md
 - specs/1-console-todo-app/checklists/requirements.md
tests:
 - none
---

## Prompt

```
Phase I – In-Memory Python Console Todo App



Target audience:

Beginner Python developers and reviewers of agentic development workflows.



Focus:

Build a basic command-line Todo app in Python that stores tasks in memory

and is implemented entirely via an agentic dev process.



Success criteria:

\- Supports Add, View, Update, Delete, and Mark Complete

\- Runs without errors from start to exit

\- Uses in-memory data structures only

\- Clean, readable Python code with proper project structure

\- No manual coding; all code generated via Claude Code



Constraints:

\- Python 3.13+

\- Console-based (CLI)

\- In-memory storage only

\- No files, databases, or external services

\- Minimal or no third-party libraries

\- Package manager: UV



Not building:

\- File persistence

\- GUI or web interface

\- APIs or frameworks

\- AI features

\- Testing, Docker, or cloud deployment
```

## Response snapshot

Created a comprehensive specification for the Console Todo Application feature. The specification includes:

1. User Scenarios & Testing section with three prioritized user stories:
   - User Story 1 (P1): Add and View Todo Tasks
   - User Story 2 (P2): Update and Complete Tasks
   - User Story 3 (P3): Delete Tasks
   - Edge cases identified

2. Requirements section with 10 functional requirements covering:
   - Adding, viewing, updating, deleting, and marking tasks as complete
   - In-memory storage requirement
   - Command-line interface requirement
   - Input validation and error handling
   - Help menu functionality

3. Success Criteria with 5 measurable outcomes:
   - Successful completion of all basic todo operations
   - Error-free application runtime
   - Usability within 3 minutes of starting
   - Full command-line interface availability
   - Data integrity during session

4. Quality checklist created and validated all requirements

The specification follows the template structure and focuses on user value without implementation details, making it suitable for the planning phase.

## Outcome

- ✅ Impact: Created complete feature specification for the console todo application
- 🧪 Tests: none
- 📁 Files: Created spec.md and requirements checklist in specs/1-console-todo-app/
- 🔁 Next prompts: Ready to proceed with planning phase using /sp.plan
- 🧠 Reflection: The specification successfully captures the core requirements while maintaining focus on user value and avoiding implementation details

## Evaluation notes (flywheel)

- Failure modes observed: none
- Graders run and results (PASS/FAIL): N/A
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): Begin planning phase with /sp.plan
# PHASE 1 — SHAN PROJECT FOUNDATION

Initialize the SHAN desktop application.

Read SHAN_MASTER_PROMPT.md and PROJECT_PROGRESS.md first.

## Technology stack
- Tauri 2
- React
- TypeScript
- Vite
- Python
- FastAPI
- SQLite
- SQLAlchemy

## Tasks
1. Inspect the development environment.
2. Check Node.js, Python, Rust, and required tools.
3. Initialize the Tauri desktop application.
4. Configure React, TypeScript, and Vite.
5. Initialize the FastAPI backend.
6. Establish frontend-to-backend communication.
7. Configure development scripts.
8. Create .env.example and .gitignore.
9. Create README.md and PROJECT_PROGRESS.md.

## Suggested structure

SHAN/
- desktop/
  - src/
    - components/
    - pages/
    - layouts/
    - hooks/
    - services/
    - types/
  - src-tauri/
- backend/
  - api/
  - agents/
  - orchestrator/
  - providers/
  - workflows/
  - memory/
  - tools/
  - database/
  - core/
- tests/
  - frontend/
  - backend/
- docs/
- scripts/
- SHAN_MASTER_PROMPT.md
- PROJECT_PROGRESS.md
- README.md
- .env.example
- .gitignore

Adjust the structure if technically necessary.

## Requirements
- Desktop shell launches.
- React interface renders.
- FastAPI backend starts.
- Frontend communicates with backend.
- Health-check endpoint works.
- No AI agents yet.

Test the frontend, backend, and desktop startup.

Update PROJECT_PROGRESS.md.

Stop after Phase 1.
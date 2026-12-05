# SHAN
### Multi-Agent AI Desktop Workspace

SHAN is a Windows desktop application designed to let multiple specialized AI agents collaborate on complex tasks through one unified workspace.

Instead of relying on a single AI assistant, SHAN uses a central Manager Agent to understand requests, delegate tasks, coordinate specialized agents, and combine their results.

The application uses FreeLLMAPI as its AI provider and supports sequential and parallel agent execution.

---

## Project Goals

- Coordinate multiple specialized AI agents.
- Automate task delegation and execution.
- Support sequential and parallel workflows.
- Monitor agent activities in real time.
- Maintain conversation history and persistent memory.
- Extend functionality through MCP tools.
- Provide a modern desktop workspace.

---

## Initial AI Agents

| Agent | Responsibility |
|---|---|
| Manager | Coordinates agents and manages workflows. |
| Researcher | Gathers information and performs research. |
| Coder | Writes and modifies code. |
| Debugger | Identifies and investigates errors. |
| Designer | Handles UI/UX and design systems. |
| Tester | Tests functionality and verifies results. |
| Reviewer | Reviews quality and requirement compliance. |
| Writer | Creates documentation and written content. |

---

## Execution Modes

### Sequential Execution

Agents complete tasks one after another. Results from previous agents can be passed to the next agent.

### Parallel Execution

Independent agents work on different tasks simultaneously. The Manager combines their results when the required tasks are complete.

---

## Technology Stack

| Component | Technology |
|---|---|
| Desktop Framework | Tauri 2 |
| Frontend | React, TypeScript, Vite |
| Backend | Python, FastAPI |
| Database | SQLite |
| ORM | SQLAlchemy |
| Communication | WebSockets |
| AI Provider | FreeLLMAPI |
| Testing | Pytest and frontend testing tools |

The final implementation will be adjusted only when necessary based on verified technical requirements.

---

## Project Structure

```text
SHAN/
│
├── backend/
├── design/
│   └── references/
├── desktop/
├── docs/
│
├── prompts/
│   ├── 00_MCP_SETUP.md
│   ├── 01_PROJECT_FOUNDATION.md
│   ├── 02_FREELLMAPI.md
│   ├── 03_AGENT_SYSTEM.md
│   ├── 04_ORCHESTRATOR.md
│   ├── 05_EXECUTION_ENGINE.md
│   ├── 06_MEMORY_DATABASE.md
│   ├── 07_DESKTOP_UI.md
│   ├── 08_MCP_INTEGRATION.md
│   ├── 09_TESTING.md
│   └── 10_WINDOWS_PACKAGING.md
│
├── scripts/
├── tests/
│
├── SHAN_MASTER_PROMPT.md
├── PROJECT_PROGRESS.md
├── README.md
├── .env.example
└── .gitignore
```

---

## Development Roadmap

| Phase | Description |
|---|---|
| 0 | Claude Code MCP Development Setup |
| 1 | Project Foundation |
| 2 | FreeLLMAPI Integration |
| 3 | Eight-Agent System |
| 4 | Manager and Orchestrator |
| 5 | Sequential and Parallel Execution |
| 6 | Database and Memory |
| 7 | Desktop UI |
| 8 | Internal MCP and Tool Integration |
| 9 | Testing and Optimization |
| 10 | Windows Packaging |

Development follows a phase-by-phase process. Each phase must be implemented, tested, documented, and approved before moving to the next phase.

---

## Development Environment

### Requirements

- Windows 10 or later
- Python version compatible with the selected FastAPI dependencies
- Node.js LTS
- Rust toolchain
- Tauri 2 prerequisites
- Claude Code
- FreeLLMAPI account and API credentials

Exact version requirements will be documented during project setup.

### Development Setup

The project is currently in the preparation stage.

Installation and startup instructions will be added after Phase 1 establishes the actual application structure and scripts.

---

## AI Provider

SHAN uses FreeLLMAPI for AI requests.

The application will verify the provider's actual API documentation, supported models, authentication, and available features before integration.

API credentials must remain secure and must never be exposed in frontend code or committed to Git.

---

## Design

SHAN will have:

- A modern desktop-first interface.
- Light and dark themes.
- A centralized AI chat workspace.
- Agent management.
- Workflow and task monitoring.
- Execution history.
- Memory management.
- Model and MCP settings.

Design references will be stored in `design/references/`.

---

## Project Documentation

| File | Purpose |
|---|---|
| `SHAN_MASTER_PROMPT.md` | Main development instructions. |
| `PROJECT_PROGRESS.md` | Development status and phase tracking. |
| `prompts/` | Individual implementation prompts. |
| `docs/` | Technical and setup documentation. |

---

## Current Status

**Project Stage:** Preparation

**Current Phase:** Phase 0 — Claude Code MCP Development Setup

Application implementation has not started.

See `PROJECT_PROGRESS.md` for the latest development status.

---

## Development Principles

- Build incrementally.
- Prioritize working functionality.
- Keep the architecture maintainable.
- Minimize unnecessary dependencies.
- Protect API credentials.
- Test before marking features complete.
- Document meaningful changes.
- Require approval before moving between phases.

---

## Project Name

**SHAN — Multi-Agent AI Desktop Workspace**

A unified workspace where specialized AI agents collaborate to complete tasks.
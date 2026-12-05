# PHASE 3 — SHAN EIGHT-AGENT SYSTEM

Implement SHAN's eight specialized AI agents.

Read SHAN_MASTER_PROMPT.md and PROJECT_PROGRESS.md.

## Initial agents

1. Manager — plans, delegates, and combines results.
2. Researcher — gathers and analyzes information.
3. Coder — writes and modifies code.
4. Debugger — investigates and fixes errors.
5. Designer — handles UI/UX and design systems.
6. Tester — runs tests and verifies functionality.
7. Reviewer — checks quality and requirements.
8. Writer — creates documentation and reports.

## Each agent must have
- Unique ID.
- Name.
- Description.
- System prompt.
- Model configuration.
- Temperature setting if supported.
- Tool permissions.
- Execution status.
- Structured response format.
- Error handling.

## Suggested model preferences

- Manager: auto:smart
- Researcher: auto:fast
- Coder: auto:smart
- Debugger: auto:smart
- Designer: auto:smart
- Tester: auto:fast
- Reviewer: auto:smart
- Writer: auto:fast

Treat these as preferences, not guaranteed model profiles. Verify actual availability through FreeLLMAPI.

## Requirements
- Each agent can be invoked individually.
- Each agent can receive a task.
- Each agent returns a structured result.
- Agent configurations are editable.
- Agent prompts are stored separately.

Do not implement full orchestration yet.

Test all eight agents individually.

Update PROJECT_PROGRESS.md.

Stop after Phase 3.
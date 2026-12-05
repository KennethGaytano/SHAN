# PHASE 9 — SHAN FULL APPLICATION TESTING

Perform comprehensive testing of SHAN.

Read SHAN_MASTER_PROMPT.md and PROJECT_PROGRESS.md.

Do not add major features during this phase.

## Backend testing
- API endpoints.
- FreeLLMAPI integration.
- Eight agents.
- Manager delegation.
- Sequential execution.
- Parallel execution.
- Task dependencies.
- Memory persistence.
- Database operations.
- WebSocket updates.
- MCP connections.
- Agent permissions.
- Cancellation.
- Failure recovery.

## Frontend testing
- Dashboard.
- Chat.
- Agent management.
- Workflow interface.
- Task monitoring.
- Memory management.
- Model settings.
- MCP settings.
- Theme switching.
- Navigation.

Use Playwright for UI testing.

## Integration testing

Verify the complete flow:

User request → Manager → Task planning → Agent delegation → Execution → Result aggregation → Final response.

Verify that data persists after restarting SHAN.

## Performance

Check:
- Startup time.
- Memory consumption.
- CPU usage.
- API concurrency.
- WebSocket stability.
- UI responsiveness.

Optimize for an 8GB RAM Windows machine.

Fix reproducible bugs.

Create docs/TEST_REPORT.md.

Update PROJECT_PROGRESS.md.

Stop after Phase 9.
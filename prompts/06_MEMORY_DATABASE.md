# PHASE 6 — SHAN MEMORY AND DATABASE

Implement persistent storage.

Read SHAN_MASTER_PROMPT.md and PROJECT_PROGRESS.md.

Use SQLite and SQLAlchemy.

## Database models

Create models for:
- Conversations.
- Messages.
- Tasks.
- Task executions.
- Agent configurations.
- Agent results.
- Workflow definitions.
- Model configurations.
- Memory entries.
- MCP server configurations.

## Memory system

Separate conversation history from long-term memory.

Conversation history:
- Stores messages.
- Stores previous interactions.
- Supports conversation retrieval.

Long-term memory:
- Stores useful information for future tasks.
- Supports memory creation.
- Supports retrieval and search.
- Supports editing and deletion.

Start with searchable SQLite-based memory.

Do not introduce a vector database without a clear technical reason.

## Requirements
- Persist data after application restart.
- Use safe database schema updates.
- Handle database errors.
- Never store API keys as ordinary text.
- Do not save sensitive information without a valid reason and user consent.

Test persistence, retrieval, updates, deletion, and recovery.

Create docs/DATABASE_AND_MEMORY.md.

Update PROJECT_PROGRESS.md.

Stop after Phase 6.
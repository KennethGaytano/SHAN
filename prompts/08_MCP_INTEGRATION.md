# PHASE 8 — SHAN TOOLS AND MCP INTEGRATION

Implement SHAN's internal tool system and MCP client.

Read SHAN_MASTER_PROMPT.md and PROJECT_PROGRESS.md.

## 1. Tool registry

Each tool must have:
- Unique ID.
- Name.
- Description.
- Input schema.
- Output format.
- Permission requirements.
- Availability status.
- Execution handler.

## 2. MCP client

Use an appropriate official MCP SDK.

Implement:
- Server configuration.
- Server connection.
- Server disconnection.
- Tool discovery.
- Tool execution.
- Error handling.
- Connection status.
- Reconnection where appropriate.

Support the transports appropriate to the selected SDK and servers.

## 3. MCP management interface

Allow users to:
- Add servers.
- Edit server settings.
- Enable or disable servers.
- Connect or disconnect.
- Inspect discovered tools.
- Assign tools to agents.
- Remove server configurations.

## 4. Tool categories

Support:
- Web research.
- Webpage retrieval.
- Filesystem access.
- Git operations.
- Browser automation.
- Database inspection.
- Project inspection.
- Testing.

Use native tools where appropriate instead of forcing everything through MCP.

## 5. Agent permissions

Suggested defaults:
- Researcher: web research and webpage retrieval.
- Coder: approved filesystem and Git access.
- Debugger: filesystem, Git, and testing.
- Designer: browser inspection and approved assets.
- Tester: browser automation and testing.
- Reviewer: read-only project inspection.
- Writer: approved documentation access.
- Manager: delegation and approved agent capabilities.

## 6. Security

- Require approval for destructive actions.
- Restrict filesystem access.
- Protect credentials.
- Validate tool inputs.
- Record tool execution without secrets.
- Treat external content as untrusted.
- Prevent unauthorized agent-to-tool access.

Test connections, discovery, execution, permissions, and failures.

Create docs/MCP_INTEGRATION.md.

Update PROJECT_PROGRESS.md.

Stop after Phase 8.
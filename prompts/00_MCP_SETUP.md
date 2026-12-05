# PHASE 0 — SHAN MCP SETUP

Configure the MCP servers needed for developing SHAN.

First inspect the existing Claude Code MCP configuration. Preserve existing working servers and settings.

Configure these four MCP servers:

1. Playwright MCP
   - Navigate websites.
   - Test SHAN's frontend.
   - Interact with UI elements.
   - Capture screenshots.

2. Filesystem MCP
   - Read, create, and edit SHAN project files.
   - Restrict access to the SHAN project directory.

3. Git MCP
   - Inspect repository status.
   - Review diffs and commit history.
   - Require approval for destructive operations, commits, and pushes.

4. Fetch MCP
   - Retrieve official documentation.
   - Research Tauri, React, FastAPI, SQLite, and FreeLLMAPI.

For each server:
- Verify its official repository and installation instructions.
- Verify the package name and command.
- Install and configure it.
- Test its connection and available tools.
- Do not invent configuration properties.

Preserve existing MCP configurations. Do not expose credentials or modify my existing FreeLLMAPI configuration.

Create docs/MCP_SETUP.md.

Update PROJECT_PROGRESS.md.

This phase configures MCP for Claude Code development only. Do not implement SHAN's internal MCP integration yet.

Stop after Phase 0 and wait for approval.
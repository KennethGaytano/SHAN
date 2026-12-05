# MCP Setup for SHAN Development

This document records the MCP (Model Context Protocol) server configuration for developing SHAN with Claude Code.

## Configured MCP Servers

### 1. Playwright MCP
- **Package**: `@playwright/mcp@latest`
- **Purpose**: Browser automation for frontend testing
- **Capabilities**:
  - Navigate websites
  - Test SHAN's frontend
  - Interact with UI elements
  - Capture screenshots
- **Command**: `npx -y @playwright/mcp@latest`

### 2. Filesystem MCP
- **Package**: `@modelcontextprotocol/server-filesystem@latest`
- **Purpose**: Read, create, and edit SHAN project files
- **Scope**: Restricted to SHAN project directory
- **Command**: `npx -y @modelcontextprotocol/server-filesystem@latest "C:\Users\kenne\OneDrive\Documents\BORING_PROJECTS\SHAN\SHAN"`

### 3. Git MCP
- **Package**: `@modelcontextprotocol/server-git@latest`
- **Purpose**: Repository operations
- **Capabilities**:
  - Inspect repository status
  - Review diffs and commit history
  - Requires approval for destructive operations, commits, and pushes
- **Command**: `npx -y @modelcontextprotocol/server-git@latest "C:\Users\kenne\OneDrive\Documents\BORING_PROJECTS\SHAN\SHAN"`

### 4. Fetch MCP
- **Package**: `@modelcontextprotocol/server-fetch@latest`
- **Purpose**: Retrieve official documentation
- **Use Cases**: Research Tauri, React, FastAPI, SQLite, FreeLLMAPI
- **Command**: `npx -y @modelcontextprotocol/server-fetch@latest`

## Configuration Location

The MCP configuration is stored in `~/.claude/mcp.json`:

```json
{
  "mcpServers": {
    "playwright": {
      "command": "npx",
      "args": ["-y", "@playwright/mcp@latest"]
    },
    "filesystem": {
      "command": "npx",
      "args": [
        "-y",
        "@modelcontextprotocol/server-filesystem@latest",
        "C:\\Users\\kenne\\OneDrive\\Documents\\BORING_PROJECTS\\SHAN\\SHAN"
      ]
    },
    "git": {
      "command": "npx",
      "args": [
        "-y",
        "@modelcontextprotocol/server-git@latest",
        "C:\\Users\\kenne\\OneDrive\\Documents\\BORING_PROJECTS\\SHAN\\SHAN"
      ]
    },
    "fetch": {
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-fetch@latest"]
    }
  }
}
```

## Verification

To verify MCP servers are working:

1. Restart Claude Code
2. Check that the four servers appear in the MCP status
3. Test each server's tools are available

## Notes

- All servers use `npx -y` to run the latest versions without global installation
- Filesystem and Git servers are scoped to the SHAN project directory only
- Existing FreeLLMAPI configuration in `~/.claude/settings.json` is preserved
- This configures MCP for **Claude Code development only** — SHAN's internal MCP integration (Phase 8) is separate
# PHASE 7 — SHAN DESKTOP INTERFACE

Build SHAN's complete desktop interface.

Read SHAN_MASTER_PROMPT.md and PROJECT_PROGRESS.md.

Inspect the visual references in:

design/references/

Create docs/DESIGN_SYSTEM.md before implementing the full UI.

## Design direction

Create a modern AI workspace with:
- Clean layouts.
- Modern typography.
- Consistent spacing.
- Clear visual hierarchy.
- Light and dark themes.
- Lightweight interactions.
- Desktop-focused navigation.

Use reference images as inspiration, not as assets to copy.

## Main screens

### 1. Dashboard
- Recent activity.
- Active tasks.
- Agent status.
- Recent conversations.
- Quick task creation.

### 2. Chat
- Main conversation.
- User input.
- Manager responses.
- Agent activity indicators.
- Task plan visibility.
- Streaming responses if supported.

### 3. Agents
- Eight agent profiles.
- Descriptions.
- Status.
- Model settings.
- Prompt editing.
- Permissions.

### 4. Workflows
- Sequential workflows.
- Parallel workflows.
- Task dependencies.
- Execution visualization.
- Workflow history.

### 5. Tasks
- Pending tasks.
- Running tasks.
- Completed tasks.
- Failed tasks.
- Task details and results.

### 6. Memory
- Search memory.
- View saved entries.
- Edit and delete entries.

### 7. Models
- Provider settings.
- API connection status.
- Available models if supported.
- Agent model assignments.

### 8. Settings
- Theme.
- API configuration.
- MCP management.
- Application preferences.

## Requirements
- Use reusable React components.
- Connect the interface to real backend functionality.
- Add loading, empty, and error states.
- Avoid fake controls.
- Avoid excessive animations.

Use Playwright to test the main screens.

Update PROJECT_PROGRESS.md.

Stop after Phase 7.
# PHASE 2 — SHAN FREELLMAPI INTEGRATION

Implement FreeLLMAPI as SHAN's AI provider.

Read SHAN_MASTER_PROMPT.md and PROJECT_PROGRESS.md.

## First: Verify the API

Inspect the actual FreeLLMAPI documentation and the user's configuration.

Determine:
- Correct API base URL.
- Authentication format.
- Available models.
- Chat completion endpoint.
- Streaming support.
- Tool-calling support.
- Rate limits.
- Error formats.

Do not assume endpoints or models are available.

## Implementation

Create a dedicated AI provider module.

Implement:
1. API configuration.
2. Secure API key handling.
3. Configurable base URL.
4. Model selection.
5. Model listing if supported.
6. Chat completion.
7. Streaming if supported.
8. Tool calling if supported.
9. Timeout handling.
10. Retry handling.
11. Rate-limit handling.
12. Error reporting.

## Requirements
- Separate provider logic from agent logic.
- Never expose credentials to the frontend.
- Never log API keys.
- Support future AI providers.
- Handle unavailable models gracefully.

Create docs/FREELLMAPI_SETUP.md.

Test valid and invalid credentials, successful responses, invalid models, timeouts, and streaming if supported.

Update PROJECT_PROGRESS.md.

Stop after Phase 2.
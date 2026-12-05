# FreeLLMAPI Integration Guide

## Overview

FreeLLMAPI is an OpenAI-compatible API that provides access to multiple large language models at no cost. This guide documents the integration for SHAN.

## API Configuration

### Base URL
```
https://api.freellmapi.ai/v1
```

### Authentication
All requests require an API key sent as a Bearer token in the `Authorization` header:
```
Authorization: Bearer sk_live_<your-key>
```

### Environment Variables
Set the following environment variables:
- `FREELLMAPI_BASE_URL` - API base URL
- `FREELLMAPI_API_KEY` - Your API key from the FreeLLMAPI dashboard
- `FREELLMAPI_DEFAULT_MODEL` - Default model to use (see below)

## Available Models

FreeLLMAPI supports auto-routing models that optimize for different priorities:

### Auto-Routing Models (Recommended)

| Model | Purpose | Best For |
|-------|---------|----------|
| `auto` | Router picks best model | General use |
| `auto:reliable` | Most reliable - favors recent success rate | **Most reliable** |
| `auto:smart` | Smartest - favors highest-intelligence models | **Smart** |
| `auto:fast` | Fastest - favors speed | **Fast** |
| `auto:cheap` | Cheapest - lowest cost | Cost-sensitive tasks |
| `auto:balanced` | Balanced across metrics | Mixed priorities |

### Specific Models Available

These are direct model IDs that can be used:

**Vision Models:**
- `gemini-2.5-flash` - General chat, reasoning
- `gemini-3.1-flash` - Latest Gemini model
- `Llama 4 Scout` - Fast response
- `Llama 4 Maverick` - Higher quality
- `GPT-4o` - High intelligence
- `GPT-4.1` - Latest GPT model
- `GLM-4.6V Flash` - Fast, good for Chinese
- `Nemotron Nano 12B VL` - NVIDIA's model

**Embedding Models:**
- `gemini-embedding-001` (default)
- `bge-m3`
- `nv-embedqa-e5-v5`
- And 7 other embedding families

## Model Recommendations by Use Case

### Most Reliable Model
**`auto:reliable`** - Uses the router with reliability optimization to pick models with highest recent success rates.

### Smart Model
**`auto:smart`** - Routes to the highest-intelligence models available (typically GPT-4o/GPT-4.1 or Gemini 2.5/3.1).

### Fast Model
**`auto:fast`** - Routes to the fastest models available (Llama 4 Scout/Maverick, GLM-4.6V Flash, Nemotron Nano 12B).

## Rate Limits

- Monthly provider-key budgets via `monthlyRequestCap`/`monthlyTokenCap`
- Limits reset at 00:00 UTC monthly
- No per-minute rate limits specified in the API

## Usage Example

### Python (OpenAI SDK)
```python
from openai import OpenAI

client = OpenAI(
    api_key='sk_live_...',
    base_url='https://api.freellmapi.ai/v1'
)

# For most reliable
resp = client.chat.completions.create(
    model='auto:reliable',
    messages=[{'role': 'user', 'content': '...'}]
)

# For smart
resp = client.chat.completions.create(
    model='auto:smart',
    messages=[{'role': 'user', 'content': '...'}]
)

# For fast
resp = client.chat.completions.create(
    model='auto:fast',
    messages=[{'role': 'user', 'content': '...'}]
)
```

### cURL
```bash
curl https://api.freellmapi.ai/v1/chat/completions \
  -H 'Authorization: Bearer sk_live_...' \
  -H 'Content-Type: application/json' \
  -d '{"model":"auto:smart","messages":[{"role":"user","content":"hi"}]}'
```

## Pricing

All models in FreeLLMAPI are **free to use** with no cost to users.

## Dashboard

Access your API key and configure quotas at:
- Dashboard: https://freellmapi.ai/dashboard
- API Docs: https://freellmapi.ai/docs
- GitHub: https://github.com/apollodb/FreeLLMAPI

## References

- [Official API Documentation](https://freellmapi.ai/docs)
- [GitHub Repository](https://github.com/apollodb/FreeLLMAPI)
- [API Reference](https://github.com/apollodb/FreeLLMAPI/blob/main/docs/api.md)
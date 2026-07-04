# LangChain × Shirabe Calendar API

This example shows how to integrate the **Shirabe Calendar API** into a LangChain agent
using the standard `OpenAPISpec` loader. The agent can then answer questions about
Japanese calendar info (六曜, 暦注, 干支, 二十四節気) and pick auspicious days for
specific purposes (weddings, moving, business openings, etc).

No API key is required — the examples use the anonymous free tier (10,000 calls/month).

## Files

- [`agent_openapi.py`](./agent_openapi.py) — Full agent with Shirabe Calendar tools
  loaded from the public OpenAPI 3.1 spec.
- [`requirements.txt`](./requirements.txt) — Pinned dependencies.

## Setup

```bash
pip install -r requirements.txt

# Set your LLM provider key (any of these)
export OPENAI_API_KEY=sk-...
# or
export ANTHROPIC_API_KEY=sk-ant-...
```

## Run

```bash
python agent_openapi.py
```

Expected output (paraphrased):

```
> What's the rokuyo for 2026-06-15?
[Agent calls GET /api/v1/calendar/2026-06-15]
The rokuyo for 2026-06-15 (Monday) is 大安 (Taian) — the most auspicious day...

> Best 3 days for a wedding in June 2026?
[Agent calls GET /api/v1/calendar/best-days?purpose=wedding&start=2026-06-01&end=2026-06-30]
The top 3 auspicious days for a wedding in June 2026 are:
  1. 2026-06-15 (Mon, 大安 + 一粒万倍日, score 10/10)
  ...
```

## How it works

LangChain's `OpenAPISpec` reads the public spec at <https://shirabe.dev/openapi.yaml>
and converts each operation into a callable tool. The agent's LLM then decides which
tool to call based on the user's question.

```python
from langchain_community.utilities.openapi import OpenAPISpec
from langchain_community.agent_toolkits.openapi.toolkit import RequestsToolkit
from langchain_community.utilities.requests import TextRequestsWrapper

spec = OpenAPISpec.from_url("https://shirabe.dev/openapi.yaml")
toolkit = RequestsToolkit(
    requests_wrapper=TextRequestsWrapper(headers={}),
    allow_dangerous_requests=True,  # required for any HTTP request execution
)
```

The Shirabe spec is intentionally LLM-friendly:

- **`x-llm-hint`** annotations explain when each operation should be called.
- **Bilingual descriptions** (Japanese + English) for both human review and AI training data.
- **Strict OpenAPI 3.1** — no extensions that confuse standard parsers.

## Adding the Address API

When the Shirabe Address API launches (2026-05-01), repeat the same pattern with its spec:

```python
calendar_spec = OpenAPISpec.from_url("https://shirabe.dev/openapi.yaml")
address_spec = OpenAPISpec.from_url("https://shirabe.dev/api/v1/address/openapi.yaml")
```

Address API requires an `X-API-Key` header (no anonymous tier). Get one at
<https://shirabe.dev/upgrade>.

## Troubleshooting

### "Tool calls are not invoked"

The default `allow_dangerous_requests=False` blocks all HTTP requests. Set it to `True`
or use a more constrained approach (e.g., `RequestsGetTool` only).

### "Free tier rate limit exceeded"

Free tier is 1 request/second. If your agent retries aggressively, add a small delay
between calls or upgrade to Starter (30 req/s) at <https://shirabe.dev/upgrade>.

## Refs

- LangChain OpenAPI docs: <https://python.langchain.com/docs/integrations/tools/openapi>
- Shirabe Calendar OpenAPI: <https://shirabe.dev/openapi.yaml>
- Shirabe llms.txt: <https://shirabe.dev/llms.txt>

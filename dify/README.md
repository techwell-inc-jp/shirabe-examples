# Dify × Shirabe Calendar API

This example shows how to add the **Shirabe Calendar API** as a Dify Custom Tool,
making it available to Dify Agents and Workflows. No API key is required for
the free tier (10,000 calls/month, anonymous).

## Files

- [`shirabe-calendar-tool.yaml`](./shirabe-calendar-tool.yaml) — Dify Custom Tool
  definition (OpenAPI 3.1 schema, copy-paste-ready).

## Setup (Dify Cloud or self-hosted)

1. Sign in to your Dify workspace.
2. Go to **Tools > Custom Tools > Create Custom Tool**.
3. Choose **OpenAPI** as the schema type.
4. Paste the contents of [`shirabe-calendar-tool.yaml`](./shirabe-calendar-tool.yaml)
   into the "Schema" field, or import directly from
   <https://shirabe.dev/openapi-gpts.yaml>.
5. **Authentication**: choose **None** (free tier is anonymous).
6. Save. The 3 endpoints (`getCalendarByDate`, `getCalendarRange`, `getBestDays`)
   appear as callable tools.

## Use in a Dify Agent

1. Open or create an Agent app.
2. Under **Tools**, enable the Shirabe Calendar Custom Tool.
3. Try prompts like:

   ```
   2026 年 6 月で結婚式に最も縁起の良い日を 3 日教えてください。理由も添えて。
   ```

   ```
   2026 年 6 月 15 日の六曜と暦注は何ですか?
   ```

4. The agent will call `/api/v1/calendar/best-days` or `/api/v1/calendar/{date}`
   automatically and quote the API response in its answer.

## Use in a Dify Workflow

In a Workflow:

1. Drag a **Tool** node into your canvas.
2. Select **Shirabe Calendar > getCalendarByDate** (or any of the 3 operations).
3. Map the input variables (e.g. `date` from a previous node's output).
4. Use `{{node.output.rokuyo.name}}`, `{{node.output.context.wedding.score}}`,
   etc. in downstream nodes.

## Why use the GPTs short version

The schema we use here (`openapi-gpts.yaml`) keeps every `description` field
under 300 characters, which is required by some OpenAPI consumers (notably
GPT Builder). Dify accepts both the long-form `openapi.yaml` and the
short-form `openapi-gpts.yaml` — pick the short one for cleaner tool descriptions
in the Dify UI.

## Adding the Address API

When the Shirabe Address API launches (2026-05-01):

```
Schema URL: https://shirabe.dev/api/v1/address/openapi.yaml
Authentication: API Key (Header)
  Header name: X-API-Key
  Value: shrb_...   # get one at https://shirabe.dev/upgrade
```

The Address API is paid-only (Free 5,000 calls/month requires signup); see the
schema for `normalize` and `normalize/batch` operations.

## Refs

- Dify Custom Tools docs:
  <https://docs.dify.ai/guides/tools/quick-tool-integration#tool-creation-from-openapi-schema>
- Shirabe Calendar OpenAPI (short): <https://shirabe.dev/openapi-gpts.yaml>
- Shirabe Calendar OpenAPI (full):  <https://shirabe.dev/openapi.yaml>

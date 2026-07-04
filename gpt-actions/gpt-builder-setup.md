# GPT Builder setup walkthrough

Step-by-step instructions to add Shirabe Calendar API to a Custom GPT.

## Prerequisites

- ChatGPT Plus, Team, Enterprise, or Edu subscription (Custom GPTs require paid).
- Browser at <https://chatgpt.com/gpts/editor>.

## Step 1: Create a new GPT

Click **Create a GPT** in the top-right of <https://chatgpt.com/gpts/discover>.

You start in the **Create** tab (chat-driven setup). Switch to **Configure** for
manual control.

## Step 2: Configure tab

Fill in the basic fields:

| Field | Value |
|---|---|
| Name | `Shirabe 日本の暦` (or your custom name) |
| Description (≤ 300 chars) | See [README](./README.md#recommended-gpt-name--description) |
| Instructions | See [README](./README.md#recommended-gpt-instructions) |
| Conversation starters | See [README](./README.md#recommended-gpt-name--description) |
| Knowledge | (none — Calendar data is fetched live via Action) |
| Capabilities | Web Browsing: optional / DALL-E: off / Code Interpreter: off |

## Step 3: Add the Action

Scroll to **Actions** and click **Create new action**.

### Authentication

Choose **None**. The Shirabe Calendar API free tier (10,000 calls/month) is
anonymous — no API key, no OAuth.

If you want higher limits later, choose **API Key > Header Name: `X-API-Key`**
with your key from <https://shirabe.dev/upgrade>.

### Schema

Click **Import from URL** and paste:

```
https://shirabe.dev/openapi-gpts.yaml
```

Wait a few seconds; GPT Builder fetches and validates the spec. You should see
3 operations appear under "Available actions":

- `getCalendarByDate`
- `getCalendarRange`
- `getBestDays`

If validation fails (very rare with this spec), check that the GPT Builder UI
hasn't auto-substituted the URL with a stale cached version. Try copy-pasting
the spec content directly into the schema text field.

### Privacy policy URL

```
https://shirabe.dev/privacy
```

This is required for any GPT that will be saved as **Anyone with a link** or
**Public**. The Shirabe privacy policy covers the API's data handling.

## Step 4: Test

Click **Preview** (right side). Try:

> 2026 年 6 月で結婚式に良い日を 3 つ教えて

You should see the GPT issue an Action call (✓ icon next to "Calling
`getBestDays`"). Expand the call to verify it sent
`purpose=wedding&start=2026-06-01&end=2026-06-30`.

The GPT will then quote the API response. If it says "I cannot fetch external
data", recheck:

- Authentication is set to **None** (not blank — explicitly None).
- Privacy policy URL is filled.
- Schema imported successfully (no red errors).

## Step 5: Save / share

Click **Save** in the top-right. Choose visibility:

- **Only me** — for personal experimentation.
- **Anyone with a link** — for sharing within your team.
- **Public** — listed in the GPT Store.

If publishing publicly, expect ~1 day review. Domain verification of shirabe.dev
is **not required** in your account; the Action just consumes the API.

## Common issues

### "Action invocation failed"

Most often: Free tier rate limit hit (1 req/s on anonymous IP). Wait a minute
and retry.

If persistent: Try the action manually with curl:

```bash
curl https://shirabe.dev/api/v1/calendar/2026-06-15
```

If that fails, the API itself may have an issue — contact support via
<https://shirabe.dev>. Otherwise the GPT's request shape was wrong; check the
GPT's Action invocation JSON.

### "Schema is invalid" on import

The `openapi-gpts.yaml` is purpose-built for GPT Builder constraints. If import
fails, it's almost certainly a transient OpenAI-side parser issue. Try:

1. Wait 10 minutes and retry.
2. Or paste the YAML body directly instead of using "Import from URL".
3. Or use the Calendar API short version embedded in this directory:
   `../dify/shirabe-calendar-tool.yaml` (same content, different file).

### "GPT calls the wrong operation"

Make sure your **Instructions** field tells the GPT explicitly which operation
to use for which question type (see [README](./README.md#recommended-gpt-instructions)).

The GPT Builder LLM picks operations based on the `summary` and `description`
fields in the OpenAPI spec; clearer instructions reduce ambiguity.

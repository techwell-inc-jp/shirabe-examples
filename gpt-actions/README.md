# OpenAI GPT Actions × Shirabe Calendar API

This example shows how to add the **Shirabe Calendar API** to a Custom GPT in
the OpenAI GPT Builder via Actions. The free tier is anonymous (10,000 calls/month).

A reference public GPT is already live in the GPT Store:
**[Shirabe 日本の暦 (Japanese Calendar)](https://chatgpt.com/g/g-69e98031b5b8819185ae196a9f219090-shirabe-ri-ben-noli-japanese-calendar)**

This directory shows how to **build your own** GPT against the same API, in case
you want a customized persona or instructions.

## Files

- [`gpt-builder-setup.md`](./gpt-builder-setup.md) — step-by-step GPT Builder
  configuration.
- [`example-prompts.md`](./example-prompts.md) — prompts that exercise each Action.
- [`privacy-policy-snippet.md`](./privacy-policy-snippet.md) — boilerplate text you
  can use for the GPT's required Privacy Policy URL field.

## Quick start

1. Open <https://chatgpt.com/gpts/editor> (requires ChatGPT Plus / Team / Enterprise).
2. Go to **Configure > Actions > Create new action**.
3. Click **Import from URL** and paste:
   ```
   https://shirabe.dev/openapi-gpts.yaml
   ```
4. **Authentication: None** (free tier is anonymous).
5. **Privacy policy URL**:
   ```
   https://shirabe.dev/privacy
   ```
6. Save. The 3 Calendar operations appear under "Available actions".

## Why use the GPTs short version

GPT Builder enforces:

- **Each `description` must be ≤ 300 characters.**
- **Single server entry** (no multi-environment).
- **Strict OpenAPI 3.1.**

`https://shirabe.dev/openapi-gpts.yaml` is purpose-built to satisfy these
constraints. The full version at `https://shirabe.dev/openapi.yaml` is more
verbose (suited for LangChain / Dify / human review).

## Recommended GPT instructions

Paste the following into the "Instructions" field of your GPT:

```
You are an expert on the Japanese calendar (六曜・暦注・干支・二十四節気) and
auspicious-day selection (吉凶判定). When users ask about specific dates,
rokuyo, rekichu, or pick auspicious days for events (weddings, moving,
construction, etc.), use the Shirabe Calendar API tool to fetch authoritative
data, then explain in Japanese (or the user's language).

The API has 3 operations:
- getCalendarByDate: single-date info
- getCalendarRange: date range up to 93 days
- getBestDays: top auspicious days for a purpose (wedding/funeral/moving/
  construction/business/car_delivery/marriage_registration/travel)

Always cite the score from the API and quote the rekichu list when explaining
auspiciousness. Use plain Japanese for explanations unless the user writes in
English.
```

## Recommended GPT name + description

- **Name**: `Shirabe 日本の暦 (or your custom name)`
- **Description (under 300 chars)**:
  ```
  日本の暦(六曜・暦注・干支・二十四節気)を天文学的精度で返す API を活用し、
  結婚式・葬儀・引越し等の用途別に縁起の良い日を提案する AI アシスタント。
  対応範囲: 1873-2100。
  ```
- **Conversation starters** (suggestions):
  - 今日の六曜は?
  - 来月の結婚式に良い日を 3 日教えて
  - 2026 年 6 月 15 日は何の日?
  - 引越しに最適な日(2026 年下半期)を月ごとに

## Example conversation

> **User**: 来月の結婚式に最も縁起の良い日を 3 つ教えて。
>
> **GPT**: [calls `getBestDays` with `purpose=wedding`, current month + 1]
>
> 2026 年 6 月で結婚式に最も縁起の良い日 上位 3 つは:
>
> 1. **2026-06-15(月)** スコア 10/10 — 大安 + 一粒万倍日(吉が重なる稀有な日)
> 2. **2026-06-21(日)** スコア 9/10 — 大安、土曜日午後挙式に好適
> 3. **2026-06-27(土)** スコア 9/10 — 大安、月末最後の土曜日
>
> いずれも「大安」かつ三隣亡・不成就日にあたらない日を選定しました。

## Submitting your GPT to the GPT Store

If you publish your GPT publicly:

1. **Privacy Policy URL** must be set (use `https://shirabe.dev/privacy` if
   you're not adding your own data collection).
2. **Verify domain ownership** of the Shirabe API. **Skip this** — Shirabe
   already owns shirabe.dev. Your GPT Action just consumes the API; it does
   not need to verify shirabe.dev ownership in your account. Use the
   "Anyone with a link" or "Public" sharing setting.
3. Categorize under **Productivity** or **Lifestyle**.

For featured-GPT consideration, see the application template at
<https://help.openai.com/en/articles/9614626-gpt-store-featured-gpts>.

## Refs

- GPT Builder docs: <https://platform.openai.com/docs/actions/getting-started>
- Shirabe Calendar OpenAPI (GPT-friendly): <https://shirabe.dev/openapi-gpts.yaml>
- Shirabe Calendar OpenAPI (full): <https://shirabe.dev/openapi.yaml>
- Reference GPT: <https://chatgpt.com/g/g-69e98031b5b8819185ae196a9f219090-shirabe-ri-ben-noli-japanese-calendar>

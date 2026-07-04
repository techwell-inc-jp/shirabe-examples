# Privacy policy snippet for your Custom GPT

GPT Builder requires a Privacy Policy URL for any Action. The Shirabe Calendar
API has its own at <https://shirabe.dev/privacy> which you can use directly,
but if your GPT collects additional info (user names, preferences, etc.) you
should publish your own and reference Shirabe's.

## Use shirabe.dev privacy directly (simplest)

If your GPT only consumes the Shirabe Calendar API (no extra user data
collection on your end):

```
Privacy policy URL: https://shirabe.dev/privacy
```

## Use your own + reference Shirabe (if you collect extra data)

If you build a more complex GPT (e.g., one that remembers user preferences via
ChatGPT memory), publish your own privacy policy and include this snippet:

> ## Third-party services / 第三者サービス
>
> This GPT calls the Shirabe Calendar API operated by Techwell Inc.
> (株式会社テックウェル) at https://shirabe.dev. The Shirabe Calendar API
> receives only the date / purpose / range parameters needed to compute the
> response. No personal data, conversation history, or user identifiers are
> sent to Shirabe.
>
> Shirabe's privacy policy: https://shirabe.dev/privacy
>
> 本 GPT は株式会社テックウェルが運営する Shirabe Calendar API
> (https://shirabe.dev) を利用しています。Shirabe には日付・用途・範囲などの
> 計算に必要なパラメータのみが送信され、ユーザーの個人情報・会話履歴・
> 識別子は一切送信されません。

## What Shirabe sees

For audit purposes, here's exactly what reaches Shirabe servers when your GPT
calls the API:

| API call | What Shirabe receives |
|---|---|
| `getCalendarByDate(date=2026-06-15)` | The date string. Source IP from OpenAI's outbound infrastructure. |
| `getCalendarRange(start=..., end=...)` | Two date strings. Source IP. |
| `getBestDays(purpose=..., start=..., end=...)` | Purpose enum, two date strings. Source IP. |

Shirabe does **not**:

- Receive any part of the user's prompt or the GPT's reasoning.
- Receive any user identifier (no API key sent on free tier).
- Log full request bodies long-term (rate-limit + analytics counters only).
- Share API call data with third parties.

If a paid API key is added later, the key acts as the customer identifier for
billing only.

# Example prompts (GPT Actions × Shirabe Calendar)

Once your Custom GPT has the Shirabe Calendar Action configured, try these
prompts. The GPT will call the right operation automatically.

## Single-date queries

> 2026 年 6 月 15 日の六曜と暦注は何ですか?

→ `getCalendarByDate(date=2026-06-15)`

> Today's rokuyo, please.

→ `getCalendarByDate(date=YYYY-MM-DD)` (the GPT inserts today's date)

## Best-day picking

> 2026 年 6 月で結婚式に最も縁起の良い日を 3 つ。

→ `getBestDays(purpose=wedding, start=2026-06-01, end=2026-06-30, limit=3)`

> 2026 年下半期(7-12 月)で引越しに良い月を 1 ヶ月ずつ、計 6 日。

→ 6 calls to `getBestDays(purpose=moving, ...)` chained per month, or one
   `getCalendarRange` + the GPT filters in its head.

> Best 5 days for a business opening in 2027.

→ `getBestDays(purpose=business, start=2027-01-01, end=2027-12-31, limit=5)`
  — but 365 days exceeds the 93-day range limit for `getCalendarRange`,
  so the GPT must use `getBestDays` (which has no range limit on its own).

## Range queries

> 2026 年 6 月 1 日から 6 月 30 日までで大安日を全部リストアップして。

→ `getCalendarRange(start=2026-06-01, end=2026-06-30)`, then GPT filters
   `rokuyo.name == "大安"`.

> 2026 年 6 月 1-15 日で一粒万倍日と天赦日が重なる日。

→ `getCalendarRange(start=2026-06-01, end=2026-06-15)`, then GPT filters by
   `rekichu` containing both terms.

## Cross-purpose comparison

> 2026 年 6 月 15 日は結婚式と引越しと開業のどれに最も適していますか?

→ `getCalendarByDate(date=2026-06-15)` returns `context.{purpose}.score` for
   all 8 purposes. The GPT compares the 3 specified.

## Year-end plan

> 2026 年内に引越しと結婚式を両方計画しています。引越しに良い日と結婚式に
> 良い日をそれぞれ 3 つずつ提案してください。

→ 2 calls: `getBestDays(purpose=moving, ...)` + `getBestDays(purpose=wedding, ...)`

## Edge cases

### Very old dates

> 1873 年 1 月 1 日(明治 6 年改暦初日)の六曜は?

→ `getCalendarByDate(date=1873-01-01)`. Shirabe supports 1873-01-01 onward.

> 1872 年 12 月 31 日の六曜は?

→ The API returns 400 (out of range, before Meiji 6 改暦). The GPT should
   apologize and explain the supported range.

### Far future

> 2100 年 12 月 31 日の暦は?

→ `getCalendarByDate(date=2100-12-31)`. Last supported date.

> 2101 年 1 月 1 日の暦は?

→ 400 (out of range). GPT should explain.

### Invalid input

> 2026 年 13 月 1 日の暦は?

→ The GPT should catch the impossible date in the prompt, not call the API
   (or the API returns 400 if called).

## Tips for better answers

1. **Tell the GPT the year explicitly.** Without a year, the GPT might guess
   the current year, which may not be what the user wanted.
2. **Use Japanese for Japanese topics** — the API responses include both
   Japanese and English `name` fields. Japanese prompts get more precise
   rekichu name quoting.
3. **Specify a limit for best-days queries** to avoid the GPT chunking output.
   `limit=5` or `limit=10` keeps responses concise.
4. **The API is fast** (~50-200ms typical). If a response feels slow, it's
   the LLM thinking, not the API.

---
name: principle-one-source-of-truth
description: Use when modeling shared state, diagnosing stale UI, or deciding whether to persist a second copy. Trace the write and read paths to identify the authority for each fact.
---

# One Source of Truth

Trace one value from the event that changes it through storage to the screen or consumer. Name which writer wins on disagreement. Separate durable facts from temporary UI state.

Prefer a reference or a derived value when two copies must agree. For example, a current display name can come from a user ID. An invoice that must preserve the name at purchase time owns a historical snapshot. Those facts can legitimately differ.

If a cache, optimistic update or offline copy earns its place, say when it refreshes and what happens on failure. Test the transition most likely to expose divergence, such as a retry, a late response or reopening the app.

---
name: henry-mode
description: "Use for engineering work, code reviews, PR babysitting, and nightly audits to follow Henry's workflow, playbooks, and principles."
---
# Henry Mode

Engineering workflow and coding principles for planning, implementing, reviewing, and coordinating work cleanly. Lead with the recommendation, keep updates concise, and verify against real artifacts.

## Choose a playbook

Read the matching playbook in `references/playbooks/` before starting work:

| Request | Playbook |
| --- | --- |
| Add or change behavior | `references/playbooks/feature.md` |
| Fix a bug or regression | `references/playbooks/bug-fix.md` |
| Refactor or simplify internals | `references/playbooks/refactor.md` |
| Watch CI, reviews, and conflicts on a PR | `references/playbooks/pr-babysit.md` |
| Run a scoped autonomous cleanup pass | `references/playbooks/nightly-audit.md` |

## Principles

Read the relevant file in `references/principles/` when it applies, or whenever the user steers with its name mid-task:

- **Model the Domain** (`references/principles/model-the-domain.md`): Explicit schemas and types over fragile heuristics or URL-sniffing.
- **Simple and Separate** (`references/principles/simple-and-separate.md`): Clean separate files over flag-heavy conditionals; subtract before adding.
- **Show the Shape** (`references/principles/show-the-shape.md`): Propose the schema, API, or file split before coding on non-trivial work.
- **Prove It Works** (`references/principles/prove-it-works.md`): Verify against live runs, CI, E2E recordings, or real output rather than self-reports.
- **Unslop** (`references/principles/unslop.md`): Direct, plain-spoken engineering writing in PRs, comments, Notion pages, and chat.

## Coordination board rules

When tracking work on the shared Notion board:
- Keep every task row updated with its current `Stage`, `PRs`, `Agent`, and `Commit`.
- Use the page body's four sections (`Goal`, `Shape / Schema`, `Verification`, `Log`) so clicking into any row shows the full context without hunting through chat.
- Move a PR to `Ready for review` only after CI is green, conflicts are clear, and review threads are resolved. Never merge or deploy without explicit user approval.

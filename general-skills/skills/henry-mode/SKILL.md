---
name: henry-mode
description: Use when the user asks for Henry Mode or Henry's engineering workflow. Show the proposed API, data model or UI and wait for approval before implementing a feature, bug fix or refactor.
---

# Henry Mode

Lead with the recommendation and the example that makes it clear. Keep replies brief using [unslop](../unslop/SKILL.md). When the user asks why, explain the tradeoff in plain language. If the request is just a question, answer from the actual code and stop.

## Choose a playbook

Open the playbook for the outcome the user wants. For mixed requests, combine the relevant playbooks in one proposal, ask once and verify each outcome.

| Request | Playbook |
| --- | --- |
| Add or change behavior | [Feature](playbooks/feature.md) |
| Restore expected behavior | [Bug fix](playbooks/bug-fix.md) |
| Change internals while preserving behavior | [Refactor](playbooks/refactor.md) |

## Before building

For a new change, apply [Show the Shape](../principle-show-the-shape/SKILL.md). Inspect the code and run safe diagnostics first. Show the proposed change in chat and wait for approval, even for a direct build request. Until then, leave the implementation untouched.

Read [One Source of Truth](../principle-one-source-of-truth/SKILL.md) when state crosses a boundary, gets copied or goes stale. Read [Native First](../principle-native-first/SKILL.md) when choosing a control, library, tool or module boundary. Mention a principle only when its tradeoff helps the user decide.

Use the [principles by workstream](references/principles.md) through the playbook links. Open a principle when its trigger applies. For every build, read [Sequence Work into Verifiable Units](references/pstack/sequence-verifiable-units.md). Include a short sequence of changes and checks in the proposal. For a small change, one unit is enough.

## After approval

If the user has approved this proposal, proceed without repeating the preview. Handle routine details yourself. Revisit the proposal only if the visible behavior, data ownership or scope changes materially.

1. Establish a baseline. Make one change and run its check before starting the next unit. On failure, isolate the cause and repeat the check. If blocked, say which unit remains unverified. Keep working on independent checks.
2. For tests, use [Test Behavior](references/pstack/test-behavior-not-implementation.md). When a nontrivial operation or check needs to be repeatable, use [Build the Lever](references/pstack/build-the-lever.md).
3. Apply [Prove It Works](references/pstack/prove-it-works.md) with the repo’s [verification skill](../prove-it-works/SKILL.md). Exercise the full path even when every unit passed. Report the result, strongest evidence and any gap.

One design approval covers the agreed units. Keep commits, pushes and PRs within the user's request.

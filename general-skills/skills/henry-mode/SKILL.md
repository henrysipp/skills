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

Inspect the code and run safe diagnostics first. Show the proposed change in chat and wait for approval, even for a direct build request. Include the changes in order and a check for each. One unit is enough for a small change. Until approval, leave the implementation untouched.

## Principles by workstream

Read this index at task start. Open the linked skill for each principle that applies. Read Show the Shape and Sequence Work into Verifiable Units for every build. Mention a principle only when its tradeoff helps the user decide.

### Shared decisions

| When | Principle |
| --- | --- |
| Proposing a change | [Show the Shape](../principle-show-the-shape/SKILL.md) |
| A value crosses a boundary, gets copied or goes stale | [One Source of Truth](../principle-one-source-of-truth/SKILL.md) |
| Choosing a control, library, tool or module | [Native First](../principle-native-first/SKILL.md) |
| Planning and checking every build | [Sequence Work into Verifiable Units](../principle-sequence-verifiable-units/SKILL.md) |
| Adding a regression test or deciding whether to keep one | [Test Behavior, Not Implementation](../principle-test-behavior-not-implementation/SKILL.md) |
| Choosing evidence for the final result | [Prove It Works](../principle-prove-it-works/SKILL.md) |
| A reusable script could perform or verify a difficult change | [Build the Lever](../principle-build-the-lever/SKILL.md) |

### Features and data modeling

| When | Principle |
| --- | --- |
| Choosing the first types or order of work | [Foundational Thinking](../principle-foundational-thinking/SKILL.md) |
| A requirement fits the current design awkwardly | [Redesign From First Principles](../principle-redesign-from-first-principles/SKILL.md) |
| An unfamiliar interaction or architecture has several plausible forms | [Exhaust the Design Space](../principle-exhaust-the-design-space/SKILL.md) |
| Branching over several flags or repeated states | [Model the Domain](../principle-model-the-domain/SKILL.md) |
| Parsing inputs or adapting an external API | [Boundary Discipline](../principle-boundary-discipline/SKILL.md) |
| Deciding which combinations of values should be possible | [Type System Discipline](../principle-type-system-discipline/SKILL.md) |

### Bug fixes

| When | Principle |
| --- | --- |
| Tracing the first incorrect state | [Fix Root Causes](../principle-fix-root-causes/SKILL.md) |
| Two attempted fixes rely on the same untested assumption | [Attack the Premise](../principle-attack-the-premise/SKILL.md) |

### Refactors and migrations

| When | Principle |
| --- | --- |
| Considering another abstraction or layer | [Laziness Protocol](../principle-laziness-protocol/SKILL.md) |
| Preparing a change near dead or duplicated logic | [Subtract Before You Add](../principle-subtract-before-you-add/SKILL.md) |
| Following a value takes too many jumps | [Minimize Reader Load](../principle-minimize-reader-load/SKILL.md) |
| Planning a migration with explicit checkpoints | [Outcome-Oriented Execution](../principle-outcome-oriented-execution/SKILL.md) |

The 16 principles following Native First are adapted from [Lauren Tan’s pstack](https://github.com/cursor/plugins/tree/main/pstack). Each skill includes its source and MIT license.

## After approval

If the user has approved this proposal, proceed without repeating the preview. Handle routine details yourself. Revisit the proposal only if the visible behavior, data ownership or scope changes materially.

1. Establish a baseline. Make one change and run its check before starting the next unit. On failure, isolate the cause and repeat the check. If blocked, say which unit remains unverified. Keep working on independent checks.
2. Test observable behavior. Make nontrivial, repeatable checks easy to rerun.
3. Apply Prove It Works with the repo’s [verification skill](../prove-it-works/SKILL.md). Exercise the full path even when every unit passed. Report the result, strongest evidence and any gap.

One design approval covers the agreed units. Keep commits, pushes and PRs within the user's request.

# Principles by workstream

These 16 principles come from [Lauren Tan’s pstack](https://github.com/cursor/plugins/tree/main/pstack) under the [MIT license](pstack/LICENSE). Each file records the original Git blob. Follow the playbook for the task and read the linked rules when their conditions apply. Henry Mode controls approval and delivery.

## Every implementation

| When | Principle |
| --- | --- |
| Ordering a multi-step change so each step can be checked | [Sequence work into verifiable units](pstack/sequence-verifiable-units.md) |
| Adding a regression test or deciding whether to keep one | [Test Behavior, Not Implementation](pstack/test-behavior-not-implementation.md) |
| Choosing evidence for the final result | [Prove It Works](pstack/prove-it-works.md) |
| A reusable script could perform or verify a difficult change | [Build the Lever](pstack/build-the-lever.md) |

## Feature design and data modeling

| When | Principle |
| --- | --- |
| Choosing the first types or order of work | [Foundational Thinking](pstack/foundational-thinking.md) |
| A requirement fits the current design awkwardly | [Redesign From First Principles](pstack/redesign-from-first-principles.md) |
| An unfamiliar interaction or architecture has several plausible forms | [Exhaust the Design Space](pstack/exhaust-the-design-space.md) |
| Branching over several flags or repeated states | [Model the Domain](pstack/model-the-domain.md) |
| Parsing inputs or adapting an external API | [Boundary Discipline](pstack/boundary-discipline.md) |
| Deciding which combinations of values should be possible | [Type System Discipline](pstack/type-system-discipline.md) |

## Bug investigation

| When | Principle |
| --- | --- |
| Tracing the first incorrect state | [Fix Root Causes](pstack/fix-root-causes.md) |
| Two attempted fixes rely on the same untested assumption | [Attack the Premise](pstack/attack-the-premise.md) |

## Refactoring and migrations

| When | Principle |
| --- | --- |
| Considering another abstraction or layer | [Laziness Protocol](pstack/laziness-protocol.md) |
| Preparing a change near dead or duplicated logic | [Subtract Before You Add](pstack/subtract-before-you-add.md) |
| Following a value takes too many jumps | [Minimize Reader Load](pstack/minimize-reader-load.md) |
| Planning a migration with explicit checkpoints | [Outcome-Oriented Execution](pstack/outcome-oriented-execution.md) |

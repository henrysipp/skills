# Refactor

Trace a representative caller. Use [Minimize Reader Load](../../principle-minimize-reader-load/SKILL.md) to identify indirection or hidden state that makes the flow hard to follow. Apply the [Laziness Protocol](../../principle-laziness-protocol/SKILL.md) before adding any layer.

For migrations, use [Outcome-Oriented Execution](../../principle-outcome-oriented-execution/SKILL.md) to define the target, compatibility obligations and completion check. Show the before and after, the behavior that stays fixed and the verification order. Wait for approval.

## Verifiable units

1. Record observable behavior at the caller. Apply [Subtract Before You Add](../../principle-subtract-before-you-add/SKILL.md) to confirmed dead paths, then repeat the baseline check.
2. Move one caller and check its output against the baseline. Migrate the remaining consumers in checkable groups. For a sweep, use [Build the Lever](../../principle-build-the-lever/SKILL.md) to repeat the change or check.
3. Check external consumers and stored formats before retiring old paths. Search for stale references and run the original end-to-end check again.

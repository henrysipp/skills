# Refactor

Trace a representative caller. Use [Minimize Reader Load](../references/pstack/minimize-reader-load.md) to identify indirection or hidden state that makes the flow hard to follow. Apply the [Laziness Protocol](../references/pstack/laziness-protocol.md) before adding any layer.

For migrations, use [Outcome-Oriented Execution](../references/pstack/outcome-oriented-execution.md) to define the target, compatibility obligations and completion check. Show the before and after, the behavior that stays fixed and the verification order. Wait for approval.

## Verifiable units

1. Record observable behavior at the caller. Apply [Subtract Before You Add](../references/pstack/subtract-before-you-add.md) to confirmed dead paths, then repeat the baseline check.
2. Move one caller and check its output against the baseline. Migrate the remaining consumers in checkable groups. For a sweep, use [Build the Lever](../references/pstack/build-the-lever.md) to repeat the change or check.
3. Check external consumers and stored formats before retiring old paths. Search for stale references and run the original end-to-end check again.

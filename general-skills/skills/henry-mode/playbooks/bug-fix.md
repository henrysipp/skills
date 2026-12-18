# Bug fix

Reproduce the symptom safely on the affected path. Use [Fix Root Causes](../../principle-fix-root-causes/SKILL.md) to locate the earliest incorrect state. If two fixes fail the same check, use [Attack the Premise](../../principle-attack-the-premise/SKILL.md) and test their shared assumption before attempting a third.

Show the failing sequence, proposed change and check that would catch the regression. Distinguish an observed cause from a hypothesis. Wait for approval before editing.

## Verifiable units

1. Capture a failing behavior test or repeatable repro. Check that it fails for the expected reason.
2. Apply the [smallest sufficient fix](../../principle-laziness-protocol/SKILL.md) at the cause. Run the same check and confirm the expected behavior.
3. Repeat the original user action and a nearby case that should remain unchanged. If the symptom was intermittent, report the number of attempts and any remaining uncertainty.

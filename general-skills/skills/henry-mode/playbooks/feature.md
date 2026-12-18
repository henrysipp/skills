# Feature

Trace the closest existing flow. Use [Foundational Thinking](../../principle-foundational-thinking/SKILL.md) to identify the core type, the owner of each value and the smallest working path through the system.

| Decision | Principle |
| --- | --- |
| The requirement seems to need a special case | [Redesign from First Principles](../../principle-redesign-from-first-principles/SKILL.md). Sketch the design if this had been required on day one. |
| No existing pattern fits | [Exhaust the Design Space](../../principle-exhaust-the-design-space/SKILL.md). Compare two or three sketches and recommend one. |
| State can be contradictory | [Model the Domain](../../principle-model-the-domain/SKILL.md) and [Type System Discipline](../../principle-type-system-discipline/SKILL.md). Show which states the type permits. |
| Data crosses a trust or framework boundary | [Boundary Discipline](../../principle-boundary-discipline/SKILL.md). Identify where external data becomes a validated value. |

Show the caller, schema or UI and the proposed checks. Wait for approval before building.

## Verifiable units

1. Establish the contract. Exercise a valid input and the important invalid or empty case.
2. Connect the real data path. Check what a consumer reads, including after reopening if the state should persist.
3. Exercise the complete interaction. Inspect the running UI for visual changes and share a screenshot when useful.

Skip units that do not apply. If fixtures are needed, say what they leave untested.

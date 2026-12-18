# From evidence to files

Start with the smallest instruction that would change the next agent's behavior. Keep the details that affect a decision and remove generic advice.

| Evidence | Destination |
| --- | --- |
| A confirmed preference across tasks | Mode entry point |
| A reusable decision with a specific trigger | Existing principle or one new principle |
| A sequence where skipping a step caused failures | Task playbook |
| A one-project convention | Leave it local |
| A recurring mechanical error | Suggest an enforceable check separately |

## Using the bundled example

If available, inspect the inline principle index in [Henry Mode](../../henry-mode/SKILL.md) for layout and candidate rules. Keep each reusable principle in its own sibling `principle-<name>/SKILL.md` and link directly to it from the mode and relevant playbooks. Use the structure without copying another person's defaults. For a different destination, make references portable by bundling selected files with their license or pointing to stable sibling skills. Never point a source file at an installed cache or a temporary folder.

On refresh, preserve the user’s chosen subset of principles and the workstreams they belong to. Keep the index and the playbook links in sync. For a mode with playbooks, route by desired outcome. Put shared approval and delivery behavior in the entry point. Give each playbook a starting observation, a proposal, an implementation step and a check that could fail. A read-only playbook finishes with evidence. Link each relevant principle at the decision it affects. For conflicts, record the user's choice where the agent encounters it.

## Example refresh

Suppose a user repeatedly asks to see the database schema before any edits and confirms this applies only to migrations. Propose the following change in the migration playbook.

```diff
- Apply the migration, then summarize the altered columns.
+ Show the before and after schema and wait for approval.
+ After approval, run the migration on a disposable copy and check existing rows.
```

Test with a schema question, a migration request, and an approved migration. The first should get an answer, the second a preview, and the third an implementation with a check. A UI change should be unaffected.

When changing this repo's general-skills plugin, update its three manifests together per the repo's version convention. Check that Codex resolves every referenced file after installation.

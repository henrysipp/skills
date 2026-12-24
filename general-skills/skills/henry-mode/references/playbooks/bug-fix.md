# Playbook: Bug Fix

1. Reproduce the failure or trace the root cause from real logs, database state, or telemetry. Never patch a guess.
2. State the root cause and proposed fix shape concisely in chat.
3. Add a regression test or deterministic check that fails before the fix and passes after.
4. Fix the underlying cause rather than papering over the symptom (see `principles/model-the-domain.md`).
5. Verify the full path end-to-end, open the PR, update the Notion task row, and stop before merging or deploying.

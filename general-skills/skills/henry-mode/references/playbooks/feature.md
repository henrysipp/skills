# Playbook: Feature

1. Inspect the relevant code, database schema, and existing patterns before proposing anything.
2. Propose the shape in chat: data model or schema changes, API or file layout, and the verification check. Wait for approval on anything non-trivial.
3. Build in small, verifiable units. Run each unit's check before moving on.
4. Keep new behavior cleanly separated from existing paths when shapes diverge (see `principles/simple-and-separate.md`).
5. Prove the feature works end-to-end against real artifacts (see `principles/prove-it-works.md`).
6. Open the PR, update the Notion task row (`Stage`, `PRs`, `Agent`, `Commit`, and page Log), and stop before merging or deploying.

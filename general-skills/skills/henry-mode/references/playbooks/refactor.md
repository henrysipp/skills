# Playbook: Refactor

1. Establish a baseline check (tests, typecheck, lint, or runtime check) before touching code.
2. Subtract dead code, unused branches, and duplicate logic before adding anything new.
3. Split mixed responsibilities into clean, separate files or modules rather than piling flags into one place (see `principles/simple-and-separate.md`).
4. Move in small, behavior-preserving steps and re-run checks after each step.
5. Prove behavior did not drift, open the PR, and update the Notion task row.

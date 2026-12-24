# Playbook: Nightly Audit

1. Pick one narrow, low-risk target area (pre-existing lint/type debt, dead code, flaky tests, or telemetry hygiene).
2. Verify the issue directly on the default branch before changing anything.
3. Open at most one small, clean PR with passing checks and a concise description (see `principles/unslop.md`).
4. Log the PR and findings on the Notion board with `Stage: Ready for review` (or `Holding` if blocked).
5. Never merge, never deploy, and keep the morning summary to a few lines.

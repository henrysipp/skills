# Playbook: PR Babysit

1. Check CI runs, merge conflicts, and review comments (including Greptile and human reviewers).
2. Fix straightforward mechanical issues (lint, types, test failures, clear review nits) directly.
3. Escalate anything that changes product behavior, schema, or scope to the user before coding.
4. Advance the Notion row through `Watching 1/3`, `Watching 2/3`, `Watching 3/3` as checks settle.
5. Once CI is green, conflicts are clear, and review threads are resolved, move the row to `Ready for review` and summarize concisely for the user. Never merge or deploy without explicit approval.

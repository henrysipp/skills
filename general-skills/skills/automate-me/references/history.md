# Reading local history

Run from the installed automate-me folder with Python 3.9 or later. Use the same scope and time arguments for every sample. The default output contains counts only. Excerpts have a date, a temporary session number and up to 280 characters. Redaction is best effort. Avoid saving raw output.

| Need | Arguments |
| --- | --- |
| Additional approved projects | Repeat `--root "$project"` once per project |
| Refresh a mode | `--update "$mode"` uses the source file's last Git change or its modification time if uncommitted |
| Explicit time window | `--since 2026-01-01T00:00:00Z` excludes messages at or before the timestamp |
| Broad sample | `--limit 12` samples across sessions |
| Narrow sample | `--topic design --limit 8` or `--match '(?i)approval' --limit 8` |
| Claude Code in one project | `--claude --root "$project"` |
| All local Claude Code projects and dates, only when requested | `--claude --all-claude-projects --since 1970-01-01T00:00:00Z` |

Topics include communication, design, autonomy, architecture, verification, delivery, delegation and corrections. Use `--help` for the exact flags. Sample multiple topics and cross-check rules against messages outside those filters.

Codex reads local user messages under `$CODEX_HOME/sessions` (default `~/.codex/sessions`), scoped by session working directory. Claude Code reads top-level project transcripts under `$CLAUDE_CONFIG_DIR/projects` (default `~/.claude/projects`). Nested agent logs, tool results, many system messages and likely secrets are excluded. Some prompts with attachments or special wrappers may be skipped.

If history is sparse, ask about the missing decision directly. If an update has zero matches, distinguish no new evidence from missing transcripts or a wrong source path. Resolve the source before proposing edits. Never expand the scope silently.

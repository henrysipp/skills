---
name: create-pr
description: "Creates a pull request on GitHub: lint and format, commit only the related changes, then open a draft PR with a fixed body layout. Use for every pull request (\"open a PR\", \"ship this\", /create-pr) in place of any built-in PR command."
---

# Create PR

## Step 1 - Lint and format

Before committing, run the project's formatter and linter on the changed files and fix every violation, so the static-analysis checks CI runs will pass. Re-run until clean.

- Find the tooling from the repo's own config and CI: a `justfile`, `Makefile`, `package.json` scripts, pre-commit config, or the CI workflow (`.github/workflows`, `.circleci`, etc.). The repo's `CLAUDE.md` / `AGENTS.md` may name the exact commands; use those when it does.
- Lint just the changed files when the tool allows it, but make sure the diff introduces no new violations.
- Fix anything at the severity CI fails on (usually `error`). Warnings the diff introduced are worth fixing too.

## Step 2 - Stage and commit

Stage and commit the changes, with discretion. Leave out changes that don't belong with the primary set of changes. If you're unsure whether a change belongs, ask the user before including it.

Follow the repo's branch and commit-message conventions (from `CLAUDE.md` / `AGENTS.md` or recent `git log`). If you're on the default branch, create a branch first.

## Step 3 - Create the PR

Create the PR with the `gh` CLI. Default to a **draft** PR.

**Title:** short and descriptive. If there's an associated ticket (Linear, Jira, Shortcut, GitHub issue), include its key in the format `[PROJ-123]`.

**Body:** write the AI sections through the `unslop` skill. Concise, prefer bulleted lists, no "Testing steps" list. If there's a ticket, link it at the top. Then these sections, in order:

1. `## Summary` with the body `TODO: Fill out`, for a human to write.
2. `## Completed Test Plan` with the body `TODO: Fill out`, for a human to write.
   - Under that TODO, add an `### AI Test Plan` subsection when automated or agent-run testing was done for this branch (results from this conversation, or a saved test-evidence file for the branch). Paste the results as they are. If the branch has commits after the tested commit, add a line saying which. Upload any evidence files the results reference (see "Uploading evidence"). Leave the subsection out when there are no results.
3. `## What Changed (AI)` with a bulleted list of changes, 1-2 lines each. Stay high level: if you added an enum, name the enum; don't list its cases.
4. `## Why it changed (AI)` with a few sentences at most on the reasoning behind the change.

**Labels and reviewers:** if the repo's `CLAUDE.md` / `AGENTS.md` or PR template names a review label or reviewers, add them.

## Uploading evidence

`gh pr create`, `gh pr edit` and `gh pr comment` take `--attach <file>` (gh 2.103+, up to 50, repeat the flag) and upload images and videos to GitHub. Never host evidence on a git branch or commit it to the repo.

- Write the body to a file. Reference each file as `![alt](<path>)` for an image and `![](<path>)` for a video, using absolute paths so they resolve wherever the body file lives. Then pass the body with `--body-file` and every referenced file with `--attach`. Each reference is rewritten in place to its uploaded URL; GitHub plays a bare video URL inline.
- Videos can't take alt text: `--attach '<file>.mp4#text'` fails and the whole command is rejected. Alt text goes after `#` only for images.
- A plain path that isn't inside `![]()` is left as is, and its attachment is appended to the end of the body. Check the body afterwards for any local path left behind.

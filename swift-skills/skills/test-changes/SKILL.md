---
name: test-changes
description: QA the current branch in the iOS Simulator. Drives the app through the changed flows, watches SwiftData writes, and records a video or screenshot as PR evidence.
disable-model-invocation: true
argument-hint: "[what to test]"
allowed-tools: Bash(*/test-changes/scripts/check-environment.sh), Bash(*/test-changes/scripts/record.sh *), Bash(*/test-changes/scripts/swiftdata.sh *), Bash(*/test-changes/scripts/device-interaction-skill.sh), Bash(xcrun simctl list:*), Bash(xcrun simctl listapps:*), mcp__Claude_Code_iOS_Simulator__control, mcp__xcode__DeviceInteractionSynthesize
---

# Test changes

What to test: $ARGUMENTS

`check-environment.sh`, `record.sh`, `swiftdata.sh`, and `device-interaction-skill.sh` live in
`${CLAUDE_SKILL_DIR}/scripts/`. Call them by that absolute path from the repo root, e.g.
`${CLAUDE_SKILL_DIR}/scripts/swiftdata.sh changes`. Evidence lands in
`.claude/test-evidence/<branch>/`, which is gitignored. Every script targets the first booted
simulator; when more than one is booted, prefix each call with `SIM_UDID=<udid>`.

## 1. Plan

If no arguments were given, work out the scope from `git diff main...HEAD`, uncommitted changes,
and the Linear ticket if the branch names one. Write a short plan and share it before starting:

- The flow to drive, step by step.
- What the UI should show after each step.
- Which SwiftData entities each step should insert, update, or delete.
- The evidence: a screenshot when the change is one screen's appearance, a video for anything with
  steps, navigation, or state changes.

## 2. Simulator

Use the booted simulator that already has FieldApp installed and a signed-in user
(`xcrun simctl list devices booted`, then `xcrun simctl listapps <udid> | grep com.homebound.FieldApp`).
Don't create a new simulator: a fresh one can't sign in. If the app shows the sign-in screen, stop
and ask the user to sign in. Never type credentials.

## 3. Build, install, and control

Use whichever tools this session has.

### Claude desktop app: `mcp__Claude_Code_iOS_Simulator__control`

1. `attach` to the simulator first so the user can watch.
2. Build with `mcp__Claude_Code_iOS_Simulator__build`: `workspace_path` is the absolute path to this
   checkout's `FieldApp.xcworkspace`, `scheme` is `FieldApp`, `device` is the UDID. Poll
   `build_status` until it returns the `.app` path, then `launch` it.
3. Drive with `screenshot`, `tap`, `swipe`, and `text`. Tap coordinates are points, taken from the
   latest screenshot.
4. A screenshot taken right after an action can still show the previous frame. Take another
   screenshot before deciding an action failed, and never repeat `text` until a settled
   screenshot shows the field empty, or the text lands twice.

### Terminal: Xcode's `mcp__xcode__DeviceInteraction*` tools

These come from the `xcode` server in `.mcp.json` and need Xcode running.

1. Run `device-interaction-skill.sh`. It exports Apple's agent skills for the installed
   Xcode (once per Xcode build) and prints the path to `device-interaction/SKILL.md`. Read it.
2. `DeviceInteractionStartWorkspaceSession` with `workspaceIdentifier` set to the absolute path of
   this checkout's `FieldApp.xcworkspace` and `deviceIdentifier` set to the UDID. Pass the path,
   not an id from `XcodeListWorkspaces`: Xcode often has other worktrees open.
3. `DeviceInteractionInstallAndRun` builds and launches the app.
4. Xcode requires a subagent to perform the interactions. Spawn one general-purpose agent and give
   it the session key, the SKILL.md path to read first, the plan, the `swiftdata.sh` commands from
   step 6, and ask for a per-step pass or fail with screenshot paths. Run step 4 before spawning it. Recording stays with you:
   start it before spawning the agent and stop it after the agent reports.
5. `DeviceInteractionEndSession` when done.

If neither tool set is available, stop and tell the user. In the terminal, the `xcode` MCP server
may need approving (`/mcp`), and Xcode must be running.

## 4. Confirm the app isn't on production

Once the app has launched, and before the first interaction, run `check-environment.sh`. It reads
the environment the app has selected on this simulator.

- `DEV` or `QA` (exit 0): continue.
- `PROD` (exit 1): stop. Don't interact with the app and don't switch environments yourself. Tell
  the user, and wait for them to switch to DEV or QA and sign in.
- Not set (exit 2): the build configuration decides. Continue only if you installed a Debug build
  in step 3, which runs on DEV. Otherwise stop and ask.

Run it again after anything that sends the app back to the sign-in screen, where the environment
can change.

## 5. Baseline

Navigate to the screen where the flow starts, then mark the SwiftData baseline with
`swiftdata.sh mark`.

## 6. Run the flow

- **Video:** `record.sh start "<short name>"` right before the first step and `record.sh stop`
  right after the last. Pause about a second on each result so a reviewer
  can see it. Keep each video to one flow.
- **Screenshot:** `record.sh screenshot "<name>"` once the screen shows the state to prove.
  Screenshots from the control tools stay in context; only this script writes evidence files.
- **After each step**, compare the UI to the plan and check what was written:
  - `swiftdata.sh changes` lists every insert, update, and delete since the baseline.
  - `swiftdata.sh row <Entity> <pk>` prints a row's current values.
  - `swiftdata.sh mark` again to scope the next step's diff.
  - `swiftdata.sh sql "<query>"` for anything else. Tables are `Z<ENTITY>`, columns `Z<PROPERTY>`.
  - For flows where sync lands later, run `swiftdata.sh watch` in the background and read its
    output at the end.

`changes` reports rows, not columns, and it includes background sync. Separate those writes from
the ones the step caused by entity and time.

The simulator talks to the DEV or QA backend, so changing data is expected. Ask before anything that
reaches real people, like sending a message or email to a trade partner.

If a step fails, take a screenshot, stop the recording, and report. Don't change code unless the user
asks.

## 7. Report

- Each step with pass or fail and what was seen.
- SwiftData writes observed against those expected.
- Evidence file paths. In the desktop app, also send them with `SendUserFile`.

Also write the results to `.claude/test-evidence/<branch>/test-plan.md`, overwriting any earlier
run. `/hb-create-pr` puts this file in the PR's "AI Test Plan" section, so keep it in this shape:

```markdown
Tested at `<git rev-parse --short HEAD>` on <simulator name>, <environment>.

- **Pass** <step>: <what was seen>
- **Fail** <step>: <what went wrong>

**SwiftData:** <writes observed, and whether they match the plan>

**Evidence:**

![](<file>.mp4)

![<what the screenshot shows>](<file>.png)
```

Reference each file by its name in this folder, as above. `/hb-create-pr` uploads them with
`gh --attach` and swaps the references for the uploaded URLs. GitHub plays `.mp4`
up to 10 MB (100 MB on paid plans). Shrink a larger video with
`avconvert -s <in>.mp4 -p Preset1280x720 -o <out>.mp4`.

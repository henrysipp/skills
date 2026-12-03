---
name: prune-agent-docs
description: "Audit the agent-facing text in a repo (AGENTS.md, CLAUDE.md, skills, cursor rules, spec docs), turn every enforceable rule into a lint, type or test, then run a blinded ablation eval to keep only the prose that measurably helps. Use for 'prune our agent docs', 'is AGENTS.md worth it', or 'do these skills actually help'."
disable-model-invocation: true
---

# Prune agent docs

Replace as much agent-facing prose as possible with code that enforces it, then prove with an eval which of the remaining text earns its context window. Prose that nothing measures is a guess, and a rule a lint can catch doesn't need to be in the prompt.

## 1. Inventory

List every agent-facing text file with its byte size: `AGENTS.md`, `CLAUDE.md`, `.cursor/rules`, skills, and architecture or spec markdown that agents get pointed at. Split each file into claims and put each claim in one bucket.

- **Restates code or types.** Delete it.
- **Mechanically enforceable.** Turn it into a lint rule, compiler check, typed API or test, then delete the prose.
- **Judgment call.** Keep it only if it's short and nothing automated can catch it.

Hand back the inventory as a table of file, bytes and claim counts per bucket before changing anything.

## 2. Prune and enforce

Land the checks before you delete the prose they replace, and make sure each new check fails on a deliberate violation so you know it's live. Wire them into CI. Then delete the dead prose and cut the root instructions down to what the checks can't catch.

## 3. Blinded ablation eval

Run this before keeping any of the remaining instructions or skills.

1. Pick one or two real tasks from the repo's history that have an objective rubric, plus probe tests that stress the parts the docs claim to help with. Write the rubric and probes before any run.
2. Write down the prune rule before running anything and don't change it afterwards. A good default is to drop the larger text set unless its median score beats the smaller set by at least 2 points.
3. Set up three conditions on clean commits that differ only in the text under test:
   - **A:** the full current instructions and skills
   - **B:** domain-only instructions
   - **C:** minimal root instructions with no skills or extra docs
4. Run 3 fresh replicates per condition, each in its own clean checkout with no shared session or memory, using a headless run like `claude -p` or `codex exec`. Save every transcript.
5. Audit the transcripts for leaks. Check which doc files each run actually opened, separate from what was only sitting in the system prompt, and that no run could see another condition's text through a global config, memory or plugin cache.
6. Grade blind. Strip branch names, SHAs, condition labels and agent notes, shuffle the outputs, and have a different model than the one under test grade the diffs and built artifacts against the rubric. Run the probe tests against each artifact too, and report both scores.

## 4. Report and delete

- **Scorecard:** median and spread per condition per task, with the judge and probe scores side by side.
- **Never opened:** docs and skills that no run read.
- **Helped or hurt:** where extra text changed the outcome, with the transcript line that shows it.
- **Deleted:** everything that failed the pre-registered prune rule, deleted in the same change.

Turn any failure that showed up in more than one run into a test or lint, not new prose. Write the report through the `unslop` skill.

**Reply:** the scorecard, what you deleted, and the checks you added.

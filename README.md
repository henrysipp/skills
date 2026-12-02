# skills

Skills packaged as plugins, installable in Claude Code, Codex, and Cursor from
this repo. `swift-skills` holds the Swift/SwiftUI work; `general-skills` holds
language-agnostic ones.

## Install

Claude Code:

```
/plugin marketplace add henrysipp/skills
/plugin install swift-skills@henry-skills
/plugin install general-skills@henry-skills
```

Codex:

```
codex plugin marketplace add henrysipp/skills
codex plugin add swift-skills@henry-skills
codex plugin add general-skills@henry-skills
```

Cursor: import the repo as a team marketplace (it reads
`.cursor-plugin/marketplace.json`), or for local dev copy the plugin dir into
`~/.cursor/plugins/local/`.

Local checkout works too — point `marketplace add` at the repo path instead of
`owner/repo`. Installs are cached copies either way; pull updates with
`/plugin marketplace update` (Claude) or `codex plugin marketplace upgrade`.

## Layout

```
<plugin>/                         a plugin at the repo root, shared verbatim by all three tools
  .claude-plugin/plugin.json      Claude plugin manifest
  .codex-plugin/plugin.json       Codex plugin manifest
  .cursor-plugin/plugin.json      Cursor plugin manifest
  skills/<name>/
    SKILL.md                      Claude/Cursor read this (frontmatter: name, description)
    agents/openai.yaml            Codex reads this (display_name, default_prompt)
    references/                   supporting docs the skill loads on demand
  agents/<name>.md                subagents (Claude/Cursor; frontmatter: name, description, tools)

.claude-plugin/marketplace.json   Claude marketplace catalog
.agents/plugins/marketplace.json  Codex marketplace catalog
.cursor-plugin/marketplace.json   Cursor marketplace catalog
```

Each plugin gets its own top-level dir, the same way cursor/plugins lays out
pstack and friends. Codex refuses a repo-root plugin and its installer skips
symlinks, so every plugin dir holds the real skill content.

## Updating skills

Edit under `<plugin>/skills/`, bump `version` in that plugin's three
plugin.json manifests, commit. Consumers pick it up on their next marketplace
update. Installed copies live in each tool's plugin cache — edits there are
lost on update, so always change the repo, not the cache.

## Portability notes

- **Skills** map cleanly to all three tools; the only per-tool difference is
  the small `openai.yaml` shim (derivable from the SKILL.md frontmatter).
- **Subagents** work in Claude and Cursor. Claude auto-discovers the plugin's
  `agents/` dir, and listing them in the manifest's `agents` field actually
  stops them loading, so leave it out. Cursor needs `"agents": "./agents/"` in
  its manifest.
  Codex has no subagent primitive, so a skill that dispatches one should tell
  Codex to read the agent file and run it inline.
- **Cursor** reads SKILL.md natively (Cursor 2.4+); plugin manifest support
  landed in 2.5.

"""Print short user messages from scoped Codex history or explicitly requested Claude Code history."""
import argparse
from datetime import datetime, timedelta, timezone
import json
import os
from pathlib import Path
import re
import subprocess
import sys


def instant(value):
    date = datetime.fromisoformat(value.replace("Z", "+00:00"))
    if date.tzinfo is None:
        raise ValueError("Include a timezone in --since")
    return date


def eligible(meta, roots):
    if meta.get("thread_source") not in (None, "user"):
        return False
    if meta.get("source") not in ("cli", "vscode", "appServer", None):
        return False
    cwd = meta.get("cwd")
    if not isinstance(cwd, str) or not Path(cwd).is_absolute():
        return False
    path = Path(cwd).resolve()
    return any(path == root or root in path.parents for root in roots)


def excerpt(text):
    text = text.strip()
    if text.startswith((
        "<", "# AGENTS.md", "# Files ", "# Response annotations", "# Context from my IDE",
        "[Request interrupted", "[Image:", "[Orca:", "Task (from the session",
        "This session is being continued", "You are a coding agent",
    )):
        return ""
    if re.search(r"(?i)password|secret|api[_ -]?key|bearer |token\b|PRIVATE KEY|gh[pousr]_|github_pat_|sk-[\w-]{12}", text):
        return ""
    text = re.sub(r"https?://\S+|[\w.+-]+@[\w.-]+|/Users/[^/\s]+|[\w-]{36,}", "[redacted]", text)
    return " ".join(text.split())[:280]


def codex_messages(file, roots, since):
    with file.open(encoding="utf-8") as lines:
        first = json.loads(next(lines, "{}"))
        if first.get("type") != "session_meta" or not eligible(first["payload"], roots):
            return
        in_scope = True
        for line in lines:
            try:
                item = json.loads(line)
                if item.get("type") == "session_meta":
                    return
                if item.get("type") == "turn_context":
                    context = item.get("payload")
                    if isinstance(context, dict) and "cwd" in context:
                        in_scope = eligible({"cwd": context["cwd"]}, roots)
                    continue
                if not in_scope or item.get("type") != "response_item":
                    continue
                payload = item["payload"]
                if payload.get("type") != "message" or payload.get("role") != "user":
                    continue
                when = instant(item["timestamp"])
                if when <= since:
                    continue
                for part in payload["content"]:
                    if part.get("type") == "input_text":
                        value = excerpt(part["text"])
                        if value:
                            yield when, value
            except (ValueError, TypeError, KeyError, AttributeError):
                continue


def claude_messages(file, roots, since):
    with file.open(encoding="utf-8") as lines:
        for line in lines:
            try:
                item = json.loads(line)
                if item.get("type") != "user" or item.get("isMeta") or item.get("isSidechain") or item.get("isCompactSummary"):
                    continue
                if roots and not eligible({"cwd": item.get("cwd")}, roots):
                    continue
                when = instant(item["timestamp"])
                if when <= since:
                    continue
                content = item["message"]["content"]
                if isinstance(content, str):
                    content = [{"type": "text", "text": content}]
                for part in content:
                    if part.get("type") == "text":
                        value = excerpt(part["text"])
                        if value:
                            yield when, value
            except (ValueError, TypeError, KeyError, AttributeError):
                continue


TOPICS = {
    "communication": r"brief|concise|shorter|too much|dumb .*down|plain english|explain|tone",
    "design": r"show me|diagram|mock.?up|call site|snippet|example|before (we|you)|options",
    "autonomy": r"ask me|pause|wait|go ahead|approval|confirm|don't (build|write)|first",
    "architecture": r"simple|abstraction|module|native|dependenc|source of truth|duplicat|persist|schema",
    "verification": r"verify|repro|test|check|screenshot|simulator|run it|on my (phone|iphone)",
    "delivery": r"commit|push|branch|worktree|merge|pull request|\bpr\b|deploy",
    "delegation": r"sub.?agent|parallel|delegate|model choice",
    "corrections": r"\b(no|stop|actually|instead|prefer|always|never)\b|don.t|too much|why did|shouldn.t",
}


def report(rows):
    start = min((when for when, _, _ in rows), default=None)
    end = max((when for when, _, _ in rows), default=None)
    print(json.dumps({"first": str(start.date()) if start else None,
                      "last": str(end.date()) if end else None,
                      "sessions": len({number for _, number, _ in rows}), "excerpts": len(rows)}))
    for name, pattern in TOPICS.items():
        matches = [(when, number) for when, number, value in rows if re.search(pattern, value, re.I)]
        if matches:
            print(json.dumps({"topic": name, "sessions": len({n for _, n in matches}),
                              "days": len({d.date() for d, _ in matches}), "hits": len(matches)}))


def last_edit(path):
    file = path.expanduser().resolve(strict=True)
    if not file.is_file() or file.name != "SKILL.md":
        raise ValueError("Supply the source SKILL.md")
    try:
        def git(*args):
            return subprocess.check_output(["git", "-C", str(file.parent), *args, "--", file.name],
                                           text=True, stderr=subprocess.DEVNULL).strip()
        if not git("status", "--porcelain"):
            stamp = git("log", "-1", "--format=%cI")
            if stamp:
                return instant(stamp)
    except (FileNotFoundError, subprocess.CalledProcessError):
        pass
    return datetime.fromtimestamp(file.stat().st_mtime, timezone.utc)


def main():
    parser = argparse.ArgumentParser(description=__doc__ + " Defaults to a counts-only report. Use --limit, --topic or --match to see excerpts.")
    parser.add_argument("--claude", action="store_true", help="Use Claude Code instead of Codex")
    scope = parser.add_mutually_exclusive_group(required=True)
    scope.add_argument("--all-claude-projects", action="store_true", help="All Claude Code projects, only with explicit permission")
    scope.add_argument("--root", type=Path, action="append", default=[], help="Workspace root. Repeat for each authorized workspace.")
    window = parser.add_mutually_exclusive_group()
    window.add_argument("--since", type=instant, help="Exclusive ISO timestamp with timezone")
    window.add_argument("--update", type=Path, help="Start after the last edit to a source SKILL.md")
    parser.add_argument("--topic", choices=TOPICS, help="Filter excerpts by topic")
    parser.add_argument("--limit", type=int, help="Maximum excerpts, sampled across sessions")
    parser.add_argument("--report", action="store_true", help="Dates and topic counts without text")
    parser.add_argument("--match", type=re.compile, help="Optional case-sensitive regex, e.g. '(?i)verify'")
    parser.add_argument("--summary", action="store_true", help="Print only total counts on stderr")
    args = parser.parse_args()
    if args.limit is not None and args.limit < 1:
        parser.error("--limit must be positive")
    if args.update:
        try:
            args.since = last_edit(args.update)
        except (ValueError, OSError) as error:
            parser.error(str(error))
    if not args.since:
        args.since = datetime.now(timezone.utc) - timedelta(days=28)
    topic = re.compile(TOPICS[args.topic], re.I) if args.topic else None
    roots = [path.expanduser().resolve() for path in args.root]
    if any(not root.is_dir() or root in (Path.home(), Path(root.anchor)) for root in roots):
        parser.error("Choose an existing workspace directory below the filesystem or home root")
    if args.all_claude_projects and not args.claude:
        parser.error("--all-claude-projects requires --claude")
    if args.claude:
        sessions = Path(os.environ.get("CLAUDE_CONFIG_DIR") or Path.home() / ".claude") / "projects"
        read = claude_messages
        pattern = "*/*.jsonl"
    else:
        sessions = Path(os.environ.get("CODEX_HOME") or Path.home() / ".codex") / "sessions"
        read = codex_messages
        pattern = "**/*.jsonl"
    if not sessions.is_dir():
        parser.error("No local sessions directory found")
    rows = []
    seen = set()
    count = 0
    scanned = 0
    skipped = 0
    sessions = sessions.resolve()
    for number, file in enumerate(sorted(sessions.glob(pattern)), 1):
        try:
            if file.is_symlink() or sessions not in file.resolve().parents or file.stat().st_mtime <= args.since.timestamp():
                continue
            scanned += 1
            matched = False
            for when, value in read(file, roots, args.since):
                if args.match and not args.match.search(value):
                    continue
                if topic and not topic.search(value):
                    continue
                key = when, value
                if key in seen:
                    continue
                seen.add(key)
                matched = True
                rows.append((when, number, value))
            count += int(matched)
        except (OSError, ValueError, KeyError, TypeError, AttributeError):
            skipped += 1
    total = len(rows)
    if args.report or not (args.topic or args.match or args.limit or args.summary):
        report(rows)
    elif not args.summary:
        rows.sort()
        if args.limit and len(rows) > args.limit:
            by_session = {}
            for row in rows:
                by_session.setdefault(row[1], []).append(row)
            ordered = []
            while by_session and len(ordered) < args.limit:
                batch = sorted(group.pop() for group in by_session.values())
                slots = args.limit - len(ordered)
                if len(batch) > slots:
                    # Span the time window even when there are more sessions than slots.
                    batch = [batch[i * (len(batch) - 1) // (slots - 1)]
                             for i in range(slots)] if slots > 1 else batch[-1:]
                ordered.extend(batch)
                by_session = {n: group for n, group in by_session.items() if group}
            rows = sorted(ordered)
        for when, number, value in rows:
            print(json.dumps([when.date().isoformat(), number, value], ensure_ascii=False))
    print(f"{total} matching excerpts from {count} sessions. {scanned} files checked, {skipped} unreadable. Since {args.since.isoformat()}.", file=sys.stderr)


if __name__ == "__main__":
    main()

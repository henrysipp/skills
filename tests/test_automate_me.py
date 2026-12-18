import json
import os
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest

SCRIPT = Path(__file__).resolve().parents[1] / "general-skills/skills/automate-me/scripts/history.py"
CUTOFF = "2026-01-01T00:00:00Z"
NOW = "2026-01-02T00:00:00Z"


def message(text, when=NOW, role="user"):
    return {"timestamp": when, "type": "response_item", "payload": {
        "type": "message", "role": role, "content": [{"type": "input_text", "text": text}]}}


class HistoryTests(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.base = Path(tmp.name)
        self.project = self.base / "project"
        self.project.mkdir()
        self.claude = self.base / "projects" / "test"
        self.claude.mkdir(parents=True)
        self.codex = self.base / "sessions"
        self.codex.mkdir()

    def session(self, name, *rows, root=None, source="user"):
        header = {"type": "session_meta", "payload": {
            "cwd": str(root or self.project), "source": "vscode", "thread_source": source}}
        (self.codex / (name + ".jsonl")).write_text("".join(json.dumps(r) + "\n" for r in (header, *rows)))

    def invoke(self, *args, scoped=True, success=True, since=CUTOFF):
        env = dict(os.environ, CODEX_HOME=str(self.base), CLAUDE_CONFIG_DIR=str(self.base))
        cmd = [sys.executable, str(SCRIPT), *args]
        if since:
            cmd.extend(["--since", since])
        if scoped:
            cmd.extend(["--root", str(self.project)])
        result = subprocess.run(cmd, capture_output=True, env=env, text=True)
        self.assertEqual(result.returncode == 0, success, result.stderr)
        return result.stdout

    def test_scope_and_cutoff(self):
        self.session("one", message("keep"), message("old", CUTOFF), root=self.project / "subdir")
        self.session("two", message("other"), root=self.base / "project-2")
        self.session("three", message("bot"), source="guardian_review")
        self.session("four", message("keep"))
        self.assertEqual([json.loads(line)[2] for line in self.invoke("--limit", "5").splitlines()], ["keep"])

    def test_changing_workspaces(self):
        def move(path):
            return {"type": "turn_context", "payload": {"cwd": str(path)}}
        self.session("one", message("first"), move(self.base / "project-2"),
                     message("private"), move(self.project), message("back"))
        rows = self.invoke("--limit", "5").splitlines()
        self.assertEqual({json.loads(line)[2] for line in rows}, {"first", "back"})

    def test_untrusted_records(self):
        self.session("one", message("No", role="assistant"), message("<environment_context>"),
                     message("api_key=unsafe"), message("Yes https://example.com"), message("No", role="developer"))
        with (self.codex / "one.jsonl").open("a") as file:
            file.write("partial")
        self.assertEqual(json.loads(self.invoke("--limit", "5"))[2], "Yes [redacted]")

    def test_claude(self):
        def event(text, cwd=self.project, **extra):
            return dict(type="user", timestamp=NOW, cwd=str(cwd), message={"content": text}, **extra)
        rows = [event("plain"), event("other", self.base), event("hidden", isMeta=True),
                event("bot", isSidechain=True), event([{"type": "text", "text": "block"},
                                                       {"type": "tool_result", "text": "hidden"}])]
        (self.claude / "one.jsonl").write_text("".join(json.dumps(r) + "\n" for r in rows))
        scoped = self.invoke("--claude", "--limit", "5")
        self.assertEqual({json.loads(line)[2] for line in scoped.splitlines()}, {"plain", "block"})
        self.assertIn("other", self.invoke("--claude", "--all-claude-projects", "--limit", "5", scoped=False))
        self.assertEqual("", self.invoke("--claude", "--summary"))

    def test_report_and_interview(self):
        self.session("one", message("Show me the call site"), message("Show me the schema"))
        self.session("two", message("Show me the mockup"), message("PR please"))
        report = self.invoke()
        self.assertNotIn("mockup", report)
        topics = {row.get("topic"): row for row in map(json.loads, report.splitlines())}
        self.assertEqual(topics["design"]["sessions"], 2)
        self.assertEqual(topics["delivery"]["hits"], 1)
        sample = self.invoke("--topic", "design", "--limit", "2")
        self.assertEqual(len({json.loads(row)[1] for row in sample.splitlines()}), 2)

    def test_update_and_empty_window(self):
        self.session("one", message("new"), message("old", CUTOFF))
        mode = self.project / "SKILL.md"
        mode.write_text("Existing mode")
        os.utime(mode, (1767225601, 1767225601))
        output = self.invoke("--update", str(mode), "--limit", "3", since=None)
        self.assertEqual(json.loads(output)[2], "new")
        self.assertEqual(json.loads(self.invoke(since=NOW))["sessions"], 0)

    def test_invalid_scope(self):
        self.invoke(scoped=False, success=False)
        self.invoke("--all-claude-projects", scoped=False, success=False)
        self.invoke("--root", "/", scoped=False, success=False)
        self.invoke("--since", "2026-01-01", since=None, success=False)


if __name__ == "__main__":
    unittest.main()

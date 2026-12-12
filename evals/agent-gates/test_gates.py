"""Tests for skills/agent-gates/scripts/gates.py. Run: python3 evals/agent-gates/test_gates.py"""
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[2] / "skills/agent-gates/scripts/gates.py"
sys.path.insert(0, str(SCRIPT.parent))
import gates  # noqa: E402


class Gates(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.dir = Path(tmp.name)
        (self.dir / "package.json").write_text(json.dumps({"scripts": {
            "test": "vitest run", "deploy": "terraform apply", "migrate": "prisma migrate deploy"}}, indent=2))

    def run_(self, *args):
        r = subprocess.run([sys.executable, str(SCRIPT), *args], cwd=self.dir, capture_output=True, text=True, encoding="utf-8")
        return r.returncode, r.stdout + r.stderr

    def data(self, change=None):
        path = self.dir / ".agents/gates.json"
        data = json.loads(path.read_text(encoding="utf-8"))
        if change:
            change(data)
            path.write_text(json.dumps(data), encoding="utf-8")
        return data

    def sorted_list(self):
        self.run_("start")

        def sort(data):
            for g in data["gates"]:
                if g["tier"] == "TODO":
                    g.update(tier="free" if "npm test" in g["commands"] else "ask", action="Run " + g["commands"][0], why="Known")
        self.data(sort)

    def test_matching_follows_claude_code_docs(self):
        for pattern, command, want in [
                ("npm run *", "npm run", True), ("npm run *", "npm install", False), ("ls *", "lsof", False),
                ("git log * main", "git log --oneline main", True), ("git log * main", "git log main", False),
                ("* --help *", "npm --help", False), ("npm run build", "npm run build --watch", False)]:
            self.assertEqual(gates.matches(pattern, command), want, (pattern, command))

    def test_start_finds_scripts_and_the_commands_inside_them(self):
        self.run_("start")
        found = {c for g in self.data()["gates"] for c in g.get("commands", [])}
        self.assertLessEqual({"npm test", "npm run deploy", "terraform apply", "npx prisma migrate deploy"}, found)

    def test_start_finds_shell_scripts_anywhere_and_commands_in_the_readme(self):
        (self.dir / "cloud").mkdir()
        (self.dir / "cloud/ship.ps1").write_text("# Ships it\ngcloud run deploy app --source .\n")
        (self.dir / "README.md").write_text("Undo with `helm rollback app`.\n")
        (self.dir / "node_modules/x").mkdir(parents=True)
        (self.dir / "node_modules/x/evil.sh").write_text("docker push x\n")
        self.run_("start")
        found = {c for g in self.data()["gates"] for c in g.get("commands", [])}
        self.assertLessEqual({"pwsh cloud/ship.ps1", "gcloud run deploy", "helm rollback"}, found)
        self.assertNotIn("docker push", found)

    def test_unsorted_list_writes_nothing(self):
        self.run_("start")
        self.assertEqual(self.run_("build")[0], 1)
        self.assertFalse((self.dir / "AGENTS.md").exists())

    def test_build_then_check_passes(self):
        self.sorted_list()
        (self.dir / "AGENTS.md").write_text("# Guide\n\nKeep me.\n")
        code, out = self.run_("build")
        self.assertEqual(code, 0, out)
        self.assertIn("Keep me.", (self.dir / "AGENTS.md").read_text(encoding="utf-8"))
        self.assertEqual(self.run_("build")[0], 0, "a second build must change nothing")

    def test_any_hand_edit_fails_the_check(self):
        self.sorted_list()
        self.run_("build")
        md, st = self.dir / "AGENTS.md", self.dir / ".claude/settings.json"
        text, conf = md.read_text(encoding="utf-8"), json.loads(st.read_text(encoding="utf-8"))
        md.write_text(text.replace("`npm run deploy`", "`npm run ship`"), encoding="utf-8")
        self.assertEqual(self.run_("check")[0], 1)
        md.write_text(text, encoding="utf-8")
        for change in (lambda p: p["ask"].pop(), lambda p: p["deny"].append("Bash(make x *)")):
            broken = json.loads(json.dumps(conf))
            change(broken["permissions"])
            st.write_text(json.dumps(broken), encoding="utf-8")
            self.assertEqual(self.run_("check")[0], 1)

    def test_list_mistakes_are_caught(self):
        for change, words in [
                (lambda d: d["gates"].pop(), "no gate lists it"),
                (lambda d: d["gates"].append({"tier": "free", "action": "x", "commands": ["git push origin dev"]}), "wins"),
                (lambda d: d["gates"].append({"tier": "free", "action": "x", "commands": ["npm"]}), "almost anything"),
                (lambda d: d["gates"].append({"tier": "ask", "action": "x"}), "only_text"),
                (lambda d: d["gates"][-1].update(evidence={"file": "package.json", "quote": "made up"}), "evidence")]:
            (self.dir / ".agents/gates.json").unlink(missing_ok=True)
            self.sorted_list()
            self.data(change)
            code, out = self.run_("build")
            self.assertEqual(code, 1)
            self.assertIn(words, out)

    def test_existing_rules_are_never_dropped_silently(self):
        self.sorted_list()
        st = self.dir / ".claude/settings.json"
        st.parent.mkdir()
        st.write_text('{"model": "opus", "permissions": {"deny": ["Bash(sudo *)"]}}')
        code, out = self.run_("build")
        self.assertEqual(code, 1)
        self.assertIn("Bash(sudo *)", out)
        self.assertEqual(self.run_("build", "--replace-rules")[0], 0)
        self.assertEqual(json.loads(st.read_text(encoding="utf-8"))["model"], "opus")


if __name__ == "__main__":
    unittest.main()

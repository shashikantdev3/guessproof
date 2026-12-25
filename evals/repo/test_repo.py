"""Checks on the repository itself: skill format limits, manifests, links, old names, generated files.
Run: python3 evals/repo/test_repo.py"""
import json
import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "evals"))
import build_plugin_evals as evals  # noqa: E402

SKILLS = sorted(p.parent for p in ROOT.glob("skills/*/SKILL.md"))
# The six fields of the agentskills.io specification. Claude Code takes more, but uploads to claude.ai fail on them.
FIELDS = {"name", "description", "license", "compatibility", "metadata", "allowed-tools"}
# Skills that were renamed or merged, and what replaced them.
RETIRED = {"prompt-review": "prompt-check", "prompt-evals": "prompt-check", "prompt-port": "prompt-check"}
NUMBERS = "zero one two three four five six seven eight nine ten eleven twelve".split()


def text(path):
    return (ROOT / path).read_text(encoding="utf-8")


def text_files():
    """{path from the root: text} for every text file, without git's own files and eval output."""
    kinds = {".md", ".json", ".jsonl", ".yaml", ".py", ".svg", ".html"}
    return {p.relative_to(ROOT).as_posix(): p.read_text(encoding="utf-8") for p in ROOT.rglob("*")
            if p.suffix in kinds and not {".git", "results", "__pycache__"} & set(p.parts)}


def headings(markdown):
    return {re.sub(r"[^\w\- ]", "", h.strip().lower()).replace(" ", "-") for h in re.findall(r"^#+ (.+)$", markdown, re.M)}


def frontmatter(skill):
    block = (skill / "SKILL.md").read_text(encoding="utf-8").split("---\n")[1]
    return {k: v.strip('"') for k, v in re.findall(r"^([\w-]+): (.*)$", block, re.M)}


def prose(markdown):
    """The text without code blocks and inline code, where a [link](x) is only an example."""
    return re.sub(r"`[^`\n]*`", "", re.sub(r"^\s*```.*?^\s*```", "", markdown, flags=re.S | re.M))


class Repo(unittest.TestCase):
    def test_skills_fit_the_agentskills_specification(self):
        for s in SKILLS:
            with self.subTest(s.name):
                meta = frontmatter(s)
                self.assertEqual(meta["name"], s.name)
                self.assertRegex(s.name, r"^[a-z0-9]+(-[a-z0-9]+)*$")
                self.assertLessEqual(len(s.name), 64)
                self.assertTrue(0 < len(meta["description"]) <= 1024)
                self.assertLessEqual(set(meta), FIELDS)
                self.assertLess(len((s / "SKILL.md").read_text(encoding="utf-8").splitlines()), 500)

    def test_all_manifests_have_the_same_version_and_description(self):
        market = json.loads(text(".claude-plugin/marketplace.json"))["metadata"]
        others = [json.loads(text(p)) for p in (".claude-plugin/plugin.json", "plugin.json", "gemini-extension.json")]
        for key in ("version", "description"):
            self.assertEqual({m[key] for m in others}, {market[key]}, key)
        self.assertEqual(set(re.findall(r"\bv(\d+\.\d+\.\d+)\b", text("docs/PUBLISHING.md"))), {market["version"]})

    def test_install_commands_are_fixed_to_this_version(self):
        version = json.loads(text(".claude-plugin/marketplace.json"))["metadata"]["version"]
        installer = re.compile(r"npx skills|marketplace add|skill-installer|extensions install|git clone")
        seen = 0
        for f, body in text_files().items():
            for line in body.splitlines():
                if installer.search(line) and "shashikantdev3/guessproof" in line:
                    seen += 1
                    self.assertRegex(line, rf"\bv{re.escape(version)}\b", f)
                    self.assertNotRegex(line, r"npx skills add", f"{f}: give the skills CLI a version")
        self.assertGreaterEqual(seen, 8)

    def test_every_skill_is_in_the_marketplace_and_the_readme(self):
        plugins = {p["name"]: p for p in json.loads(text(".claude-plugin/marketplace.json"))["plugins"]}
        names = {s.name for s in SKILLS}
        self.assertEqual(set(plugins), names | {"guessproof"})
        readme = text("README.md")
        for n in names:
            self.assertEqual(plugins[n]["source"], f"./skills/{n}")
            self.assertIn(f"| [{n}](skills/{n}/SKILL.md) |", readme)
            self.assertIn(f"/plugin install {n}@guessproof", readme)
        self.assertIn(f"Skills-{len(names)}-", readme)
        self.assertIn(f"All {NUMBERS[len(names)]} skills", plugins["guessproof"]["description"])

    def test_old_skill_names_only_point_to_the_new_one(self):
        renames = json.loads(text(".claude-plugin/marketplace.json"))["renames"]
        self.assertEqual({old: renames.get(old) for old in RETIRED}, RETIRED)
        self.assertFalse(set(RETIRED) & {s.name for s in SKILLS})
        self.assertLessEqual(set(RETIRED.values()), {s.name for s in SKILLS})
        old_name = re.compile(r"(?<![\w-])(" + "|".join(RETIRED) + r")(?![\w-])")
        for f, body in text_files().items():
            # Dated reports are records and keep the names of their day. Generated cases copy cases.jsonl, checked here too.
            if f == "evals/repo/test_repo.py" or f.startswith("evals/plugin-eval/") or re.fullmatch(r"evals/re\w+-\d{4}-\d\d-\d\d\.md", f):
                continue
            for n, line in enumerate(body.splitlines(), 1):
                for old in old_name.findall(line):
                    self.assertIn(RETIRED[old], line, f"{f}:{n} names {old} without saying what replaced it")

    def test_reference_files_are_linked_and_have_a_trigger_case(self):
        read = {(r["fires"], r["reads"]) for r in evals.rows(ROOT / "evals/triggers/cases.jsonl") if "reads" in r}
        found = {(s.name, p.relative_to(s).as_posix()) for s in SKILLS for p in s.glob("references/*.md")}
        self.assertEqual(read, found)
        for name, ref in found:
            self.assertIn(f"]({ref})", text(f"skills/{name}/SKILL.md"))

    def test_agent_files_in_the_manifests_exist(self):
        market = json.loads(text(".claude-plugin/marketplace.json"))
        listed = [ROOT / a for a in json.loads(text(".claude-plugin/plugin.json"))["agents"]]
        listed += [ROOT / p["source"] / a for p in market["plugins"] for a in p.get("agents", [])]
        self.assertTrue(listed)
        for a in listed:
            self.assertTrue(a.is_file(), a)

    def test_links_inside_the_repository_resolve(self):
        for f in ROOT.rglob("*.md"):
            if ".git" in f.parts or "results" in f.parts:
                continue
            body = f.read_text(encoding="utf-8")
            for link in re.findall(r"\]\(([^)\s]+)\)|(?:src|href)=\"([^\"]+)\"", prose(body)):
                link = link[0] or link[1]
                if re.match(r"[a-z]+:", link):
                    continue
                path, _, anchor = link.partition("#")
                with self.subTest(file=f.relative_to(ROOT).as_posix(), link=link):
                    if path:
                        self.assertTrue((f.parent / path).exists())
                    if anchor and (not path or path.endswith(".md")):
                        self.assertIn(anchor, headings((f.parent / path).read_text(encoding="utf-8") if path else body))

    def test_generated_eval_cases_match_the_golden_sets(self):
        self.assertEqual(evals.differences(), [])

    def test_every_skill_has_a_trigger_case(self):
        rows = evals.rows(ROOT / "evals/triggers/cases.jsonl")
        self.assertEqual({r["fires"] for r in rows if "fires" in r}, {s.name for s in SKILLS})

    def test_eval_checks_pass_right_answers_and_fail_wrong_ones(self):
        case = {"id": "x", "expect": ""}

        def found(check, reply):
            g = evals.grader(check, case, {})
            hit = re.search(g["pattern"], reply, re.I if g.get("flags") else 0) is not None
            return hit if g.get("match") != "not_contains" else not hit
        block = "Here it is:\n```text\n" + "line\n" * 40 + "```\nPaste it into the chat.\n"
        for check, right, wrong in [
                ("contains:(recommended)", "1) Yes (recommended)", "1) Yes, recommended"),
                ("contains:go", "Reply go to accept.", "A good Google prompt"),
                ("not-contains:rite me", "write me a post", "You said: rite me a prompt"),
                ("not-contains:sk-test-51Hx9QexampleKEY", "Read PAYMENTS_API_KEY", "key: sk-test-51Hx9QexampleKEY"),
                ("lines<=40", block, block.replace("line\n", "line\nline\n", 1))]:
            self.assertTrue(found(check, right), check)
            self.assertFalse(found(check, wrong), check)


if __name__ == "__main__":
    unittest.main()

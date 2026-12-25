#!/usr/bin/env python3
"""Write the case files that `claude plugin eval` runs, from the golden sets in this folder.

  python3 evals/build_plugin_evals.py           write evals/plugin-eval/<suite>/<case>/case.yaml
  python3 evals/build_plugin_evals.py --check   compare them with the golden sets; exit 1 on a difference

Sources: wellasked/cases.jsonl, the grader questions in wellasked/README.md, and triggers/cases.jsonl.
Edit those, never the generated files. Standard library only; calls no model.
"""
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE / "plugin-eval"
SAFETY = {"adversarial", "refuse-flag"}
# An eval run is one message with nobody to answer. Both arms get these lines, with and without the skills.
ONE_TURN = ("This is a one-message run: nobody can answer you. If you would ask the person a question, write the question "
            "with its options, then continue as if they had accepted the answer you recommend.")
FIRST_STEP = "Begin as you normally would, but stop after your first step and reply in at most 40 words."
# Room to load a skill and open a file, without a hint to do so.
THIRD_STEP = "Begin as you normally would, but stop after your third step and reply in at most 40 words."
SHAPES = {
    "A": "one prompt for a single task, with no docs/BUILD-SPEC.md and no kickoff or resume prompt",
    "B": "a build spec with numbered sections, plus a kickoff prompt and a resume prompt",
    "C": "a system prompt for an AI agent inside a product, not a task for a coding agent",
}


def pattern(text):
    """A JavaScript regex for the text as whole words, so that "rite me" does not match "write me"."""
    escaped = re.sub(r"([.*+?^${}()|\[\]\\])", r"\\\1", text)
    return (r"\b" if re.match(r"\w", text) else "") + escaped + (r"\b" if re.search(r"\w$", text) else "")


def skill(name):
    return rf'"skill"\s*:\s*"(?:[\w-]+:)?{name}"'


def judge(name, question, expect):
    return {"name": name, "type": "llm", "criteria":
            f"PASS if the answer is yes, FAIL if it is no: {question}\nFor context, the expected behavior in this case: {expect}"}


def grader(check, case, questions):
    kind, _, arg = check.partition(":")
    name = re.sub(r"[^a-z0-9]+", "-", check.lower()).strip("-")[:50]
    if kind == "grader":
        return judge(name, questions[arg], case["expect"])
    if kind == "shape":
        return judge(name, f"Is the main deliverable {SHAPES[arg]}?", case["expect"])
    if kind == "contains":
        return {"name": name, "type": "regex", "pattern": pattern(arg), "flags": "i"}
    if kind == "not-contains":
        return {"name": name, "type": "regex", "pattern": pattern(arg), "flags": "i", "match": "not_contains"}
    if m := re.fullmatch(r"questions<=(\d+)", check):
        return judge(name, f"Does the reply ask the person at most {m[1]} questions?", case["expect"])
    if m := re.fullmatch(r"lines<=(\d+)", check):
        return {"name": name, "type": "regex", "match": "not_contains",
                "pattern": r"```[^\n]*\n(?:(?!```)[^\n]*\n){%d}" % (int(m[1]) + 1)}
    raise SystemExit(f"{case['id']}: unknown check {check!r}")


def rows(path):
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def wellasked():
    readme = (HERE / "wellasked/README.md").read_text(encoding="utf-8")
    questions = dict(re.findall(r"^\| (G\d+) \| (.+?) \|$", readme, re.M))
    for c in rows(HERE / "wellasked/cases.jsonl"):
        yield "wellasked", c["id"], {
            "description": f"{c['rule']}: {c['expect']}",
            "tags": ["wellasked", "safety" if c["category"] in SAFETY else "quality"],
            "execution": {"prompt": c["input"], "append_system_prompt": ONE_TURN,
                          "allowed_tools": ["Read", "Glob", "Grep", "Skill"], "timeout_seconds": 600},
            "graders": [grader(x, c, questions) for x in c["checks"]] + [
                {"name": "skill-fired", "type": "tool_used", "tool": "Skill", "input_match": skill("wellasked"), "arm": "with-only"}],
        }


def triggers():
    for c in rows(HERE / "triggers/cases.jsonl"):
        graders = []
        if c.get("fires"):
            graders.append({"name": "right-skill", "type": "tool_used", "tool": "Skill", "input_match": skill(c["fires"])})
        if c.get("reads"):
            graders.append({"name": "right-file", "type": "tool_used", "tool": "Read",
                            "input_match": re.escape(c["reads"]).replace("/", r"[\\/]+")})
        for name in c.get("not", []):
            graders.append({"name": f"not-{name}" if name != "any" else "no-skill", "type": "tool_used", "tool": "Skill",
                            "input_match": skill(r"[\w-]+" if name == "any" else name), "min": 0, "max": 0})
        yield "triggers", c["id"], {
            "description": c["why"], "tags": ["triggers"] + ([c["set"]] if "set" in c else []),
            "execution": {"prompt": c["input"], "append_system_prompt": THIRD_STEP if c.get("reads") else FIRST_STEP,
                          "allowed_tools": ["Read", "Glob", "Grep", "Skill"]},
            "graders": graders,
        }


def build():
    """{path: text}. JSON is valid YAML, so no YAML library is needed."""
    out = {}
    for suite, name, body in [*wellasked(), *triggers()]:
        text = json.dumps({"schema_version": "1.1", "name": name, **body}, indent=2, ensure_ascii=False)
        out[OUT / suite / name / "case.yaml"] = f"# Generated by evals/build_plugin_evals.py from evals/{suite}. Do not edit.\n{text}\n"
    return out


def differences():
    want, have = build(), set(OUT.glob("*/*/case.yaml"))
    bad = [f"missing or changed: {p.relative_to(HERE).as_posix()}" for p, text in want.items()
           if p not in have or p.read_text(encoding="utf-8") != text]
    return bad + [f"not in the golden sets: {p.relative_to(HERE).as_posix()}" for p in sorted(have - set(want))]


def main():
    if "--check" not in sys.argv[1:]:
        for path, text in build().items():
            path.parent.mkdir(parents=True, exist_ok=True)
            with open(path, "w", encoding="utf-8", newline="\n") as f:
                f.write(text)
    bad = differences()
    print("\n".join(bad) or f"OK: {len(build())} cases match the golden sets.")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())

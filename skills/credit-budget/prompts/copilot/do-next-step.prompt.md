---
description: Do the next unchecked step in PLAN.md, on a cheaper model, then stop.
agent: agent
model: ['Claude Haiku 5.5 (copilot)', 'GPT-6 Luna (copilot)']
tools: ['read', 'search', 'edit', 'execute']
argument-hint: Optional step number; otherwise the first unchecked step
---

Open `PLAN.md` (or the path given below). Do exactly one step: the number given, or the first one still `- [ ]`.

- If the step is marked `(strong model)`, stop and say so. Do not attempt it.
- Read only the files that step names, plus `PLAN.md`. Follow its **Decisions**; do not redesign.
- Make the change, run the step's "done when" check once, and stop.
- If the check passes, tick the step (`- [x]`) and add one line under it: what changed.
- If it fails, do not loop. Leave the step unticked and report the failing lines and what you think is wrong.
- Do not commit, push, delete files or change config.

Start a new chat for the next step: this one is done.

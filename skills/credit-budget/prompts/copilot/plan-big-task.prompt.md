---
description: Plan a large job (a decomposition, a migration, a new module) once on a strong model, as small steps a cheaper model can do one at a time.
agent: agent
model: ['Claude Opus 5.5 (copilot)', 'Claude Sonnet 5.5 (copilot)']
tools: ['read', 'search', 'edit']
argument-hint: The job, the folders it touches, and what done looks like
---

Plan the job described below. Do not change any code; write only the plan file.

1. Read just enough to plan: the folders named below, their entry points and their tests. Do not read the whole repository.
2. Write `PLAN.md` in the repository root (or the path given below) with:
   - **Goal:** one line.
   - **Decisions:** the design choices and the reason for each, in at most 10 lines. Later steps follow these without asking again.
   - **Steps:** a numbered checklist, `- [ ] 1. ...`. Size every step so a cheaper model can do it in one chat: one concern, at most about 3 files, named exactly. For each step give the files, the change, and a "done when" check that can be run (a test, a build, a grep).
   - **Order and risks:** which steps depend on which, and the step most likely to go wrong.
3. Stop and report the number of steps and anything you could not decide.

Mark a step `(strong model)` only if it needs judgment a cheaper model is likely to get wrong. Keep those few.

Job:

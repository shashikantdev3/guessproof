---
description: Fix one failing test from pasted failure output, on a cheaper model.
agent: agent
model: ['Claude Haiku 5.5 (copilot)', 'GPT-6 Luna (copilot)']
tools: ['read', 'search', 'edit', 'execute']
argument-hint: Paste the failing test name and error
---

Fix the failing test described below.

- Read only the files the error points to, plus the test itself.
- Make the smallest change that fixes the cause. Do not change the test unless it is wrong; if you think it is, say why and stop.
- Run that one test once, then stop and report: the change, the result, and anything you could not check.
- Do not push, commit, delete files or change config.

Failure output:

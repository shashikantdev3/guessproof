---
description: Rename a function, class or variable across a folder, on a cheaper model.
agent: agent
model: ['<CHEAP_MODEL>']
tools: ['read', 'search', 'edit', 'execute']
argument-hint: Old name, new name, and the folder to limit it to
---

Rename the symbol given below across the named folder.

- Change definitions, calls, imports and docstrings. Do not change strings that only happen to contain the name; list them instead.
- Run the tests once at the end and report the result.
- Report every file changed. Do not commit or push.

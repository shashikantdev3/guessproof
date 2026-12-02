---
description: Write unit tests for attached code that already works, on a cheaper model.
agent: agent
model: ['Claude Haiku 5.5 (copilot)', 'GPT-6 Luna (copilot)']
tools: ['read', 'search', 'edit', 'execute']
argument-hint: The file or function to test
---

Write unit tests for the attached code, using the test framework the project already uses.

- Cover the normal case, the edge cases (empty, zero, null, very large) and one error case.
- Do not change the code under test.
- Run the new tests once and report the result. If one fails, say whether the test or the code looks wrong, and stop.

# Plan: does the supervisor lower the cost per solved task?

Status: plan only. Nothing has been run and no budget has been spent.

## Question

With the supervisor plugin, the main model (Opus) hands search, docs, test runs and mechanical edits to cheaper workers (Haiku, and Sonnet for edits). Does that lower the **cost per solved task** in Claude Code, without lowering the **pass rate**?

A cheaper run that fails more often is not a saving. Cost is never reported without the pass rate.

## Where it runs

On the benchmark harness that twosystems decision 0008 describes: paired runs with a tool off and on, run one at a time, with the provider's usage recorded. The supervisor is the first tool under test. The harness does not exist yet; building it is twosystems work.

## Design

| Item | Choice | Why |
| --- | --- | --- |
| Arms | A: plain Claude Code. B: the same, plus `supervisor@guessproof`, invoked by name in the prompt | Only the plugin differs |
| Main model | claude-opus-5-5 in both arms, same effort level | The supervisor pays off only when the main model is expensive |
| Tasks | 8 tasks, below | Mix of tasks where delegation should help, and controls where it should not |
| Repeats | 3 runs per arm per task: 48 runs | The minimum in decision 0008 |
| Order | Random, one run at a time | Parallel runs can share a cached prefix and distort cost |
| Isolation | Fresh clone at a fixed commit per run; a clean Claude Code config per arm; no pushes, no network writes | Runs must not affect each other or anything real |
| Grading | Each task's own tests plus one hidden test written before the runs | Pass or fail decided by code, not by a model |

### Tasks

| # | Type | Delegation should | Example |
| --- | --- | --- | --- |
| 1, 2 | Bug fix that needs a lot of searching | Help | A crash whose cause sits three files away from the symptom |
| 3, 4 | Change that needs a current API or setting | Help | Use a library option whose name changed in its latest version |
| 5 | Fix that needs several test runs | Help | A flaky or order-dependent test |
| 6 | Mechanical change across many files | Help | Rename a function used in 20 places |
| 7, 8 | Small one-file change (controls) | Be skipped | A one-line validation fix |

Tasks come from a repository with plain local tests, so no Docker is needed. twosystems at a fixed commit is one candidate, with a second public repository so the results are not tied to one codebase.

## What to record per run

- Pass or fail, from the tests.
- Cost: `total_cost_usd` and the per-model breakdown from `claude -p --output-format json`, priced again with the twosystems price table (`PRICES_CHECKED` date recorded).
- Tokens per model: input, output, cache read and cache write.
- Wall time.
- Delegation: number of worker calls, which worker, which model each actually ran on.
- Versions: Claude Code, models, the guessproof commit, the twosystems commit.

## Two things to fix or confirm first

1. **The twosystems task meter leaves out subagent usage.** The Claude Code plugin's task meter records only main-loop requests (turns with no agent id), so worker requests are missing. Measured with the meter alone, the supervisor arm would look cheaper than it is. The twosystems session proposes fixing this first; until then, use the headless JSON totals for this study.
2. **Confirm the headless totals include workers.** In the pilot, check that the per-model breakdown lists Haiku in arm B. If it does not, the totals miss the workers' cost and cannot be used.

## Decision rule, fixed before any run

- **Keep and promote out of prototype** if the cost per solved task in arm B is at least 15% lower than in arm A, the 95% paired bootstrap interval of the difference excludes zero, and arm B solves no fewer tasks in total.
- **Keep as prototype** if the difference is smaller or the interval includes zero.
- **Drop or rework** if arm B solves fewer tasks, or costs more per solved task.
- On the control tasks (7 and 8), arm B should make no worker calls in most runs. If it does, the "skip small tasks" rule is not working.

Three runs per arm give wide intervals; a small effect will show as "no clear difference", and the report will say so.

## Steps

1. **Prerequisites:** Node 22 (installed), the Claude Code CLI on PATH (not yet; only the Desktop app's bundled copy is present), and an API key with a spending cap set in the Console.
2. **Build the harness** in twosystems: task setup, a run loop, result files, bootstrap intervals.
3. **Fix the meter**, or rely on the headless totals after the pilot check above.
4. **Write the 8 tasks** and their hidden tests. Check that each hidden test fails before the fix and passes after a known good fix.
5. **Pilot:** 2 tasks, 1 run per arm. Measure the cost per run and confirm worker costs are counted.
6. **Budget:** cost per run from the pilot, times 48, plus 20%. You approve the cap before the full study.
7. **Full study:** 48 runs within the cap.
8. **Report:** per task and overall, the pass rate, the cost per solved task, the interval and the decision, published in this folder with the per-run data.

## Not covered

- Other tools (Codex, Copilot, Cursor). Their headless modes and usage reports differ; they come later.
- Whether people prefer working with the supervisor. This plan measures cost and correctness only.

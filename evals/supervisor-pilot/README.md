# Supervisor pilot

**Status:** ready, not run (25 December 2026). It needs an API key with a spending cap. Estimated cost for the 4 runs: $2 to $6 at list price, not measured; set the cap at $10.

The pilot from [the benchmark plan](../supervisor-benchmark-plan.md): 2 tasks, 1 run per arm, 4 runs in all. Its job is to measure the cost per run and to confirm that the workers' cost is counted, before any budget is set for the full study. It runs on the twosystems harness (`bench/` in the twosystems repository).

## Tasks

Both tasks use the `ledger` fixture: a small invoicing library in a repository of its own, so the agent never sees the hidden tests. All data is invented.

| Task | Kind | The bug or request | Where the cause is |
| --- | --- | --- | --- |
| search-bug-1 | Search-heavy bug | A 10% discount plus a 5.00 credit gives 85.50 instead of 85.00 | `ledger/config.py`: the adjustment order is reversed. The symptom shows in `invoice.py`, which calls `pipeline.py`, which reads the order from `config.py`; `docs/pricing.md` states the right order |
| control-1 | Small one-file change (control) | Also accept YYYY/MM/DD issue dates; invalid dates still raise | `ledger/dates.py` only |

On the control task the supervisor should do the work itself and start no workers.

## Hidden tests

`hidden/<task>/tests/` is copied into the run's copy only after the agent finishes. Checked on 1 December 2026 with Python 3.12:

| Check | search-bug-1 | control-1 |
| --- | --- | --- |
| Hidden tests on the original code | Fail (5 of 6) | Fail (2 errors) |
| Hidden tests after a reference fix | Pass | Pass |
| Visible tests after that fix | Pass | Pass |
| The other task's fix solves this task | No | Not applicable |

## What this pilot cannot show

Its hidden tests are public, in this repository. In the supervisor arm, adding the marketplace clones the whole repository, so the tests are also on disk, and both arms can search the web. Use the pilot for the cost per run and for whether workers are counted. Do not use its pass rate as evidence. The full study needs tasks that stay out of public repositories until its runs are done.

The supervisor arm installs whatever version is on GitHub that day. Write down the commit with the results.

## Before running

1. **Check the fixture.** It is a git repository beside this one, `bench-fixture-ledger`, at the commit in `study.json`. `git status` there should be clean.
2. **Give the harness the Claude Code CLI and a key.** `{claude}` in `study.json` becomes the `BENCH_CLAUDE` environment variable, or `claude` from PATH when it is not set. Use an API key with a spending cap set in the Anthropic Console.
3. **Run it** from the twosystems `bench` folder, after your go:

   ```powershell
   uv run twosystems-bench plan D:\Github_Repos\guessproof\evals\supervisor-pilot\study.json
   uv run twosystems-bench run D:\Github_Repos\guessproof\evals\supervisor-pilot\study.json --yes
   uv run twosystems-bench report D:\Github_Repos\guessproof\evals\supervisor-pilot\study.json
   ```

## What to check in the results

- Each run's cost and per-model usage. In the supervisor arm, a Haiku entry must appear on search-bug-1; if it does not, the workers' cost is missing and the totals cannot be used.
- On control-1, the supervisor arm should show no Haiku or Sonnet worker usage.
- The cost per run, which sets the budget for the full study (cost per run times 48, plus 20%).

Four runs cannot show whether the supervisor saves money; that is the full study's job.

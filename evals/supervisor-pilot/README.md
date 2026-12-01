# Supervisor pilot

**Status:** ready, not run. Parked until an API key is available, expected between 6 and 8 December 2026.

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

## Before running

1. **Commit the fixture.** It sits in `D:\Github_Repos\bench-fixture-ledger` and is not a git repository yet. Commit it once, then put its full commit hash in both `commit` fields of `study.json`:

   ```powershell
   cd D:\Github_Repos\bench-fixture-ledger
   git init
   git add .
   git commit -m "ledger fixture for the supervisor pilot"
   git rev-parse HEAD
   ```

2. **Put the Claude Code CLI on PATH** (`claude --version` should work), and give the harness an API key with a spending cap set in the Anthropic Console.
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

# Plan: do the skills cut GitHub Copilot credit use?

Status: plan only. Nothing has been run, and no saving is claimed.

## Question

On a small Copilot budget, does working with the credit-budget skill and the supervisor's Copilot files (worker agents and prompt files with cheaper models pinned) use fewer credits or premium requests per finished task than working without them? A task that is not finished counts as a failure, however cheap.

## Design

| Item | Choice | Why |
| --- | --- | --- |
| Arms | A: Copilot as usual, no skills. B: the same, with `credit-budget` and the supervisor Copilot files installed | Only the skills differ |
| Surface | VS Code with Copilot Chat in agent mode, one machine, one account | Usage is reported per account |
| Main model | The same default model in both arms, chosen before the runs | Arm B may switch to cheaper models only where the skills say so |
| Tasks | 5 tasks, below | Mix of routine and harder work |
| Repeats | 2 per arm per task: 20 runs | The budget is small; this is a first look, not proof |
| Order | Alternate the arms task by task, and swap which arm goes first on each repeat | So that a mid-study change in pricing or models hits both arms |
| Isolation | A fresh copy of the task's repository per run; a new chat per run | No shared context between runs |
| Who runs it | A person following a written script for each run, the same words in both arms except the skill's own steps | Copilot has no headless mode for this on the target setup |

### Tasks

All tasks use public, invented code: the `ledger` fixture from the supervisor pilot, plus one small public project chosen before the runs. Nothing from any employer or client.

| # | Task | Done when |
| --- | --- | --- |
| 1 | Explain how an invoice total is worked out, in at most 10 lines | The explanation names the adjustment order and the rounding rule correctly (checked against `docs/pricing.md`) |
| 2 | Fix the adjustment-order bug (search-bug-1 from the pilot) | The pilot's hidden tests pass |
| 3 | Accept YYYY/MM/DD issue dates (control-1 from the pilot) | The pilot's hidden tests pass |
| 4 | Add a `currency` field to `Invoice` and show it in `summary()`, with tests | New hidden tests pass, and the existing ones still do |
| 5 | Rename `percent_of` to `percent_share` across the package | All tests pass and no old name is left |

The hidden tests for tasks 4 and 5 are written and checked before the runs: they must fail on the original code and pass after a reference fix.

## What to record per run

- Credits or premium requests before and after the run, from the account's usage page or panel. Note the exact place and the time of each reading.
- Whether the task was done, by its check above.
- Number of prompts sent, and the model each one used.
- Wall time.
- In arm B: which rules were applied (model choice, one prompt, scripts first, small context) and any step-up to a premium model.

If usage is only shown per day or with a delay, run one task at a time and wait for the number to settle before the next run, or the costs will mix.

## Decision rule, fixed before any run

- **Worth keeping** if arm B uses at least 25% fewer credits per finished task, finishes no fewer tasks, and the saving holds on at least 3 of the 5 tasks.
- **No clear effect** if the difference is smaller or mixed. Say so.
- **Worse** if arm B finishes fewer tasks or uses more per finished task.

Two repeats give a first look only. Report each run's numbers, not just averages.

## Budget

Run tasks 1 and 3, once per arm, as a pilot: 4 runs. Use their cost to size the rest. Stop the study if it would use more than a cap agreed before starting, for example a fifth of the monthly budget.

## Before running

1. Fill the "Know your meter" table in the credit-budget skill for this account: included models, rates, and where usage shows.
2. Check that the models filled in the Copilot agent and prompt files are allowed for this account; change them if not.
3. Write and check the hidden tests for tasks 4 and 5.
4. Write the run script: the exact words to type for each task in each arm.

## Not covered

- Other tools (Claude Code, Cursor, Codex). The supervisor's Claude Code arm has its own plan.
- Quality beyond "done": code style and readability are not scored here.

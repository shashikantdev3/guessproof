# Evals

What can be checked, what it costs, and what has been run.

## Free: no model calls

```bash
python3 evals/agent-gates/test_gates.py      # the gates script: 10 tests
python3 evals/repo/test_repo.py              # skill format, manifests, links, install commands, generated cases: 11 tests
python3 evals/build_plugin_evals.py --check  # the generated cases match the golden sets
claude plugin validate .                     # Claude Code's own check of the manifests
```

All four passed on 25 December 2026.

## Paid

Every run below is a model call on your account, counted against your plan or billed by the API. `--max-cost-usd` stops new runs once the list price reaches the cap. A run that crosses the cap finishes, but the model grader skips it.

| Suite | Question | Runs | Cost at list price |
| --- | --- | --- | --- |
| [triggers](triggers/cases.jsonl) | Does the right skill load, and none when none is needed? | 21 cases x 3 | About $4, an estimate. Measured on Claude Sonnet 5.6: $1.56 for the first 10 cases, before three skills became prompt-check |
| [wellasked](wellasked/) | Does wellasked beat plain Claude on its own rules? | 17 cases x 3, with and without | About $10. Measured: $6.06 for 64 runs of the first 14 cases |
| [supervisor-pilot](supervisor-pilot/) | What does one supervised run cost, and are the workers counted? Runs on Claude Opus 5.5 | 2 tasks x 2 arms | $2 to $6, an estimate. Not run |

From the repository root:

```bash
claude plugin eval . --tag triggers --ablation none --model claude-sonnet-5-6 --max-cost-usd 6 --no-publish
claude plugin eval . --tag prompt-check --runs 2 --ablation none --model claude-sonnet-5-6 --max-cost-usd 1.20 --no-publish
claude plugin eval . --tag wellasked --model claude-sonnet-5-6 --max-cost-usd 15 --no-publish
```

It needs Claude Code 2.1.269 or later, signed in. The cases use no shell, so they run on Windows too. Read the errors before the scores: a run that fails at sign-in still scores 1.00 on a case that passes when no skill loads. Reports go to `evals/results/`, which git ignores.

The case files in `plugin-eval/` are generated. Edit `wellasked/cases.jsonl`, the grader questions in `wellasked/README.md` or `triggers/cases.jsonl`, then run `build_plugin_evals.py`.

## Plans and results

Reports keep the skill names of their day: prompt-review, prompt-evals and prompt-port are now the three jobs of prompt-check.

| File | Status |
| --- | --- |
| [results-2026-12-25.md](results-2026-12-25.md) | Result: triggers and wellasked, 94 runs |
| [retest-2026-12-25.md](retest-2026-12-25.md) | Result: wellasked after a fix, 18 runs |
| [results-2026-12-25-prompt-check.md](results-2026-12-25-prompt-check.md) | Result: loading of prompt-check, 29 runs. Passed for plain requests, not for indirect ones |
| [rerun-2026-12-01.md](rerun-2026-12-01.md) | Result: six skills, 36 runs, graded blind |
| [supervisor-benchmark-plan.md](supervisor-benchmark-plan.md) | Plan, not run |
| [copilot-credit-plan.md](copilot-credit-plan.md) | Plan, not run; needs a Copilot account |
| [fusion-plan.md](fusion-plan.md) | Plan, not run; needs a Copilot account with Fusion Max |

# Evals

What can be checked, what it costs, and what has been run.

## Free: no model calls

```bash
python3 evals/agent-gates/test_gates.py      # the gates script: 10 tests
python3 evals/repo/test_repo.py              # skill format, manifests, links, generated cases: 8 tests
python3 evals/build_plugin_evals.py --check  # the generated cases match the golden sets
claude plugin validate .                     # Claude Code's own check of the manifests
```

All four passed on 25 December 2026.

## Paid: not run yet

Every run below is a model call on your account, counted against your plan or billed by the API. `--max-cost-usd` stops new runs once the list price reaches the cap; runs that already started finish. The costs are estimates for Claude Sonnet 5.6, not measurements.

| Suite | Question | Runs | Estimate |
| --- | --- | --- | --- |
| [triggers](triggers/cases.jsonl) | Does the right skill load, and none when none is needed? | 10 cases x 3 | $1 to $3 |
| [wellasked](wellasked/) | Does wellasked beat plain Claude on its own rules? | 14 cases x 3, with and without | $5 to $12 |
| [supervisor-pilot](supervisor-pilot/) | What does one supervised run cost, and are the workers counted? Runs on Claude Opus 5.5 | 2 tasks x 2 arms | $2 to $6 |

From the repository root:

```bash
claude plugin eval . --tag triggers --ablation none --model claude-sonnet-5-6 --max-cost-usd 4 --no-publish
claude plugin eval . --tag wellasked --model claude-sonnet-5-6 --max-cost-usd 15 --no-publish
```

It needs Claude Code 2.1.269 or later. The cases use no shell, so they run on Windows too. On 25 December 2026 all 24 cases loaded in Claude Code 2.1.355; the check stopped at sign-in, before any model call. Reports go to `evals/results/`, which git ignores.

The case files in `plugin-eval/` are generated. Edit `wellasked/cases.jsonl`, the grader questions in `wellasked/README.md` or `triggers/cases.jsonl`, then run `build_plugin_evals.py`.

## Plans and results

| File | Status |
| --- | --- |
| [rerun-2026-12-01.md](rerun-2026-12-01.md) | Result: six skills, 36 runs, graded blind |
| [supervisor-benchmark-plan.md](supervisor-benchmark-plan.md) | Plan, not run |
| [copilot-credit-plan.md](copilot-credit-plan.md) | Plan, not run; needs a Copilot account |
| [fusion-plan.md](fusion-plan.md) | Plan, not run; needs a Copilot account with Fusion Max |

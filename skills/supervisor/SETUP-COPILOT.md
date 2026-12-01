# Supervisor and credit-budget in GitHub Copilot

How to use the supervisor's worker agents and the credit-budget prompt files in GitHub Copilot, with cheaper models pinned. Checked against GitHub's and VS Code's docs on 1 December 2026. Copilot changes often; check again before relying on it.

## 1. Fill in the models

The files use placeholders. Replace them with model IDs your account or organization allows. Look up each model's rate on the "Models and pricing" page in GitHub's Copilot docs; do not assume which model is cheap.

| Placeholder | Used by | Pick |
| --- | --- | --- |
| `<CHEAP_MODEL>` | scout, runner, researcher, and every prompt file | The lowest-rate model that reads code and follows instructions well enough |
| `<MID_MODEL>` | editor | A mid-rate model that edits reliably |
| (none) | supervisor | Left unset on purpose: it uses the model you pick in the chat, normally your premium one |

`model:` takes a list. Add a second model as a fallback, for example `['<CHEAP_MODEL>', '<OTHER_CHEAP_MODEL>']`. With `model-policy: required`, the agent uses only the listed models.

## 2. Copy the files

| What | From this repository | To, for one project | Or, for all projects |
| --- | --- | --- | --- |
| The skills | `skills/supervisor/` and `skills/credit-budget/` (each folder with its `SKILL.md`) | `.github/skills/` | `~/.copilot/skills/` |
| Worker agents | `skills/supervisor/agents/copilot/*.agent.md` | `.github/agents/` | `~/.copilot/agents/` |
| Prompt files | `skills/credit-budget/prompts/copilot/*.prompt.md` | `.github/prompts/` | Your VS Code profile's prompts folder |

Copy only the `.agent.md` and `.prompt.md` files into those folders, not this guide: VS Code reads any `.md` file in an agents folder as an agent.

With Node.js, `npx skills add shashikantdev3/guessproof --skill supervisor --skill credit-budget` installs the two skills; the agent and prompt files still need copying by hand.

## 3. Use them

- Pick **supervisor** in the agent picker for a larger task. It hands search, test runs, docs lookups and bulk edits to the workers on their pinned models.
- Type `/explain-code`, `/fix-failing-test`, `/write-tests`, `/rename-symbol` or `/summarize-log` for routine jobs on the cheaper model.
- Follow the credit-budget skill's checklist before each task, and keep its log.

## What the docs say, and what they do not

| Point | Status | Source |
| --- | --- | --- |
| Custom agents live in `.github/agents` or `~/.copilot/agents` | Confirmed | VS Code custom agent file reference, page dated 25 Nov 2026 |
| `model` is a string or an ordered list; `model-policy` is `preferred` (default) or `required` | Confirmed for VS Code. GitHub's own reference shows `model` as a single value and does not mention `model-policy` | VS Code custom agent file reference; GitHub "Custom agents configuration" |
| Tool names `read`, `search`, `edit`, `execute`, `agent`, `web`; unknown names are ignored | Confirmed | GitHub "Custom agents configuration" |
| `web` does not apply in the Copilot cloud agent, so the researcher works in VS Code and the CLI only | Confirmed | Same page |
| The `agents` list in the supervisor works only in VS Code's Local harness | Confirmed | VS Code subagents page, dated 25 Nov 2026 |
| A model passed when a subagent starts beats the agent's own `model`; choices are checked against the main model's cost tier | Confirmed for the Local harness only | VS Code subagents page |
| The same model rule in VS Code's newer Copilot harness, the CLI and the cloud agent | Not confirmed | The pages do not say |
| Prompt files run only in the Local harness, which VS Code plans to remove in February 2027 | Confirmed | VS Code prompt files page, dated 25 Nov 2026 |
| Billing: AI Credits since 1 June 2026, 1 credit = $0.01, charged on input, output and cached tokens at the model's rate; subagents make their own billed requests | Confirmed | GitHub changelog, 1 June 2026; GitHub "Models and pricing"; VS Code subagents page |

None of this has been run against a real Copilot account yet. See `evals/copilot-credit-plan.md` for how it will be measured.

# Supervisor and credit-budget in GitHub Copilot

How to use the supervisor's worker agents and the credit-budget prompt files in GitHub Copilot, with cheaper models pinned. Checked against GitHub's and VS Code's docs on 4 December 2026. Copilot changes often; check again before relying on it.

**Copilot Fusion first.** Copilot now has a built-in router, Copilot Fusion, in the model picker. It chooses the models for each request at the effort level you pick (Standard, High or Max) and bills each model it uses at its own rate. If Fusion is available to you, use Fusion Standard as your default and you may not need the worker agents at all. The credit-budget skill and its prompt files still apply: they decide how much you send and how often, which Fusion does not. Fusion does not start subagents, and using it with the worker agents below has not been tested.

## Quick start (Windows, one project)

From the root of the project you work in, with Git installed:

```powershell
git clone --depth 1 --branch v0.19.1 https://github.com/shashikantdev3/guessproof $env:TEMP\guessproof
New-Item -ItemType Directory -Force .github\prompts, .github\agents, .github\skills | Out-Null
Copy-Item $env:TEMP\guessproof\skills\credit-budget\prompts\copilot\*.prompt.md .github\prompts\
Copy-Item $env:TEMP\guessproof\skills\supervisor\agents\copilot\*.agent.md .github\agents\
Copy-Item -Recurse -Force $env:TEMP\guessproof\skills\credit-budget, $env:TEMP\guessproof\skills\supervisor .github\skills\
```

On macOS or Linux, use the same paths with `/` and `cp`. Then, in VS Code:

1. In the chat's model picker, make Fusion Standard your default, or a cheaper model if Fusion is not available (see the rates in the credit-budget skill). Pick Fusion High or Max, or a premium model, only for the tasks that need it.
2. Add these to your user settings (`Ctrl+Shift+P`, "Preferences: Open User Settings (JSON)"):

   ```json
   "chat.agent.maxRequests": 10,
   "chat.subagents.showCreditUsage": true
   ```

   The first caps how many requests one agent turn can make (the default is 25). The second shows what subagents cost.
3. Type `/` in chat to see the prompt files, and pick **supervisor** in the agent picker for a larger task.

## 1. The models

The files come with models filled in, each with a fallback. Change them if your organization does not allow these models: the model picker shows which ones you have. Names use the form `<model name> (copilot)`, as in the picker.

| Role | Used by | Filled in | Rate per million tokens, input / output |
| --- | --- | --- | --- |
| Cheaper | scout, runner, researcher, and every prompt file except `/plan-big-task` | `Claude Haiku 5.5`, then `GPT-6 Luna` | $0.10 / $0.50 each |
| Mid | editor | `Claude Sonnet 5.5`, then `GPT-6.1 Terra` | $2 / $10, and $1 / $5 |
| Premium | `/plan-big-task` | `Claude Opus 5.5`, then `Claude Sonnet 5.5` | $4 / $20 |
| (none) | supervisor | Left unset on purpose: it uses the model you pick in the chat | |

Rates are from GitHub's "Models and pricing" page on 2 December 2026. `model:` is an ordered list; with `model-policy: required` (the worker agents), the agent uses only the listed models.

## 2. Copy the files

| What | From this repository | To, for one project | Or, for all projects |
| --- | --- | --- | --- |
| The skills | `skills/supervisor/` and `skills/credit-budget/` (each folder with its `SKILL.md`) | `.github/skills/` | `~/.copilot/skills/` |
| Worker agents | `skills/supervisor/agents/copilot/*.agent.md` | `.github/agents/` | `~/.copilot/agents/` |
| Prompt files | `skills/credit-budget/prompts/copilot/*.prompt.md` | `.github/prompts/` | Your VS Code profile's prompts folder |

Copy only the `.agent.md` and `.prompt.md` files into those folders, not this guide: VS Code reads any `.md` file in an agents folder as an agent.

With Node.js 22.20 or later, `npx skills@1.12.2 add shashikantdev3/guessproof@v0.19.1 --skill supervisor --skill credit-budget` installs the two skills; the agent and prompt files still need copying by hand.

## 3. Use them

- Pick **supervisor** in the agent picker for a larger task. It hands search, test runs, docs lookups and bulk edits to the workers on their pinned models.
- For a large job (a decomposition, a migration, a new module), type `/plan-big-task` once, then `/do-next-step` in a new chat for each step.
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
| Prompt files run only in the Local harness, which is deprecated and will be removed by February 2027. VS Code says to convert them to skills | Confirmed | VS Code prompt files page, dated 15 Dec 2026 |
| Billing: AI Credits since 1 June 2026, 1 credit = $0.01, charged on input, output and cached tokens at the model's rate; subagents make their own billed requests | Confirmed | GitHub changelog, 1 June 2026; GitHub "Models and pricing"; VS Code subagents page |
| Copilot Fusion: effort levels Standard (one model per task), High and Max; patterns Single, Cascade and Critique; each model billed at its own rate; 30% off model costs on paid plans through 31 Dec 2026; does not start subagents; available in VS Code, Visual Studio, the CLI, the Copilot app, JetBrains IDEs, GitHub.com and Mobile | Confirmed | GitHub "About GitHub Copilot Fusion" |
| Code completions and next edit suggestions are not billed in credits | Confirmed | GitHub "Usage-based billing for organizations and enterprises" |
| Model names in `model:` use the form `<model name> (copilot)` | Confirmed | VS Code custom agent file reference |
| Auto model selection gives a 10% discount on paid plans | Confirmed, but GitHub's list of surfaces for the discount does not name VS Code | GitHub "Auto model selection" |
| Per-turn and per-session credit cost shows on hover; monthly use in the status bar dashboard | Confirmed | VS Code "Optimize AI credit usage", 2 Dec 2026 |
| `chat.agent.maxRequests` (default 25) and `chat.subagents.showCreditUsage` | Confirmed | VS Code AI settings reference; VS Code subagents page |

None of this has been run against a real Copilot account yet. See `evals/copilot-credit-plan.md` for how it will be measured.

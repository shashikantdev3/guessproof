# Publishing guessproof

Where guessproof can be listed, what each place needs, and the exact step to take. Every rule below was read from the official page on 1 December 2026; most pages show no date of their own. Listings change often: read the page again before submitting.

Nothing here has been submitted.

## At a glance

| Place | Status | Your step |
| --- | --- | --- |
| Claude Code (own marketplace) | Live | Nothing. Users run `/plugin marketplace add shashikantdev3/guessproof#v0.20.0` |
| Anthropic directory (claude.ai, Cowork, Claude Code) | Ready to submit; needs your account | Submit the `guessproof` bundle plugin at claude.ai/directory/manage |
| skills.sh | Automatic | Nothing; it lists repositories once people run `npx skills add` |
| agentskills.io | Not possible | It hosts the spec, not a directory |
| GitHub Copilot: awesome-copilot | Ready after a release tag; needs your account | File the external-plugin issue form, pinned to `v0.20.0` and its commit |
| VS Code agent plugins | Works now | Nothing to submit; users install from the repository URL |
| VS Code Marketplace | Not worth it now | Needs a full VS Code extension, a publisher account and Microsoft's terms |
| OpenAI Codex `$skill-installer` | Works now | Nothing; users install from the repository URL |
| OpenAI plugin directory (Codex and ChatGPT) | Ready to submit; needs your account and verification | Upload a ZIP of the release in the OpenAI Platform portal |
| Gemini CLI extensions gallery | Ready; needs a topic | Add the `gemini-cli-extension` topic to the repository |
| Google Antigravity marketplace | Not possible for now | Partner route through an interest form; direct install works |
| Cursor Marketplace | Needs a manifest check first | The docs moved; confirm the `.cursor-plugin` format, then submit at cursor.com/marketplace/publish |
| Awesome lists | Wait until eligible | Most require 14 days of age, 20 to 100 stars, or real usage |

## Before any submission

1. **Validate the Claude manifests:** `claude plugin validate .` in the repository root. It checks syntax and schema only. On 25 December 2026 (Claude Code 2.1.355) it passed, with one warning for the Anthropic directory: there is no icon. Add a square PNG, 512 to 2048 px and under 2 MB, as `.claude-plugin/icon.png` before the first submission; it cannot be changed later.
2. **Tag a release** so listings can pin an exact version:

   ```powershell
   cd D:\Github_Repos\guessproof
   git tag v0.20.0
   git push origin v0.20.0
   git rev-parse v0.20.0
   ```

3. **Free a topic slot** for `gemini-cli-extension`. GitHub allows 20 topics and the repository has 20; dropping `prompt-generator` is the least costly.

## Manifests in this repository

| File | Read by | What it does |
| --- | --- | --- |
| `.claude-plugin/marketplace.json` | Claude Code; also read by Copilot CLI, VS Code and Codex as a legacy marketplace | A `guessproof` bundle entry, plus one entry per skill pointing at that skill's folder |
| `.claude-plugin/plugin.json` | Claude Code, Anthropic's directory, VS Code | Makes the repository root one plugin: all 6 skills and the supervisor's Claude Code agents |
| `plugin.json` | Codex and the OpenAI plugin directory, VS Code | The shared agent-plugins manifest: name, version, description |
| `gemini-extension.json` | Gemini CLI and its gallery | Name, version, description; skills load from `skills/` |

Keep the `version` the same in all four files and raise it with every release. `python3 evals/repo/test_repo.py` fails when they differ, or when this page or an install command names another version. When a skill is renamed or removed, add its old name to `renames` in `marketplace.json`, so existing installs move over.

## Anthropic directory

**How it works.** One submission per plugin folder, through a portal. "Skills aren't a submission type on their own. Put them in a bundle." ([claude.com/docs/directory/publish](https://claude.com/docs/directory/publish)). Free accounts cannot submit; Pro, Max, Ultra, Team and Enterprise can. Each plugin folder needs `.claude-plugin/plugin.json`, a README of at least 40 words, and a license file or `license` field ([pre-submission checklist](https://claude.com/docs/plugins/pre-submission-checklist)). A person reviews every new listing; "Review time isn't fixed." Listings are subject to the Anthropic Software Directory Terms and Policy. Anthropic's official marketplace takes no submissions through this portal.

**What is ready.** The repository root is the `guessproof` bundle: its `plugin.json`, the root `README.md` and `LICENSE` meet the blocking checks. One submission covers all 6 skills.

**Your step.** Open claude.ai/directory/manage, connect GitHub, and fill the form:

| Field | Answer |
| --- | --- |
| Repository | `shashikantdev3/guessproof` |
| Plugin path | `.` (the repository root) |
| Branch or tag | `v0.20.0` |
| Listing name and description | Taken from `plugin.json` and the README |
| Data handling | The plugin collects no data, makes no network calls of its own, and has no MCP servers or hooks. It is instructions (SKILL.md), four subagent definitions and one Python script that a skill runs, `skills/agent-gates/scripts/gates.py`, which reads the repository, writes three local files and makes no network calls. The scripts in `evals/` are for development; no skill runs them |
| Contact email | <your contact email> |
| Acknowledgements | Read and tick all four yourself |

## skills.sh

**How it works.** "Skills appear on the leaderboard automatically through anonymous telemetry when users run npx skills add <owner/repo>" ([skills.sh/docs/faq](https://skills.sh/docs/faq)). There is no form or pull request. An optional install-count badge links to the listing.

**Your step.** Nothing. After the first installs, the badge can go in the README: see [skills.sh/docs](https://skills.sh/docs).

## GitHub Copilot

**awesome-copilot.** Copilot's built-in default marketplace. Third-party plugins come in through an issue form, not a pull request: "Do not open a pull request that directly adds a third-party plugin to `plugins/external.json`." The plugin must come from GitHub, pinned to a tag and a full 40-character commit hash ([CONTRIBUTING.md](https://github.com/github/awesome-copilot/blob/main/CONTRIBUTING.md)). Copying the skills themselves into the repository by pull request is also possible, but it duplicates them and needs that repository's build and validate scripts.

**Your step.** After tagging `v0.20.0`, open the external-plugin issue form in github/awesome-copilot and give:

| Field | Answer |
| --- | --- |
| Plugin name | guessproof |
| Repository | https://github.com/shashikantdev3/guessproof |
| Tag | v0.20.0 |
| Commit | the hash from `git rev-parse v0.20.0` |
| Description | Agent skills so your AI agent asks instead of guessing: it asks for the facts only you know and stops for your OK before risky actions. Also reviews, tests and ports prompts, builds accessible enterprise UI, supervises cheaper worker agents in Claude Code and Codex, and plans work around a small credit budget. |

**VS Code agent plugins.** "A plugin marketplace is a Git repository containing a catalog of plugin definitions" ([VS Code docs](https://code.visualstudio.com/docs/copilot/customization/agent-plugins), dated 25 Nov 2026). Users can install straight from the repository URL; VS Code also reads `.claude-plugin/plugin.json`. Nothing to submit.

**VS Code Marketplace.** Skills are accepted only inside a VS Code extension, through the `chatSkills` contribution point. That needs an extension project, a Microsoft account, an Azure DevOps publisher and the Marketplace terms. Not worth it while the plugin routes work.

## OpenAI Codex and ChatGPT

**How it works.** `$skill-installer` can "download skills from other repositories" ([learn.chatgpt.com/docs/build-skills](https://learn.chatgpt.com/docs/build-skills)), so Codex users can install from the URL today. The openai/skills repository is deprecated. Plugins "distribute reusable skills and connectors through the universal plugin directory shared by ChatGPT and Codex". Publishing to that directory means uploading a ZIP in the OpenAI Platform portal; "Skills-only plugins don't need MCP app review cases or a demo recording", and plugins with lifecycle hooks are not eligible ([developers.openai.com/plugins/deploy/submission](https://developers.openai.com/plugins/deploy/submission)). It needs an OpenAI organization (owner, or the Apps Management Write role), individual or business verification, and the policy attestations.

**What is ready.** The root `plugin.json` and the `skills/` folder. guessproof has no hooks.

**Your step.** Build the ZIP from the tag, then upload it in the portal:

```powershell
cd D:\Github_Repos\guessproof
git archive --format=zip -o guessproof-0.20.0.zip v0.20.0
```

Use the same description as above. Answer the policy questions yourself.

## Google

**Gemini CLI extensions gallery.** Listing is automatic: "Add the `gemini-cli-extension` topic to your repository's About section", with `gemini-extension.json` "in the absolute root of the repository" ([geminicli.com/docs/extensions/releasing](https://geminicli.com/docs/extensions/releasing/), dated 8 May 2026). Extensions can ship skills from `skills/<name>/SKILL.md`. The site's banner says Gemini CLI "was replaced by Antigravity CLI on June 18th, 2026" for unpaid and Google One users, so this gallery reaches fewer people now.

**Your step.** Swap one topic for `gemini-cli-extension`. The gallery picks the repository up within about a day.

**Antigravity.** The marketplace holds curated Google and partner plugins: "Fill out this interest form to submit your validated plugin to the Antigravity Marketplace" ([antigravity.google/docs/marketplace](https://antigravity.google/docs/marketplace)). Antigravity CLI installs a plugin from a repository (`agy plugin install https://github.com/<owner>/<repo>`) and reads skills from `.agents/skills/` and `~/.gemini/config/skills/`. guessproof has not been tested with `agy`, and Antigravity has its own `plugin.json` schema. Run `agy plugin validate` before relying on it.

## Cursor

**How it works.** Cursor announced a marketplace on 11 March 2026 ([cursor.com/blog/new-plugins](https://cursor.com/blog/new-plugins)). Its plugin docs now redirect to docs.grok.com, which describes a `.cursor-plugin/plugin.json` per plugin, or `.cursor-plugin/marketplace.json` for several, with manual review and an open-source requirement; submission is at cursor.com/marketplace/publish. The exact fields could not be confirmed, so no Cursor manifest is in this repository yet.

**Your step.** Check the current Cursor plugin docs for the manifest fields; then a `.cursor-plugin/plugin.json` can be added and submitted.

## Awesome lists

| List | Rule | When guessproof qualifies |
| --- | --- | --- |
| [hesreallyhim/awesome-claude-code](https://github.com/hesreallyhim/awesome-claude-code) | Web issue form only, no pull request; the project must be 14 days old with ongoing development, or have 100 stars | 14 days after the first commit |
| [heilcheng/awesome-agent-skills](https://github.com/heilcheng/awesome-agent-skills) | Pull request adding one line; at least 20 stars and older than 14 days | At 20 stars |
| [VoltAgent/awesome-agent-skills](https://github.com/VoltAgent/awesome-agent-skills) | Pull request adding one line; "Brand new skills that were just created are not accepted." | Once there is real usage |

One line for any of them:

```text
- [guessproof](https://github.com/shashikantdev3/guessproof) - Agent skills so your AI agent asks instead of guessing: it asks for the facts only you know and stops for your OK before risky actions. Also reviews, tests and ports prompts, builds accessible enterprise UI, supervises cheaper worker agents in Claude Code and Codex, and plans work around a small credit budget.
```

Match each list's own line format before submitting.

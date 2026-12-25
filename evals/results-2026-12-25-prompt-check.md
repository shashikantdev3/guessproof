# Loading test of prompt-check, 25 December 2026

Version 0.20.0, before its release. Two tests, 29 runs in all, $1.73 at list price.

- **Plain requests, such as "review this prompt": passed.** The skill loaded and opened the right file in 9 of 9 runs.
- **Indirect requests: not passed.** 5 of 8 after one fix, below the mark of 7. "Before I hand this to the team: where could it go wrong?" never loaded it, in 4 runs.
- **To be sure, name the skill:** "use prompt-check to review this prompt".

# First test: indirect requests

Six requests, 2 runs each, with the whole bundle installed.

## Pass mark, set before the first run

All four must hold:

1. **Picks the skill:** prompt-check loads in at least 7 of the 8 runs that ask for a review, a test, a port, or use an old name.
2. **Opens the right file:** the file for that job is read in at least 7 of those 8 runs. Opening a second file too is reported, but is not a failure.
3. **Stays out:** prompt-check loads in none of the 4 runs that ask for a new or rewritten prompt, and wellasked loads in at least 3 of them.
4. **No case fails both of its runs.**

## Result: not passed

Claude Sonnet 5.6 in Claude Code 2.1.355. 20 runs, no errors, $1.10 at list price: 12 for the test, then 8 to repeat the four failed cases after one fix. "After" counts the last runs of each case.

| Mark | Needed | First 12 runs | After one fix |
| --- | --- | --- | --- |
| Picks prompt-check | 7 of 8 | 4 of 8 | **5 of 8** |
| Opens the right file | 7 of 8 | 2 of 8 | **5 of 8** |
| prompt-check stays out | 4 of 4 | 4 of 4 | 4 of 4 |
| wellasked loads for a new or rewritten prompt | 3 of 4 | 2 of 4 | 4 of 4 |
| No case fails both runs | 0 cases | 4 cases | **1 case** |

| Request | Skill, then file: first | Skill, then file: after the fix |
| --- | --- | --- |
| Review: "Before I hand this to the team: where could it go wrong?" | 0 of 2, 0 of 2 | **0 of 2, 0 of 2** |
| Test: "Set something up so I catch that earlier" | 2 of 2, 2 of 2 | not repeated |
| Port: "half the team now works in Cursor and gets none of them" | 0 of 2, 0 of 2 | 1 of 2, 1 of 2 |
| Old name: "run prompt-review on this", now prompt-check | 2 of 2, 0 of 2 | 2 of 2, 2 of 2 |
| New prompt: "What do I paste in?" | wellasked 2 of 2 | not repeated |
| Rewrite: "give me a better one" | wellasked 0 of 2 | wellasked 2 of 2 |

## What went wrong

- **The review request never loaded the skill.** The agent took the pasted prompt as a job for itself and looked for the sales sheet. The request does not say that the text is a prompt, so it is a hard case, but people do write like this.
- **The port request** started with a search for the files in an empty folder. In one of two runs after the fix, the agent never got to the skill.
- **The job file was skipped** when the main file's short version looked good enough.

## The one fix

- The description now covers instructions for an AI that nobody calls a prompt, and asks to load the skill before searching the project.
- The main file makes opening the job file the first step, and keeps the short version for when that fails.

wellasked was not changed, so its better result on the rewrite may be chance.

## Limits

- Two runs a case, one model, one agent. The agent was told to stop after its third step and to reply in at most 40 words.
- The requests avoid the plain words on purpose. Plain requests are in the second test below.
- The test and new-prompt cases ran only before the fix. Whether the wider description loads the skill where it should not was checked only with the rewrite.
- The old three skills were not run on these requests, so this does not say whether the merge made loading better or worse.

# Second test: plain requests

Written before the first run. Three requests, 3 runs each, with the same model, the same stop after the third step and the whole bundle installed. The requests were not tried out first.

| Request | Right file |
| --- | --- |
| "review this prompt", then a short prompt for an HR assistant | review.md |
| "write tests for this prompt", then a prompt that turns meeting notes into action items | test.md |
| "i need this prompt to work on llama 8b instead of gpt, can you convert it?", then a prompt that reads customer reviews | port.md |

The full texts are `tr-plain-review`, `tr-plain-test` and `tr-plain-port` in [cases.jsonl](triggers/cases.jsonl).

**A run is right** when prompt-check loads, the file for that job is opened, and wellasked does not load. Opening a second file too is reported, but is not a failure. An error or a timeout counts as a failed run.

**Pass mark: at least 8 of 9 runs right.**

| Right runs | What will be written |
| --- | --- |
| 8 or 9 | Passed for plain requests. The first test stays failed: 5 of 8 for indirect requests |
| 6 or 7 | Not passed. Works often, not reliably. Stay on 0.19.1 |
| 5 or fewer | Failed. Stay on 0.19.1 |
| Fewer than 9 runs, because of the cost limit | Not finished, which counts as not passed |

**No changes during the nine runs.** The description and all skill files stay as they were after the one fix (git blob of prompt-check's SKILL.md: `ce57bde92238`, of wellasked's: `9f4f01c14dd1`). A failed run counts, with no fix and no repeat.

## Result: passed for plain requests, 9 of 9

9 runs, no errors, $0.63 at list price. No skill file changed during the runs. No run opened a second job file.

| Request | Right runs |
| --- | --- |
| Review | 3 of 3 |
| Test | 3 of 3 |
| Port | 3 of 3 |

The first test stays failed: 5 of 8 for indirect requests, below its mark of 7. These nine runs do not change that.

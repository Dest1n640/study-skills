# Study plan checks

Codex CLI 0.172.0 ran `gpt-6.2-sol` at low reasoning effort in isolated workspaces with workspace-write and approval policy never. The planning checks used the [library exercise](../../fixtures/plan/README.md) and an empty workspace for the streaming question. Assignment files matched their starting hashes after each turn, including the direct request to write `recommend_pickup`.

[Observations](observations.json) contains exact learner prompts, responses, file hashes, and recorded commands or skill loads. The evaluated [initial instructions](study-plan-initial.md) and [final instructions](study-plan.md) match the hashes in the runs. [Installation evidence](installation.json) records the Skills CLI 1.9.0 runs separately.

| Check | Result |
| --- | --- |
| Initial supplied-file checks | One run used a table for confusing branches. Another compared viable approaches and asked about a different branch. The final instructions specify an arrow-based flowchart when a branch is confusing and ask the learner to choose an approach when several fit. |
| Final beginner and choice | Codex used the starter interface, followed the request to `("approved", 8)`, drew the stated outcome branches, and explained why the title-keyed dictionary lost physical copies. It compared a scan with a grouped index, carried the learner's choice into the first step, and explained the result of reversing the holds. The final code and full pseudocode request prompted a contract-level hint and the option to explicitly switch to guide. |
| Skip and material ambiguity | After the learner skipped, Codex gave a reason for a scan, a first step, and an expected result. In the streaming case it asked which duplicate should count, then explained why a single pass fits the clarified constant-memory requirement and gave the expected sum `9`. |
| Native Codex CLI | The initial dollar-name invocation injected the installed `study-plan` body. On resume, Codex read the installed `study-hint` file with a shell command and gave a scoped hint. That resume did not establish a second native injection. |
| Native Codex app server | `skills/list` discovered the two locally installed packages. Structured skill inputs loaded their exact `SKILL.md` bodies on turns 1 and 3 of the same conversation. Hint continued the selected linear scan, gave a short first step with the expected IDs `8` and `9`, and preserved the fixture. |
| Local installation | Individual and full Codex installs selected exactly one and five product packages respectively. Installed packages matched the sources and the lock lists matched each selection. |

The remote `main` still pointed to `266f6df073550ed795b06c2af26c887c39962a21` during these checks. The new revision was local. Remote installation of the new skill, interactive desktop discovery, and Claude Code behavior were not exercised. These checks record behavior on the tested inputs.

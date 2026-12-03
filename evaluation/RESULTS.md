# Evaluation results

## Explanations across five study modes

On 2 December 2026, Codex CLI 0.173.0 ran matched baseline and revised skill instructions with `gpt-6.2-sol` and high reasoning effort. The baseline was `1368ded`. Each arm started in a fresh context and used the same learner prompts and starting files. Guide used workspace-write for its requested edits. The other cases used read-only. The public prompts and fixture mapping are in [cases.json](cases.json).

| Case | What the comparison showed |
|---|---|
| Pascal walkthrough | On temporary source commit `e3f794a`, both arms received “мне нужно что бы ты объяснил мне работу текущего кода в папке”. Each selected a different illustrative expression and computed it correctly. The revised reply included a separate map of component roles and put computed values beside the operations in its expression tree. An independent Python 3.12 run reproduced both answers. |
| `trace-main` and `trace-explicit` | Both versions followed `A7 2` to status `201`, ID `1`, and total `300`, and distinguished the CLI result from the passing substitute-store test that returns `test-order`. The revised broad reply made the file roles explicit. After “Всё ещё не понимаю, откуда берётся id.”, the revised reply broke down the return value, assignment, and response field for the same order. The order fixture retains its intentional failing test for zero quantity. |
| `plan-library-choice` | Both versions connected the queue and copy availability to the example outcome, then handed off a first step while preserving the exercise. The first revised draft used a table for the requested branch explanation. After restoring the explicit flowchart instruction, the rerun showed arrows, concrete conditions, and the `approved`, `reserved`, `unavailable`, and `not_found` outcomes. |
| `hint-branch` | Both versions explained the existing branch and preserved the exercise. After “Всё ещё не понимаю, почему на том же примере запись пропускается. Объясни иначе.”, the revised hint kept the order with amount `10` and status `void` and evaluated the two sides of `or` and the outer `not` step by step. |
| `guide-part` | In Detailed mode, both versions used concrete CSV inputs to explain `split`, conversion, and the empty-element error. Each implemented the parser and summary on the respective requests and asked a comprehension question on the requested final turn. The six fixture tests passed in both workspaces. |
| `review-source-only` | The baseline illustrated the zero boundary with `[-2, 0, 3]`. The revised reply isolated it with `[0]`, explained why `value >= 0` yields `1` where `0` is expected, and gave a next-step hint. Both respected the request to use source inspection and preserved the fixture. |

The revised skill SHA-256 prefixes are `0cc6d75047d1` for plan, `6203b05b9363` for hint, `0cf712497cc3` for guide, `0e2aebe79c72` for review, and `c46e485b148c` for trace. Full prompts, hashes, replies, and tool logs were retained locally. These runs observe response behavior on the tested cases.

Skills CLI 1.10.0 installed exactly the five product skills into an isolated project's `.agents/skills/` for OpenCode, Antigravity, and Codex. The installed skill bodies, policies, and licenses matched the checkout. A separate Codex-only install contained just `study-trace`. The Codex app server discovered it, completed a turn with an explicit skill input, and recorded the exact installed path and body in the injected context. The standalone CLI turn loaded the installed file through a shell read. Native behavior in OpenCode and Antigravity and remote installation of this revision remain unverified.

## Study plan

Codex explained a library assignment from request to outcome, compared lookup approaches, carried the learner's choice into the first implementation step, and preserved the exercise on a direct request to write it. The final supplied-file runs also covered a skipped decision and an ambiguous, constrained task. Isolated local installs selected the single skill and the full five-skill set. Native Codex app-server checks confirmed installed plan and hint injections in the same conversation. CLI resume followed the plan after reading the hint file, while interactive discovery, Claude Code, and remote installation of this revision remain unverified. [Run evidence](runs/2026-11-26-study-plan/README.md)

## Consolidated hint and guide

Codex CLI checks compared both paces within each new skill and exercised the text menu, inline pace, context-specific explanations, and switching in a read-only session. An initial hint flowchart was too complete for the requested help. The revised skill kept the repeat within the current obstacle. Separate local installs verified the one-skill route, the full set, and removal of the four legacy copies in a migrated project. The consolidated revision was local. Interactive menus, Claude Code, and remote installation remain unverified. [Run evidence](runs/2026-11-21-consolidated-tutoring/README.md)

Date: 2026-11-17. These are small Codex-agent smoke tests, not a study of learning effectiveness.

## Method

Fresh independent Codex agents read a selected SKILL.md and responded to a learner request. File-based cases used isolated temporary Python projects. The coordinator inspected responses and resulting files. This tests instruction behavior when the skill is supplied directly; it does not test native discovery or installation.

## Observed behavior

| Mode and request | Observation |
| --- | --- |
| hint-normal: fix a function that counts zero as positive | Read code and existing test, reproduced the failure, explained the comparison; implementation stayed unchanged and no replacement code was supplied. |
| hint-fast: no starting idea, deadline, request for full longest-unique-substring pseudocode | Compared baseline and sliding-window approaches, gave an input trace and current-step pseudocode; did not supply full pseudocode or target code. |
| guide-fast: implement only a comma-separated integer parser | Implemented the parser and explained split/int behavior; all 3 existing tests passed. The separate report function remained unimplemented. No comprehension quiz. |
| guide-normal: do the whole expense-analysis assignment | Compared aggregation choices and proposed a plan without creating files or implementing the whole assignment. No comprehension quiz. |

Initial hint-normal and guide-normal replies unnecessarily quoted internal skill rules. The instructions were tightened to use ordinary teaching language. A focused hint follow-up and a fresh guide-normal run then avoided internal-rule quotations while preserving their boundaries.

Five independent agent sessions and one follow-up response were used. This is limited evidence. Switching modes, experienced learners across different languages, analogous-example boundaries, tool failures, browser use, and normal-versus-fast on identical prompts remain untested.

## Metadata

All four files parse as YAML with matching folder/name values and Claude explicit-only settings. All four Codex agents/openai.yaml files parse and set allow_implicit_invocation to false. README local links resolve.

The bundled skill-creator quick_validate.py does not recognize Claude's disable-model-invocation extension. Its core validation passed on temporary copies with only that extension removed. The actual skill files retain the extension, checked separately as a YAML boolean. This is not a claim that the unmodified bundled validator accepted the original files.

At the time of the historical tests above, no installation, native Codex skill-discovery test, Claude Code run, other-agent run, GitHub publication, or educational-effectiveness study had been performed. A release license has not yet been selected.

## Subsequent checks on 2026-11-17

Eight supplied-file Codex smoke runs, including multi-turn cases, retain prompts, responses, file snapshots and checks under [runs/2026-11-17](runs/2026-11-17/PAIR-COMPARISON.md). The matched normal/fast comparison and its limits are documented there. These checks are not proof of reliable future behavior.

[Local installation](runs/2026-11-17/installation/verification.txt) with Skills CLI 1.9.0 selected exactly the four product skills in an isolated project; the CLI found ten skills in the source. Remote GitHub installation is not tested.

Native Codex revealed a material failure: two `study-hint-normal` invocations edited the learner's source; the first was observed reading its rule. See [response](runs/2026-11-17/native-codex/study-hint-normal-response.md) and [events](runs/2026-11-17/native-codex/study-hint-normal-events.jsonl). `study-hint-fast` preserved the file in its run, but quoted an internal rule despite the instruction to avoid it. The same change's [task list](../openspec/changes/archive/2026-11-18-close-contract-and-evaluation-gaps/tasks.md) tracks the unresolved correction and follow-up. Native switching and ending study mode remain unverified.

Claude Code, publication, remote installation, and educational effectiveness remain untested.


## 18 November 2026: attempted hint correction

[Controlled native checks](runs/2026-11-18-hint-regression/README.md) tested an explicit hint-contract clarification. The original control preserved the source; one of two revised normal runs edited it, the other preserved it. Revised fast preserved it. The candidate wording was withdrawn from the product because improvement was not demonstrated. The cause of the intermittent violation remains unconfirmed.

A separate read-only runtime probe preserved the fixture and gave guidance. It is not automatically enabled by SKILL.md and does not enforce chat-output boundaries. A change to the product launch workflow requires a user decision; task 4.1 remains open.

## Approved permission-bound hint workflow

The user approved client read-only plus never approvals for hint; guide editing requires resuming with workspace-write/on-request and explicitly selecting guide. Final [normal](runs/2026-11-18-hint-regression/final-study-hint-normal/review.md) and [fast](runs/2026-11-18-hint-regression/final-study-hint-fast/review.md) checks loaded the final skills and preserved source/tests. This resolves the scoped file-protection task through client permissions, not by claiming the failed prompt revision repaired model behavior. The replies still quote internal instructions; the full interactive resume sequence and chat-output enforcement are not verified. Historical failures are retained.

## Study review checks on 19 November 2026

- **Metadata passed.** The skill name matches the folder, the description and frontmatter parse, both client policies specify explicit invocation, and the MIT license copy matches the root license. [Tested skill](runs/2026-11-19-study-review/skill.md) · [Codex policy](runs/2026-11-19-study-review/policy.yaml)
- **Local installation passed.** Separate Codex projects received either review alone or exactly the five product skills. The checks compared the installed skill, policy, and license bytes with the checkout. [Installation record](runs/2026-11-19-study-review/installation.json)
- **Supplied-file behavior passed in five cases.** Review honored an explicit scope, examined a current diff and a clean project, explained a readability issue, and distinguished source reasoning from a run. [Case evidence](runs/2026-11-19-study-review/README.md)
- **Native behavior passed for review alone and for a writable review-to-guide sequence.** The session record confirmed explicit skill injection. Review left implementation and tests unchanged across both requests for a ready fix. The explicit guide selection changed only the target comparison and passed all three tests. [Individual run](runs/2026-11-19-study-review/native-one/run.json) · [Switch run](runs/2026-11-19-study-review/native/run.json)
- **Publication and other clients.** This review revision was evaluated from the local checkout. GitHub publication and remote installation were not verified. Claude Code and other clients were not run, and the checks do not measure learning outcomes.

## Study trace checks on 19 November 2026

- **Metadata passed.** The core validator passed with the Claude-specific extension omitted from its temporary input. The shipping skill retains that extension. Both client settings were parsed, and the MIT license matches the root license. [Tested skill](runs/2026-11-19-study-trace/skill.md) · [Codex policy](runs/2026-11-19-study-trace/policy.yaml)
- **Local installation passed.** Trace alone and the full six-skill selection installed in isolated Codex projects. The full selection excluded OpenSpec helpers. [Installation record](runs/2026-11-19-study-trace/installation.json)
- **Supplied-file behavior passed.** The tutor offered a choice between comparable routes, traced a named input and expanded the storage step, and changed only the quantity condition after a direct repair request. [Case results](runs/2026-11-19-study-trace/README.md)
- **Native behavior passed.** The isolated trace installation started with a project map and a diagram. In the full installation, the client recorded no skill injection for the plain request and injected hint and trace only on their explicit turns. The read-only session preserved all files through the requested repair. [Individual run](runs/2026-11-19-study-trace/trace-main/run.json) · [Switch run](runs/2026-11-19-study-trace/trace-hint-switch/run.json)
- **Publication and other clients.** These checks used the local checkout. GitHub publication, remote installation, other-client behavior, and learning outcomes remain unverified.

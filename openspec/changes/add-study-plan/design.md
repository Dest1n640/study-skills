## Context

The current product ships four self-contained Markdown skills with explicit invocation metadata in Codex and Claude Code. Hint and guide use a pace choice and stay active until the learner explicitly switches modes or ends tutoring. Trace follows source that already exists. See [proposal.md](proposal.md) for the motivation for a separate planning stage.

## Goals / Non-Goals

**Goals**

- Use one self-contained skill and the current conversation to connect the assignment, the design discussion, and the first step.
- Keep the learner's participation focused on one consequential choice with enough context to answer it.
- Keep plans useful at the scale of a single function or a small project by choosing responsibilities that fit the assignment.

**Scope**

- The planning interaction produces an in-chat map and handoff. Scheduling, file-based plan storage, and assignment edits belong outside this change.
- The existing tutoring skills supply the implementation workflows after the learner makes an explicit selection.

## Decisions

1. **Start from a concrete route.** Use the task text and any relevant provided interfaces, stubs, or existing examples. Show one input moving through the parts to a visible outcome. Start immediately when the assignment is clear. When a missing requirement matters, name its consequence and keep known behavior available while asking one focused question. A generic project outline would give a novice little help with the actual requirement.
2. **Open with the map, then invite a decision.** Pick a branch, expected state, or responsibility where the learner can change or validate the design. When there are viable alternatives, present them directly and ask which the learner wants to pursue. Let that choice serve as the design question. Reuse the same example to show the effects of the learner's choice. If they are stuck, give a small clue or a recommendation. Honor a request to skip by giving a brief reason for the recommendation and moving on.
3. **Teach the reasons for a choice through the assignment.** Explain the tool or algorithm property that matters, then show its effect on a domain rule or requirement. For example, if two customers can have the same name, a dictionary keyed by name can collapse distinct customers into one entry. Use the same requirements to compare practical options and state the conditions that would change the recommendation. Check structures and patterns in relevant existing code and in the proposed design. Scope the review to what would change the plan.
4. **Explain responsibilities in the simplest fitting form.** The route can cover the full task. For a small exercise use functions or their existing names, and introduce classes when they have a responsibility worth explaining. Include inputs, source of data, why each piece needs it, and outputs. Treat prescribed interfaces as constraints and optional decomposition as a recommendation. Use a compact flowchart for interactions or branches, with a plain-text version when needed. Use focused pseudocode when one hard mechanism needs illustration. Keep the remaining implementation steps with the learner.
5. **Use an explicit, conversational handoff.** When the learner is ready, summarize the task, chosen route, any material assumption, the first step, and one expected result the learner can check after implementation. The learner can continue in the same chat by invoking hint or guide. Existing mode rules handle pace and permissions. A separate plan file or cross-skill runtime would add a dependency where conversation context is sufficient.
6. **Reuse packaging and evaluation conventions.** Give `study-plan` its own English `SKILL.md`, `agents/openai.yaml`, and MIT license copy. Use existing explicit-only settings and the Skills CLI for the project-local copy and lock entry. Guide, hint, review, and trace remain independent packages. Record supplied-file behavior, installation, and native activation as separate checks.

## Risks / Trade-offs

- **The map becomes a solution in prose.** Describe each part's contract and the flow between parts. Check that a request for complete pseudocode or edits still leaves the learner to implement the algorithms.
- **Participation turns into a mandatory quiz.** Use a single question about the example and test the learner's answer, uncertainty, and request to skip as separate paths. Avoid inventing open requirements for exercises that already prescribe the outcome.
- **All alternatives look equally applicable.** Compare the viable options against the same requirement and explain where a course rule, scale, or domain constraint changes the choice. When the learner chooses, carry that option into the handoff.
- **Proposed details look like assignment requirements.** Tie required parts to task text, provided interfaces, or starter code. Label an illustrative input and any unresolved assumption.
- **An older change names a four-skill full install.** `consolidate-study-skills` has an unsynced scenario for its four-skill release. When reconciling both distribution deltas, scope that scenario to the consolidation release and use the revision-specific full inventory requirement for the new five-skill release. Check the final README inventory against `skills/`. The older README change also checks the inventory and can use the updated tables.

## Migration Plan

Add the fifth skill alongside the existing four and update individual and full installation examples in both READMEs. Existing installations can add only `study-plan`. Verify local installation and native Codex selection in isolated workspaces. Report remote installation and publication only when separately checked.

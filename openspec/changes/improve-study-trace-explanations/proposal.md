## Why

The same-commit Pascal comparison produced two useful parts of a walkthrough: a compact file map and an expression tree annotated with intermediate results. The learner needs similarly concrete explanations in every study mode, including when planning work, getting a hint, implementing a step, or reviewing code.

## What Changes

- Apply a common explanation standard in all five product skills: `study-plan`, `study-hint`, `study-guide`, `study-review`, and `study-trace`.
- Explain the key cause in plain language and connect it to one concrete input, scenario, or counterexample. Use relevant values, source names, and requirements. If the learner is still stuck, keep the example and explain the missing prerequisite or show the step another way.
- Choose a compact representation when it helps clarify the specific mechanism. A labeled flowchart, state table, call sequence, or expression tree are defaults chosen by the active mode and the learner's question.
- Preserve the map and concrete route for broad trace walkthroughs. Apply the same standard to a plan's expected behavior, a hint's current obstacle, a guide's requested step, and a review finding's concrete consequence. Keep each mode's existing authorship, pace, and verification rules.
- Document project-level installation of the full five-skill set for OpenCode, Antigravity, and Codex in both READMEs using the existing Skills CLI.

## Capabilities

### New Capabilities

### Modified Capabilities

- `learning-assistance` defines the common, observable standard across the five modes and how each adapts it to its scope.
- `code-tracing` keeps orientation, causal explanations, and concrete values explicit in walkthroughs of existing code.

## Impact

- The five product `SKILL.md` files and their matching checked-in local copies.
- Matched Codex behavioral checks for all five modes, including the Pascal walkthrough and the public fixtures. The existing invocation metadata and installer remain in use.
- `README.md` and `README.ru.md` provide the requested installation commands. Local installer checks and behavioral checks remain separate.

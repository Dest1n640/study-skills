## Why

A learner can have an assignment and still be unsure what the program must do or how its parts fit together. A planning skill gives the learner a concrete route through the future program and a chance to shape one decision before asking for implementation help.

## What Changes

- Add `study-plan` as an optional, independently selectable step before `study-hint` or `study-guide`.
- Turn the assignment into a compact walkthrough grounded in its domain, constraints, and relevant code where available. Use a concrete input, the required outcome, and the roles of the relevant functions or classes. Explain where data comes from, why each part needs it, and what it passes on. Illustrate difficult flows or mechanisms with a short flowchart or focused pseudocode.
- Explain why important tools and algorithms fit the task. Check whether proposed and existing relevant data structures or programming patterns satisfy its rules. Where several approaches fit, offer the learner a choice and explain each option's applicability and limits.
- Show the map first and invite the learner to think through one meaningful decision, such as choosing between viable approaches. Use their answer to refine the design. If they are stuck or choose to skip the question, explain a recommendation and continue.
- Offer a plan for the full assignment when useful. Keep the output at the level of responsibilities, data flow, and observable behavior so the learner can take the first implementation step with `study-hint` or `study-guide`.
- Use a short in-chat summary and an example with an expected result as the proposed default for handing off the agreed plan.

## Capabilities

### New Capabilities

- `assignment-planning` covers understanding the assignment, mapping the future program, discussing a decision with the learner, and preparing the first implementation step.

### Modified Capabilities

- `study-modes` defines explicit planning selection and the transition from planning to another study skill.
- `distribution-validation` includes planning in the individual and full installation instructions.

## Impact

- A new skill package, its project-local installation, and the corresponding lock entry.
- Both public READMEs, the OpenSpec project context, and evaluation cases for planning and the transition into implementation help.
- The planning question applies within `study-plan`. Hint and guide keep their existing authorship, pace, and understanding-check rules after explicit selection. Trace continues to follow observed routes through existing source.

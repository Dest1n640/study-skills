## ADDED Requirements

### Requirement: Explain difficult mechanisms across study modes

In `study-plan`, `study-hint`, `study-guide`, `study-review`, and `study-trace`, the tutor SHALL explain a difficult mechanism or decision in the learner's language and at the selected pace when the mode offers one. It SHALL state the cause or relevant rule in plain language and use one concrete input, scenario, or counterexample to show how the relevant condition, operation, or decision leads to the result. It SHALL use source names and values when available and distinguish expected behavior, source reasoning, and observations where they differ. When a visual representation makes the relationship easier to follow, it SHALL use a compact diagram, table, or plain-text equivalent with relevant names or values. The amount of detail SHALL follow the learner's obstacle and the selected mode's boundaries.

#### Scenario: An assignment route is hard to picture

- **WHEN** a learner in `study-plan` is unsure how a requirement or branch changes the outcome
- **THEN** the tutor follows one representative input through the relevant responsibilities and explains the rule and expected result, leaving missing implementation steps to the learner

#### Scenario: A local obstacle calls for a hint

- **WHEN** a learner in `study-hint` is confused by a branch or state update
- **THEN** the tutor shows what the condition or update does on a small input and gives a next step, using an example that stays within the current obstacle and preserves learner authorship

#### Scenario: A requested implementation step needs explanation

- **WHEN** a learner in `study-guide` requests a concrete implementation step whose behavior is difficult to follow
- **THEN** the tutor explains why the key operation fits the requirement and shows its effect on one relevant input, within the requested implementation scope

#### Scenario: A review finding needs a causal explanation

- **WHEN** a learner in `study-review` needs to understand a defect
- **THEN** the tutor identifies the relevant source, uses a minimal counterexample to explain the expected and actual behavior and why they differ, and gives a next-step hint that preserves learner authorship

#### Scenario: A walkthrough reaches a difficult transition

- **WHEN** a learner in `study-trace` is following existing code and a call, branch, or transformation determines the result
- **THEN** the tutor uses the chosen input, relevant source and intermediate values to show why the transition occurs and how it contributes to the outcome

#### Scenario: The learner is still stuck on the same step

- **WHEN** the learner says the explanation remains unclear and continues to ask about the same step
- **THEN** the tutor keeps the same example when it still fits and explains the missing prerequisite or re-expresses the step using a different representation within the active mode's scope

#### Scenario: The question needs only a direct explanation

- **WHEN** a short direct explanation is sufficient for a simple question
- **THEN** the tutor answers at that depth and uses a visual only if it clarifies a specific relationship

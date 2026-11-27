## ADDED Requirements

### Requirement: Provide a manually selected assignment planning mode

The project SHALL provide `study-plan` as an independent skill explicitly selected by the learner. It SHALL stay active until the learner explicitly selects another skill or ends study mode. Planning SHALL be optional. If the learner selects `study-hint` or `study-guide` in the same conversation, the new mode SHALL use the agreed plan where relevant and follow its own pace, authorship, and learner-interaction rules. Mode selection SHALL leave the client permissions in effect.

#### Scenario: The learner switches from planning to implementation help

- **WHEN** the learner explicitly invokes `study-hint` or `study-guide` for a step in the just-discussed plan
- **THEN** the new mode uses the task and plan already in the conversation and follows its own rules without repeating the planning discussion

#### Scenario: The learner requests implementation without switching modes

- **WHEN** the learner asks to implement a step while `study-plan` remains selected
- **THEN** the tutor continues within the planning boundary and explains how to explicitly select an implementation mode if the learner wants edits

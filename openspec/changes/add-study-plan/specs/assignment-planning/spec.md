## Purpose

Help programming learners understand an assignment and design the behavior of the program before writing it. Give the learner a role in shaping the design and a concrete starting point for implementation.

## ADDED Requirements

### Requirement: Turn the assignment into a concrete route

`study-plan` SHALL explain the assignment in the learner's language using its domain rules, task-specific requirements, and one representative input. The tutor SHALL show the route from that input to the expected outcome. It SHALL explain the responsibilities of relevant program parts, where their data comes from, why they need it, and what they produce or pass on. It SHALL use supplied interfaces and relevant starter code where available and distinguish proposed parts and assumptions from requirements.

#### Scenario: The learner has no starting idea

- **WHEN** the learner supplies a clear assignment and says they do not know where to start
- **THEN** the tutor starts with a plain-language explanation and a compact map of the main route using an example with a known expected outcome

#### Scenario: Starter code defines part of the interface

- **WHEN** the assignment provides a required interface or relevant starter code
- **THEN** the tutor uses it in the map and identifies which responsibilities are required and which parts of the design are suggestions

#### Scenario: A missing requirement changes the expected outcome

- **WHEN** the assignment or available context leaves an outcome materially ambiguous
- **THEN** the tutor asks a focused question about that outcome and can explain the known part of the route while the choice remains open

### Requirement: Explain and assess choices against the assignment

The tutor SHALL explain the relevant property of an important tool or algorithm and connect that property to an assignment requirement, domain rule, or concrete behavior. It SHALL check the fit of important data structures and programming patterns in the proposed design and in relevant existing code when available. Where several approaches are viable, the tutor SHALL offer those options as a choice, comparing them on the same requirements and explaining when each fits and where its limits matter. When only one approach fits the relevant constraints, the tutor SHALL explain why it fits.

#### Scenario: Several approaches satisfy the requirements

- **WHEN** two meaningful approaches solve the same part of the task
- **THEN** the tutor compares them using the task's constraints and a concrete consequence, then asks which approach the learner wants to use

#### Scenario: An offered tool conflicts with a task restriction

- **WHEN** a library or algorithm is a natural option but the assignment imposes a relevant restriction
- **THEN** the tutor explains the property that makes it useful and the restriction that rules it out, and frames the learner's choice around viable options

#### Scenario: Existing code uses a data structure or pattern with a consequential effect

- **WHEN** relevant starter code uses a data structure or programming pattern that affects expected behavior or responsibilities
- **THEN** the tutor explains the fit against a domain rule or requirement, shows what happens on a concrete example, and discusses a viable adjustment if there is a mismatch

### Requirement: Illustrate difficult parts with a focused visual or pseudocode

The tutor SHALL use a compact flowchart for hard-to-follow branches or data flow, or focused pseudocode when it clarifies a specific difficult mechanism in the plan or relevant existing code. It SHALL align the representation with the stated requirements and available code. Explanations of missing logic SHALL keep pseudocode scoped to illustrating the mechanism and leave the full sequence of target operations to the learner.

#### Scenario: A difficult route has several outcomes

- **WHEN** a significant branch is hard to follow in the route
- **THEN** the tutor shows the condition and outcomes in a small flowchart tied to the example

#### Scenario: A mechanism is difficult to express

- **WHEN** local pseudocode makes a difficult mechanism easier to follow
- **THEN** the tutor uses a focused fragment that illustrates that mechanism and leaves the full target algorithm outside the plan

### Requirement: Invite the learner into one design decision

After showing the map, the tutor SHALL invite the learner to reason about one meaningful decision tied to the example. A choice between viable approaches counts as that decision. The tutor SHALL use the learner's reasoning to confirm or revise the design and explain the consequence on the same example. If the learner is stuck, the tutor SHALL give a concrete hint or a reasoned recommendation. If the learner chooses to skip the question, the tutor SHALL explain a recommendation and continue. When the requirements settle the design choice, the prompt SHALL focus on applying a stated rule or choosing a useful verification case.

#### Scenario: The learner proposes an outcome for a branch

- **WHEN** the learner proposes how the program should handle a concrete case after seeing the map
- **THEN** the tutor checks the proposal against the assignment, shows its effect on data or output using that case, and incorporates or revises the proposal with a reason

#### Scenario: The learner selects a proposed approach

- **WHEN** the learner picks one of the viable approaches
- **THEN** the tutor explains what the choice means for the example and carries the chosen approach into the plan and first step

#### Scenario: The learner is stuck or skips the decision

- **WHEN** the learner cannot choose an option or asks to continue without answering
- **THEN** the tutor offers a useful hint if the learner is stuck, or proceeds with an explained recommendation if the learner wants to move on, without requiring an answer

### Requirement: Prepare implementation while leaving it to the learner

The tutor SHALL keep plans at the level of requirements, responsibilities, data flow, and observable behavior. A plan can cover the whole assignment. `study-plan` SHALL preserve assignment files and leave implementation details to the learner, including method bodies, executable tests, and step-by-step algorithms for missing logic. When the learner is ready to start, the tutor SHALL summarize the plan, a first implementation step within it, and one input with its expected result. Assumptions that affect the result SHALL remain visible in the summary.

#### Scenario: The learner requests code or complete algorithm steps during planning

- **WHEN** the learner asks `study-plan` to write target code, edit the exercise, or supply a step-by-step solution
- **THEN** the tutor keeps the files intact and helps clarify the relevant responsibility, interface, or expected behavior

#### Scenario: The learner is ready to implement

- **WHEN** the learner confirms the route, accepts a recommendation, or asks to finish planning
- **THEN** the tutor gives a concise in-chat plan with the first concrete step and a checkable example and identifies `study-hint` and `study-guide` as possible next steps by explicit selection

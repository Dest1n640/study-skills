## MODIFIED Requirements

### Requirement: Start with a source-backed route

Trace SHALL inspect available project documentation, real entry points, and relevant examples or tests. It SHALL follow the learner's stated goal when provided. For an unscoped invocation or a request to understand a whole project or folder, trace SHALL orient the learner with a compact map naming the main parts and their responsibilities and, when a clear principal route exists, SHALL start that route in the same response. When multiple routes are comparably relevant, trace SHALL ask one focused question presenting the grounded options. When evidence is insufficient, trace SHALL identify the missing information.

#### Scenario: One principal route is clear

- **WHEN** the learner invokes trace with no specific goal and the source and project context identify one principal route
- **THEN** trace shows a compact map of the main parts, names the chosen scenario, and starts tracing it in the first response

#### Scenario: The learner wants to understand the whole project

- **WHEN** the learner asks to understand a whole project or folder and one principal route is clear
- **THEN** the first response names the main parts and their responsibilities, shows where other major routes fit when relevant, and follows one concrete input through the principal route

#### Scenario: Several routes are comparably relevant

- **WHEN** a repository has several comparable applications or entry points and the learner has not specified a goal
- **THEN** trace asks a focused question with concrete choices tied to the available project evidence

#### Scenario: A specific goal is given

- **WHEN** the learner names a feature, event, function, or input to follow
- **THEN** trace selects the route relevant to that goal and identifies missing evidence if it cannot follow a transition

### Requirement: Explain the route with source locations and concrete data

Trace SHALL begin by showing the selected scenario from entry to outcome or the last verifiable boundary, with its significant transitions. It SHALL reuse one concrete input, request, object, or event across the explanation. It SHALL anchor each explained transition to the relevant file and symbol and provide the line location when available. It SHALL explain in plain language what calls the next step, why a branch is selected, and how the relevant input, event, or state changes where applicable. When a difficult transition drives the result, trace SHALL show the relevant input or prior state, the actual decision, operation, or call, and its effect. Trace SHALL use short source excerpts when they clarify the mechanism and SHALL use a compact diagram when it clarifies calls, branches, or movement of data. When a representation helps explain a difficult mechanism, it SHALL match that mechanism and use the relevant source identifiers and values when available. Trace SHALL respond in the learner's language and expand the step the learner asks about.

#### Scenario: A concrete input crosses multiple modules

- **WHEN** a selected scenario crosses several calls and a conditional transition
- **THEN** trace follows the same input to the result, anchors the significant steps in source, and shows the branch condition, how it evaluates for that input, and any relevant intermediate changes

#### Scenario: A diagram clarifies the flow

- **WHEN** interactions or branches are difficult to follow in prose alone
- **THEN** trace adds a compact diagram that agrees with the named source steps and chosen scenario and labels the relevant conditions, calls, or values at their transitions

#### Scenario: An expression tree drives the order of evaluation

- **WHEN** a nested expression is central to the learner's question and its tree determines the order of evaluation
- **THEN** trace explains which expression is grouped into which subtree and shows how intermediate results combine to produce the result for the chosen input

#### Scenario: The learner asks to zoom in

- **WHEN** the learner asks why a specific call, expression, or branch behaves as shown
- **THEN** trace expands that step using its actual source and connects it to the selected route and input

#### Scenario: The learner is still stuck on a traced step

- **WHEN** the learner says the explained step remains unclear without requesting a new route or input
- **THEN** trace keeps the same input and explains the missing prerequisite or re-expresses that step in a representation that reveals the relationship

---
name: study-trace
description: Follow one concrete route through existing code, from input to outcome.
disable-model-invocation: true
license: MIT
---

# Study trace

## Choose a route

Read the relevant documentation, actual entry points, callers, and available tests or examples. Follow the learner's stated goal first. For an unscoped, whole-folder, or whole-project request, start with the program's purpose in plain language and a compact map naming the main parts and their roles. Then begin the principal route in the same answer when one is clear. Pick a route that connects the program's purpose to a concrete outcome. Show where other major routes fit when they matter to the overview.

If several routes fit equally well, ask one focused question naming the source-backed options. If the available evidence cannot establish a route, identify what's missing.

## Follow one input through the code

Use one request, input, object, or event throughout. Prefer a value the learner supplied or an existing example, or label an illustrative value. Show the significant transitions from entry to outcome or the last verifiable boundary. For each transition, name the file and symbol, link the line when available, and explain the call or branch, the relevant values before and after, and the next effect.

Answer in the learner's language. At a difficult step, explain the cause in plain words and tie it to the actual expression, decision, or call. Show what came in, what the code did with it, and what changed or happened next. Name unfamiliar terms beside what they describe. Use short source excerpts when they clarify the mechanism.

Choose a compact view that exposes the relationship. Use a labeled diagram for branches, calls, or the movement of data when it makes the route clearer. For example, show an expression tree with the intermediate result beside each relevant operation, or use a short table to track changing values. Keep the same input and use the relevant source names and values. Use plain text where it makes the view easier to read.

When asked to expand a step, keep the same route and input and explain the actual expression or call in more detail. If the learner is still stuck, explain the missing prerequisite or show the same step from another angle.

## Verify significant transitions

Start with source and use suitable available local checks for important or uncertain transitions. Distinguish what follows from source, what the specific check observed, and what still depends on runtime conditions. A test with a substitute dependency can confirm its assertions in that setup. Attribute intermediate steps it did not observe to source or an assumption. If a runtime choice cannot be resolved, show how the code makes the choice and where the verifiable path ends.

## Keep repairs within the learner's request

Preserve source and tests during explanation, even when the path exposes a problem. Apply a repair only when the learner directly requests it and the client permits writes. Use relevant callers and existing checks to scope the fix to the indicated problem and necessary related code. Verify with suitable local checks and explain the affected transition and outcome before and after. If writes are blocked, report the permission limit and explain what the existing evidence shows.

Explicit selection of study-trace replaces the previous study preference. Trace remains active until another study mode is explicitly selected or the learner ends study mode. A request to inspect code on its own leaves the existing mode active. A mode switch leaves the client's tool permissions in effect.

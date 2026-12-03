## Context

The five self-contained skills already use examples at different points in their workflows. The Pascal pilot demonstrated which parts of an explanation are worth making explicit. It also exposed a regression when the new trace guidance crowded out the folder map. See [the proposal](proposal.md), [the common explanation delta](specs/learning-assistance/spec.md), and [the tracing delta](specs/code-tracing/spec.md).

## Goals / Non-Goals

**Goals**

- Give each mode a concrete way to explain the cause, relevant data, and result.
- Make a broad trace answer easy to navigate and keep every explanation portable across clients that display plain text.

**Non-Goals**

- Changes to authorship permissions, pace selection, invocation metadata, or installation tooling.
- A new renderer, shared runtime instructions, or a study of learning outcomes.

## Decisions

1. **Put the explanation guidance where each mode already teaches.** Edit the existing explanation sections in the five product files and mirror each change in its checked-in local copy. State the common pattern briefly, then use an example that fits the mode. Plan illustrates an expected outcome at the level of responsibilities. Hint illustrates the current obstacle or a materially different example. Guide explains the mechanism behind the requested implementation step and checks understanding on request. Review uses a minimal counterexample and gives a next-step hint. Trace follows the chosen input through existing code. A shared runtime file would create an installation and lookup dependency for independently installed skills.
2. **Keep the map and route in the first broad trace answer.** Give the program's purpose and the main parts and their roles, then follow one concrete route. Use source names and values to explain why an important transition happens. A single end-to-end diagram could cover both levels, but the pilot shows that orientation needs an explicit place. For a narrow request, start at the mechanism.
3. **Choose the view by the relationship.** Use a labeled branch diagram for conditions, a small table for state changes, a tree with intermediate results for expression evaluation, or a sequence diagram for calls. Use names and values from the same example. A compact plain-text representation keeps the view readable when diagram rendering is unavailable. If confusion persists, keep the example and unpack the missing prerequisite or show the step differently. A fixed format would obscure some relationships.
4. **Compare behavior under matched conditions.** Use fresh Codex contexts and keep the source commit or verified fixture contents, prompts, tool permissions, model and reasoning effort identical across versions. Keep later turns in their original contexts. Apply the existing rubric and check the cause, intermediate values or consequences, and boundaries of each mode. Model responses can still vary between runs.
5. **Use a single explicit installation selection.** In both READMEs, use the existing Skills CLI with the three requested agent identifiers and the five product names. Record file-install checks separately from native invocation and behavior.

## Risks / Trade-offs

- The causal opening can crowd out orientation. Check that the broad run visibly includes both a compact map and the route without repeating the route in the map.
- A source-derived value can look like an observed result when embedded in a diagram. Keep the existing evidence rules and check the recorded execution alongside the explanation.
- A worked example can disclose missing assignment steps in plan or hint. Keep the example at the allowed granularity and check the resulting answer against the existing boundaries.

## Migration Plan

Update corresponding product and local instruction files together. Use isolated installs to verify the documented selection and native Codex trace invocation. Earlier instructions can be restored by reverting the affected product and local copies together.

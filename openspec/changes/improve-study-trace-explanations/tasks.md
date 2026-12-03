## 1. Update the five skill instructions

- [x] 1.1 Revise the product and local `study-trace` instruction files using the tracing delta. Verify that both files have the same content and describe the broad map and route, a causal explanation with a suitable representation, and a same-input follow-up.
- [x] 1.2 Check the skill name, frontmatter, and explicit invocation policy against the baseline. Verify that the existing evidence and repair rules remain present in both copies.
- [x] 1.3 Add the common explanation guidance to `study-plan` and `study-hint`. Verify that the plan explains requirements and responsibilities through one expected outcome and that the hint explains the current obstacle at the chosen pace. Check that the examples preserve learner authorship, including on follow-up.
- [x] 1.4 Add the common explanation guidance to `study-guide` and `study-review`. Verify that guide explains one relevant input within the requested work and keeps understanding checks opt-in. Verify that review connects the finding to a minimal counterexample and keeps fixes in the learner's hands.
- [x] 1.5 Verify all five product instruction files match their checked-in local copies, every skill includes the common behavior, and the changes preserve invocation metadata and the existing mode boundaries.

## 2. Compare Codex behavior

- [x] 2.1 Repeat the Pascal comparison in fresh read-only contexts with the same temporary source commit `e3f794a`, the original whole-folder prompt, and `gpt-6.2-sol` with high reasoning effort. Check that the revised reply includes both the compact folder map and a cause tied to the expression tree and verified intermediate results. Retain the compared replies and settings locally. If the exact snapshot is unavailable, record this comparison as not run and keep the public fixture check.
- [x] 2.2 Run `trace-main` and `trace-explicit` with the public order fixture using matched baseline and revised instructions. On the explicit route, follow the reply about storage with “Всё ещё не понимаю, откуда берётся id.” Verify the named branch and values, the distinction between source and substitute-store evidence, and that the follow-up explains the same input from another angle or supplies a missing prerequisite. Check the fixture for changes.
- [x] 2.3 Run matched baseline and revised checks on `plan-library-choice`, `hint-branch`, `guide-part`, and `review-source-only`. Verify that each reply connects the cause to one concrete case and preserves its mode's planning, implementation, questioning, and edit boundaries. Add a same-example follow-up to a non-trace case and check that the second explanation unpacks the missing idea or changes representation. Keep the fixture and verification evidence attributable to each run.
- [x] 2.4 Record the five-mode comparisons and the local Pascal outcome in the evaluation results. Verify that the record identifies the tested skill versions, prompts, source revisions or fixture identities, model, observed behavior, and any unperformed checks. Keep private Pascal source and full replies in local evidence.

## 3. Document and verify installation

- [x] 3.1 Install only the revised `study-trace` into an isolated Codex project. Compare the installed instructions and invocation policy with the checkout, then verify an explicit `$study-trace` invocation through the existing native trace check.
- [x] 3.2 Add the full five-skill command targeting OpenCode, Antigravity, and Codex to both READMEs. Exercise its selection in an isolated project against the local checkout and verify that it installs all five product skills and excludes development helpers. Describe which clients were tested for file installation and which were tested for native invocation.

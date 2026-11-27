## 1. Planning behavior and metadata

- [ ] 1.1 Create `skills/study-plan/SKILL.md`. Check it against the assignment-planning spec for a concrete example from input to outcome, domain rules and relevant starter code, and the responsibilities and data of each part.
- [ ] 1.2 Add instructions for justifying tools and algorithms, checking structures and patterns against the task, and offering viable approaches with applicability and limits. Verify that a difficulty can be explained with a compact flowchart or focused pseudocode within the planning boundary.
- [ ] 1.3 Add the decision prompt and same-chat handoff. Verify the instructions carry the learner's chosen approach forward, support a reasoned recommendation when the learner is stuck or skips, and end with a first step and an expected result. Check that the instructions preserve assignment files and reserve method bodies and full target algorithms for implementation.
- [ ] 1.4 Add the MIT license and explicit-only metadata for Codex and Claude Code. Validate the skill name, frontmatter, and Codex policy and verify the package contains everything needed for standalone planning.

## 2. Packaging and documentation

- [ ] 2.1 Add the tracked project-local copy with the existing installer workflow and refresh `skills-lock.json`. Verify the local copy matches the source package and the lock lists all five product skills.
- [ ] 2.2 Update both public READMEs and the OpenSpec project context for the five-skill set. Check each README inventory against `skills/`, verify its individual and full install examples and its planning-to-implementation example, and check Markdown links and whitespace. Record the four-skill consolidation scenario as a distribution delta to reconcile when syncing the relevant changes.

## 3. Behavioral evaluation

- [ ] 3.1 Add repeatable Codex cases and rubric checks to the existing evaluation files. Include a beginner with a clear assignment, a material ambiguity, relevant starter code or a provided interface, viable approaches with a concrete domain trade-off, and a constrained choice. Specify exact prompts, fixture or starting context, and observable outcomes.
- [ ] 3.2 Run supplied-file checks for the beginner opening and follow-ups. Inspect evidence that the tutor explains an important choice, assesses relevant structures or patterns, uses a focused representation, incorporates the learner's proposal or selected approach, and continues when the learner asks to skip. Include a direct code or full pseudocode request and compare fixture files before and after. Retain observed replies and pass, fail, or not-run judgments.

## 4. Installation, native invocation, and release checks

- [ ] 4.1 In isolated workspaces, exercise the documented individual and full local installs. Verify standalone planning and the five-skill inventory from the checkout, including exclusion of OpenSpec helpers.
- [ ] 4.2 Exercise explicit native Codex activation and a same-chat switch from `study-plan` to hint or guide. Use native load evidence and replies to verify that the next mode uses the chosen approach and first step while applying its own rules. Record client surfaces that could not be exercised.
- [ ] 4.3 Check README and evaluation claims against the retained evidence. Record the status of local installation, remote installation, native activation, and publication independently. Run `openspec validate --all --strict` and the Git whitespace check.

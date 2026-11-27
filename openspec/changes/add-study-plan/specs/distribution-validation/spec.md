## MODIFIED Requirements

### Requirement: Reuse an existing installation route

Installation documentation SHALL use the existing Skills CLI route and SHALL label unpublished repository placeholders and untested instructions accurately. It SHALL document individual product skill selection, including `study-review`, `study-trace`, and `study-plan`. The recommended full product installation SHALL explicitly select the product study skills available in the documented revision, including `study-review`, `study-trace`, and `study-plan`, and exclude repository-development helpers.

#### Scenario: The repository is unpublished

- **WHEN** documentation shows `npx skills add OWNER/REPO`
- **THEN** it identifies `OWNER/REPO` as a placeholder rather than a working published project address

#### Scenario: Development skills are present in the source repository

- **WHEN** a learner follows the recommended full product installation for a selected client
- **THEN** the installed project skill set contains the product study skills available in that revision and excludes `openspec-*` development helpers

#### Scenario: A learner installs review on its own

- **WHEN** the learner uses the documented individual skill selection for `study-review`
- **THEN** the selection includes `study-review` without requiring another study skill

#### Scenario: A learner installs trace on its own

- **WHEN** the learner uses the documented individual skill selection for `study-trace`
- **THEN** the selection includes `study-trace` without requiring any sibling study skill

#### Scenario: A learner installs planning on its own

- **WHEN** the learner uses the documented individual skill selection for `study-plan`
- **THEN** the selection includes `study-plan` without requiring any sibling study skill

# Intent: Standardize the folder structure for new Balka projects

Author: Nikita Furletov. Owner: Nikita Furletov. Date: 2026-12-04.

## Problem

The folder structure drifts as projects use Balka. People and agents have to rediscover where to find the current project documentation, how Balka runs in the repository, and where to continue an existing change.

## Proposed outcome

New Balka projects use a common folder structure so contributors and agents know where to find each kind of file.

- `balka/` holds workflow guidance and a stable directory for each change. The change's `intent.md`, design in `spec.md`, and implementation plan in `plan.md` stay together as the change's record, following the [Plan intent](../003-ai-sdlc-plan/intent.md) and the later stages.
- `features/` holds the Gherkin `.feature` files reviewed in Design. The design spec links to the scenarios so reviewers and the test runner use the same files.
- `tests/` holds the code that runs and checks the scenarios, including step definitions, along with other automated tests.
- `docs/` holds maintained project documentation, including the project's purpose and vocabulary, architecture, user guides, and runbooks.

The shared structure can grow as common needs emerge.

Root `AGENTS.md` explains where agents start and where each kind of file belongs. The root `README.md` is the repository's front page and links readers into `docs/`. A layout check reports misplaced files covered by the standard and identifies their expected directories.

## Affected users and systems

Project owners, contributors, and agents starting new projects with Balka. The layout affects workflow guidance, change records, acceptance scenarios, tests, and project documentation.

## Constraints

Keep the standard paths consistent across application stacks and agent harnesses. Projects can add directories as needed and choose their source layout, test runner, and tool configuration. Integration into existing repositories is deferred to [project adoption](../todo.md#other-work). The content and maintenance of project guidance belong to the [project knowledge intent](../012-project-knowledge/intent.md).

## Open questions

None.

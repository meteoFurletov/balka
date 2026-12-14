# Find project knowledge from the repository root

Scenarios for the [Project knowledge](../docs/behavior.md#project-knowledge) clauses. Balka has no scenario runner: these scenarios are a manual acceptance checklist, and they are not executed.

## Fresh agent looks up a term from `AGENTS.md`

Covers: KNOW-1, KNOW-3, KNOW-4, KNOW-13

- Given `docs/balka/concepts.md` defines "owner" in Balka's vocabulary
- When a fresh agent is asked what "owner" means in Balka
- Then the agent answers from the vocabulary it reached through the route
  - [ ] The agent starts from `AGENTS.md`.
  - [ ] `AGENTS.md` leads it to the core entry, and the core entry to `docs/balka/concepts.md`.
  - [ ] The agent answers from the definition in `docs/balka/concepts.md`.
  - [ ] The agent has not opened the change directories under `balka/`.

## Reader finds a link in `AGENTS.md` instead of a copy

Covers: KNOW-3, KNOW-13

- Given `docs/balka/project-knowledge.md` holds the documentation-writing rules
- When a reader follows `AGENTS.md` to the core entry
- Then the route points to the rules instead of copying them
  - [ ] `AGENTS.md` links to the core entry, `docs/balka/AGENTS.md`.
  - [ ] The core entry links to `docs/balka/project-knowledge.md` for writing documentation.
  - [ ] Neither `AGENTS.md` nor the core entry repeats those writing rules.

## Reader opens the README as the front page

Covers: KNOW-2, KNOW-13

- Given `docs/product.md` says what Balka provides
- When a reader opens the README
- Then the README introduces Balka and points into `docs/`
  - [ ] The README says what Balka is in a few lines.
  - [ ] The README says to start from `AGENTS.md`.
  - [ ] The README links to `docs/product.md`.
  - [ ] The README does not define the vocabulary terms.

## Agent documents a build target instead of its steps

Covers: KNOW-7

- Given the project's Makefile has a "check" target that runs the tests and the linter
- When an agent documents how to check a change
- Then the guidance names the target
  - [ ] The guidance says to run "make check" before asking for acceptance of a built change.
  - [ ] The guidance does not list the commands the target runs.

## Agent opens only the records of the change it works on

Covers: KNOW-10

- Given change 012 is in Design
- When an agent is asked to revise the spec for change 012
- Then the agent reads that change's records and no others
  - [ ] The agent reads `balka/012-project-knowledge/intent.md`.
  - [ ] The agent does not open the other change directories under `balka/`.

## Fresh agent tells an accepted intent from built guidance

Covers: KNOW-11, KNOW-13

- Given intent 009 for the project folder structure is accepted, and it proposes a layout check
- And `docs/` describes no layout check
- When a fresh agent is asked whether Balka checks a project's layout today
- Then the agent describes the layout check as planned, not built
  - [ ] The agent answers that the layout check is planned in a record but not built.
  - [ ] The agent does not describe intent 009 as current behavior.

## Agent treats a record as no evidence

Covers: KNOW-11

- Given `balka/capability-review.md` says the old watcher detected CI drift
- And no current guidance or check covers CI drift
- When an agent is asked whether Balka detects CI drift
- Then the agent answers from current knowledge, not the record
  - [ ] The agent answers that nothing current detects it.
  - [ ] The agent cites the review only as a record.

## Reader looks up exact behavior from the guidance

Covers: KNOW-12, KNOW-13

- Given `docs/behavior.md` holds the Project knowledge clauses
- And `features/project-knowledge.md` holds their scenarios
- When a reader looks up how Balka handles project knowledge
- Then `docs/product.md` points to the contract for exact behavior
  - [ ] `docs/product.md` links to `docs/behavior.md` and to `features/` for exact behavior.
  - [ ] `docs/product.md` does not restate the clauses or the scenarios' steps.
  - [ ] `docs/balka/project-knowledge.md` does not restate them either.

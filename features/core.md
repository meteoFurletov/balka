# Use the core in a project

Scenarios for the [Core](../docs/behavior.md#core) clauses. Balka has no scenario runner: these scenarios are a manual acceptance checklist, and they are not executed.

Some scenarios here describe a project that imports orders and has adopted Balka. Dana owns it. Its `balka/` holds the core next to the project's numbered change directories and `balka/todo.md`, and its own `docs/product.md`, `docs/behavior.md`, `features/`, `docs/deploy.md`, and `docs/maintain.md` are at the standard paths.

## Reader finds what the core holds

Covers: CORE-1, CORE-2

- Given Balka's repository at a released version
- When a reader lists `balka/`
- Then everything a project receives is in that one directory, and the README explains it
  - [ ] `balka/README.md` says what Balka is, what the directory holds, and that the numbered directories and `balka/todo.md` are the project's own.
  - [ ] The directory holds the core entry, the concepts, the loop guidance with the verifier's definition, the rules for project knowledge and for designing for present needs, the adoption and update procedures, `VERSION`, and the release notes.
  - [ ] Nothing in the core tells a project to take any other file from Balka's repository.

## Agent in a project starts a stage from the root

Covers: CORE-3, CORE-4

- Given Dana has accepted the built change "Import orders" in the orders project
- When an agent asked to start Deploy for it follows the project's root `AGENTS.md`
- Then the core leads the agent to the orders project's own delivery procedure
  - [ ] Root `AGENTS.md` sends the agent to `balka/AGENTS.md`.
  - [ ] The core entry sends it to `balka/loop/deploy-stage.md` and to `docs/deploy.md`.
  - [ ] The `docs/deploy.md` the agent reads is the orders project's, with its targets `staging` and `production`.
  - [ ] The agent reads nothing about Balka's own targets.

## Reader opens a project's root `AGENTS.md`

Covers: KNOW-3, CORE-3

- Given the orders project has adopted Balka
- When a reader opens its root `AGENTS.md`
- Then the reader finds a short route, not the process
  - [ ] It says what the orders project is and how to find its documents.
  - [ ] It names the few rules every task needs, such as that a question is not permission to change files.
  - [ ] It sends work on a change to `balka/AGENTS.md`.
  - [ ] It does not describe the stages, who accepts them, or how a stage ends; `balka/AGENTS.md` and the guidance it routes to do.

## Reader checks that the core reads the same in any project

Covers: CORE-4, CORE-5

- Given the core as Balka's repository holds it
- When a reader follows every link and path in the core
- Then each one stays inside the core or is a standard path
  - [ ] Every relative link resolves inside the core or to a standard path.
  - [ ] No document in the core cites a clause ID of Balka's contract, such as `DEPLOY-5`, or links to one of Balka's scenarios.
  - [ ] No document in the core names Balka's own targets, its triager, or one of its change directories.

## Agent works on a change to Balka itself

Covers: CORE-6

- Given the owner has accepted an intent in Balka's own repository
- When an agent asked to start Design for it follows root `AGENTS.md`
- Then the agent takes the route any project's agent takes
  - [ ] Root `AGENTS.md` sends the agent to `balka/AGENTS.md`, and the core entry to `balka/loop/design-stage.md`.
  - [ ] The clauses the agent edits are in Balka's `docs/behavior.md`, and the scenarios in Balka's `features/`, outside the core.

## Agent in a project is asked to change a rule of the loop

Covers: CORE-7, CORE-8

- Given the core says Build's plan is accepted before implementation
- When Dana asks the agent to make the orders project build small fixes without an accepted plan
- Then the rule goes into the project's own documents, and the core stays as it is
  - [ ] The agent writes the rule in the project's document in `docs/` for how it develops, or in root `AGENTS.md` if every task needs it.
  - [ ] The agent creates no special file for it.
  - [ ] The agent changes no file of the core.

## Agent follows a project rule that differs from the core

Covers: CORE-9

- Given the orders project's `docs/development.md` says that a small fix is built without an accepted plan
- And Dana has accepted the design of a small fix
- When the agent starts Build for it
- Then the agent builds as the project's rule says
  - [ ] The agent writes no `plan.md` for acceptance and asks Dana for none.
  - [ ] Everything else in Build follows `balka/loop/build-stage.md`.

## Reader tells Balka's rules from the project's

Covers: CORE-10

- Given the orders project's `docs/development.md` holds the rule about small fixes
- When a reader asks whose rule it is
- Then the reader can tell from where the rule is
  - [ ] The rule is in `docs/development.md`, outside the core, so it is the project's.
  - [ ] The rule that a plan is accepted before implementation is in `balka/loop/build-stage.md`, in the core, so it is Balka's.

## Agent adds a term every project uses to Balka

Covers: CORE-11, CORE-12

- Given a change to Balka in Design adds a term that every project will use
- When the agent writes the term down
- Then the term goes into the core's concepts, as Balka's own documents say, which also cover the version
  - [ ] Balka's documents outside the core name `balka/concepts.md` as the place, in place of `docs/product.md`.
  - [ ] The agent defines the term in `balka/concepts.md` before any clause uses it.
  - [ ] Balka's documents outside the core also say that a change to the core raises the version and writes its release notes.

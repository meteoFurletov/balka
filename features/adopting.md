# Adopt Balka in a project

Scenarios for the [Adopting](../docs/behavior.md#adopting) clauses. Balka has no scenario runner: these scenarios are a manual acceptance checklist, and they are not executed.

The project in these scenarios imports orders and is modelled on Steppe, the project the adoption is designed against. Dana owns it. Before adoption it has:

- a root `AGENTS.md` that says what the project is and names its commands, and also holds two long sections: one on how the earlier process ran, which says that a plan is never accepted separately, and one on the design system;
- `docs/estate.md`, which holds the project's names and facts, and a section on how changes land: the targets, the deploy command, and the rollback;
- `features/orders.feature` and `features/returns.feature`, Gherkin files with step code under `features/steps/`, which `npm run scenarios` runs;
- the change records `balka/001-first-import` to `balka/020-returns`, written by an earlier process, each with an intent, a spec that numbers its requirements `R1`, `R2`, and so on, and a plan;
- no core in `balka/`, no `changes/`, and no `docs/product.md`, `docs/behavior.md`, `docs/deploy.md`, `docs/maintain.md`, or `changes/todo.md`.

Balka's newest released version is 1.1.

## Agent finds how to adopt Balka

Covers: ADOPT-1, ADOPT-2

- Given Dana asks an agent to adopt Balka in the orders project
- When the agent starts from Balka's README
- Then it follows one procedure and takes a released version
  - [ ] Balka's root README links to `balka/README.md` and to `balka/adopt.md`.
  - [ ] The agent gets Balka at the tag `v1.1` with Git, and installs nothing.
  - [ ] The agent does not take the core from Balka's `main`.

## Agent reports before it writes

Covers: ADOPT-3

- Given the agent has read the orders project and found no conflict
- When the agent is ready to adopt
- Then Dana hears what adoption will do before any file changes
  - [ ] The agent tells Dana that the project receives the core in `balka/` at version 1.1.
  - [ ] The agent tells Dana that it will move `docs/estate.md` into `docs/product.md` and `docs/deploy.md`, and the change records from `balka/` to `changes/`.
  - [ ] The agent tells Dana that the project has to write `docs/maintain.md`, `docs/behavior.md`, and `changes/todo.md`.
  - [ ] The project's files are unchanged when the report is sent.

## Agent meets a conflict

Covers: ADOPT-4

- Given the orders project also has a `docs/behavior.md` that holds notes on customer behavior, not clauses
- When the agent reads the project before adopting
- Then the agent reports the conflict and writes nothing
  - [ ] The agent tells Dana that `docs/behavior.md` holds something other than a behavior contract, and asks what to do with it.
  - [ ] The agent does not overwrite, move, or rename `docs/behavior.md`.
  - [ ] The agent has not copied the core or changed any other file.

## Project receives the core

Covers: ADOPT-5, CORE-1

- Given Dana has heard the report and there is no conflict
- And the agent has moved the project's change records out of `balka/`
- When the agent takes in the core
- Then the project's `balka/` is Balka's, unchanged, and holds nothing else
  - [ ] Comparing the project's `balka/` with Balka's at `v1.1` shows no difference.
  - [ ] None of Balka's own change directories came with the core.
  - [ ] `balka/VERSION` in the project says `1.1`.
  - [ ] No other file of Balka's repository is in the project: not its `docs/behavior.md`, its `features/`, its `docs/deploy.md`, or anything from its `changes/`.

## Agent adds the short passage to root `AGENTS.md`

Covers: ADOPT-7, KNOW-3

- Given the project has received the core
- When the agent edits root `AGENTS.md`
- Then the route to Balka is there in a few lines, and the project's own text stays
  - [ ] Root `AGENTS.md` says how to find the project's documents and where its product knowledge and contract are.
  - [ ] Root `AGENTS.md` sends work on a change to `balka/AGENTS.md`.
  - [ ] Root `AGENTS.md` says that the contract changes only in Design and that a question is not permission to change files.
  - [ ] Root `AGENTS.md` still says what the project is and names its commands.
  - [ ] Root `AGENTS.md` does not describe the stages.

## Agent routes input data from root `AGENTS.md`

Covers: ADOPT-7, KNOW-3

- Given the project has received the core
- When the agent adds the short passage to root `AGENTS.md`
- Then data the owner hands over has a route
  - [ ] Root `AGENTS.md` sends an agent that is handed data to `balka/AGENTS.md`.
  - [ ] Root `AGENTS.md` does not describe how the data is handled.

## Agent shortens a long root `AGENTS.md`

Covers: ADOPT-17

- Given root `AGENTS.md` holds a long section on the design system
- When the agent comes to root `AGENTS.md`
- Then Dana decides what moves out, and nothing is lost
  - [ ] The agent proposes to Dana to move the design-system section to a document in `docs/`.
  - [ ] The agent does not move it before Dana answers.
  - [ ] After Dana agrees, the section is in `docs/` with the wording it had, and root `AGENTS.md` no longer holds it.

## Agent reuses the project's documents

Covers: ADOPT-8, ADOPT-9

- Given `docs/estate.md` holds the project's names and facts, and how its changes land
- And root `AGENTS.md` and the README link to `docs/estate.md`
- When the agent sets up `docs/product.md` and `docs/deploy.md`
- Then the knowledge moves to the standard paths and is not written twice
  - [ ] The names and facts are in `docs/product.md`, with the wording they had.
  - [ ] The targets, the deploy command, and the rollback are in `docs/deploy.md`.
  - [ ] `docs/estate.md` is gone, and nothing it said is in two documents.
  - [ ] The links in root `AGENTS.md` and the README go to the new documents.

## Agent asks about a rule that differs from the core

Covers: ADOPT-10

- Given root `AGENTS.md` says that a plan is never accepted separately
- And the core says Build's plan is accepted before implementation
- When the agent comes to that rule
- Then Dana decides what becomes of it
  - [ ] The agent asks Dana whether the project keeps the rule about plans, in its own documents, or drops it.
  - [ ] The agent neither drops the rule nor moves it before Dana answers.

## Project keeps its scenarios

Covers: ADOPT-11

- Given `features/orders.feature` and `features/returns.feature` are the project's accepted scenarios, readable, in one shape, and run by `npm run scenarios`
- When the agent sets up `docs/behavior.md`
- Then the scenarios stay as they are, and the contract points to them
  - [ ] The `.feature` files and the step code are unchanged, and `npm run scenarios` still runs them.
  - [ ] `docs/behavior.md` has a heading for orders and one for returns, each linking to its scenario file.
  - [ ] `docs/behavior.md` holds no clause that the agent wrote for them.

## Agent finds scenarios that cannot serve as a contract

Covers: ADOPT-16

- Given the orders project has, in place of the `.feature` files, a `features/notes.txt` with loose test ideas in no common shape, which nothing runs
- When the agent reports before adopting
- Then Dana hears that the project has no usable scenarios, and decides what replaces them
  - [ ] The agent tells Dana that `features/notes.txt` is not in a usable state, and why.
  - [ ] The agent asks Dana whether to bring the notes into the scenario shape or to write the project's scenarios from scratch.
  - [ ] `docs/behavior.md` does not link to `features/notes.txt` as the contract.

## Project keeps its change records, in `changes/`

Covers: ADOPT-12

- Given the records `balka/001-first-import` to `balka/020-returns`, some of which link to `docs/estate.md`
- When the agent finishes adopting
- Then the records are in `changes/` with their numbers, and are otherwise as they were
  - [ ] `changes/001-first-import` to `changes/020-returns` hold the files the records had, with no line changed, including the links to `docs/estate.md`.
  - [ ] `balka/` holds no numbered directory.
  - [ ] The next change of the project gets the directory `changes/021-…`.

## Agent writes a document the project lacks

Covers: ADOPT-13, ADOPT-6

- Given nothing in the orders project says what is observed after a delivery or who triages findings
- When the agent writes `docs/maintain.md`
- Then what the project does not say comes from Dana, not from the agent or from Balka
  - [ ] The agent asks Dana what is observed after a delivery and who triages findings.
  - [ ] `docs/maintain.md` holds Dana's answers.
  - [ ] `docs/maintain.md` holds nothing copied from Balka's own maintenance procedure.

## Agent runs the adoption again

Covers: ADOPT-14

- Given the orders project has adopted Balka 1.1, except that it has no `changes/todo.md` yet
- When an agent follows `balka/adopt.md` again
- Then only what is missing is done
  - [ ] The agent reports that the core at 1.1 and the project's documents are in place.
  - [ ] The core, root `AGENTS.md`, `docs/product.md`, `docs/behavior.md`, `docs/deploy.md`, and `docs/maintain.md` are unchanged.
  - [ ] The agent creates `changes/todo.md`.

## Agent ends the adoption

Covers: ADOPT-15

- Given the agent has taken in the core and set up the project's documents
- And Dana has not yet said who triages findings
- When the agent finishes
- Then Dana knows what the project has and what is left
  - [ ] The agent tells Dana the project has the core at version 1.1.
  - [ ] The agent names the documents it moved and the ones it wrote.
  - [ ] The agent says that `docs/maintain.md` still lacks the person who triages findings.

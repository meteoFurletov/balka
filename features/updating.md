# Keep a project's core current

Scenarios for the [Updating](../docs/behavior.md#updating) clauses. Balka has no scenario runner: these scenarios are a manual acceptance checklist, and they are not executed.

The orders project, which Dana owns, adopted Balka at version 1.0. Its `docs/loop.md` holds one rule: accepted work lands by a pull request into `main`, in place of the push in `balka/loop/AGENTS.md`. Balka has since released two versions:

- 1.1, whose release notes say that the verifier's definition changed and that a project has nothing to do;
- 1.2, whose release notes say that `balka/loop/AGENTS.md` changed how a stage ends, that `balka/loop/verifier.md` moved to `balka/verifier.md`, and that a project adds to its `docs/deploy.md`, for each target, who is told when a delivery fails.

## Agent says which Balka the project has

Covers: UPDATE-1, UPDATE-2, UPDATE-3

- Given Dana asks which Balka the orders project has and whether there is a newer one
- When the agent follows the core entry to `balka/update.md`
- Then Dana learns the project's version and what the newer ones change
  - [ ] The agent reads `1.0` from the project's `balka/VERSION`.
  - [ ] The agent tells Dana that 1.1 and 1.2 are released.
  - [ ] The agent tells Dana, from the release notes, what each changes and that 1.2 asks for an addition to `docs/deploy.md`.
  - [ ] The agent has changed no file.

## Agent takes the newest released version

Covers: UPDATE-4, UPDATE-5

- Given the project's core matches Balka's at `v1.0`
- And Balka's working branch holds a version 1.3 that is not released
- When Dana asks the agent to update
- Then the project's core becomes that of 1.2, and nothing else changes on its own
  - [ ] The agent follows the `balka/update.md` of 1.2.
  - [ ] Comparing the project's core with Balka's at `v1.2` shows no difference: `balka/loop/verifier.md` is gone and `balka/verifier.md` is there.
  - [ ] `balka/VERSION` says `1.2`, not `1.3`.
  - [ ] `docs/product.md`, `docs/behavior.md`, `features/`, `docs/loop.md`, the numbered change directories, and `balka/todo.md` are unchanged.

## Agent finds the core was edited in the project

Covers: UPDATE-6

- Given someone edited `balka/loop/build-stage.md` in the orders project
- When Dana asks the agent to update
- Then the agent reports the edit and replaces nothing
  - [ ] The agent tells Dana that `balka/loop/build-stage.md` differs from Balka's at `v1.0`, and shows the difference.
  - [ ] No file of the core has changed, and `VERSION` still says `1.0`.

## Agent reports what the release notes ask of the project

Covers: UPDATE-7

- Given the agent has replaced the project's core with that of 1.2
- And `docs/deploy.md` names nobody to tell when a delivery to `staging` or `production` fails
- When the agent comes to what the release notes of 1.1 and 1.2 ask of a project
- Then Dana hears what the project has to do, and the project's documents stay as they are
  - [ ] The agent tells Dana that 1.1 asks nothing of the project.
  - [ ] The agent tells Dana that 1.2 asks for an addition to `docs/deploy.md`: who is told, for each target, when a delivery fails.
  - [ ] `docs/deploy.md` is unchanged.

## Agent points to a loop rule the update touches

Covers: UPDATE-8

- Given the project's loop rule names `balka/loop/AGENTS.md` as the core document it replaces
- When the agent updates to 1.2, which changes that document
- Then the loop rule stays, and Dana hears that it needs another look
  - [ ] `docs/loop.md` is unchanged.
  - [ ] The agent tells Dana that 1.2 changed `balka/loop/AGENTS.md`, which the pull-request rule replaces.

## Agent ends the update

Covers: UPDATE-9

- Given the agent has updated the orders project from 1.0 to 1.2
- When the agent finishes
- Then Dana knows what changed and what is left to her
  - [ ] The agent tells Dana the project had 1.0 and has 1.2.
  - [ ] The agent repeats what 1.2 asks of the project and which loop rule to look at again.

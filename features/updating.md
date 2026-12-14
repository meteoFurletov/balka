# Keep a project's core current

Scenarios for the [Updating](../docs/behavior.md#updating) clauses. Balka has no scenario runner: these scenarios are a manual acceptance checklist, and they are not executed.

The orders project, which Dana owns, adopted Balka at version 1.0. Its `docs/loop.md` holds one rule: accepted work lands by a pull request into `main`, in place of the push in `docs/balka/loop/AGENTS.md`. Balka has since released two versions:

- 1.1, whose release notes say that the verifier's definition changed and that a project has nothing to do;
- 1.2, whose release notes say that `docs/balka/loop/AGENTS.md` changed how a stage ends, that `docs/balka/loop/verifier.md` moved to `docs/balka/verifier.md`, and that a project adds to its `docs/deploy.md`, for each target, who is told when a delivery fails.

## Agent says which Balka the project has

Covers: UPDATE-1, UPDATE-2, UPDATE-3

- Given Dana asks which Balka the orders project has and whether there is a newer one
- When the agent follows the core entry to `docs/balka/update.md`
- Then Dana learns the project's version and what the newer ones change
  - [ ] The agent reads `1.0` from the project's `docs/balka/VERSION`.
  - [ ] The agent tells Dana that 1.1 and 1.2 are released.
  - [ ] The agent tells Dana, from the release notes, what each changes and that 1.2 asks for an addition to `docs/deploy.md`.
  - [ ] The agent has changed no file.

## Agent takes the newest released version

Covers: UPDATE-4, UPDATE-5

- Given the project's `docs/balka/` matches Balka's at `v1.0`
- And Balka's working branch holds a version 1.3 that is not released
- When Dana asks the agent to update
- Then the project's core becomes that of 1.2, and nothing else changes on its own
  - [ ] The agent follows the `docs/balka/update.md` of 1.2.
  - [ ] Comparing the project's `docs/balka/` with Balka's at `v1.2` shows no difference: `docs/balka/loop/verifier.md` is gone and `docs/balka/verifier.md` is there.
  - [ ] `docs/balka/VERSION` says `1.2`, not `1.3`.
  - [ ] `docs/product.md`, `docs/behavior.md`, `features/`, `docs/loop.md`, and the change records are unchanged.

## Agent finds the core was edited in the project

Covers: UPDATE-6

- Given someone edited `docs/balka/loop/build-stage.md` in the orders project
- When Dana asks the agent to update
- Then the agent reports the edit and replaces nothing
  - [ ] The agent tells Dana that `docs/balka/loop/build-stage.md` differs from Balka's at `v1.0`, and shows the difference.
  - [ ] No file in `docs/balka/` has changed, and `VERSION` still says `1.0`.

## Agent does what the release notes ask

Covers: UPDATE-7, LOOP-24

- Given the agent has replaced the project's core with that of 1.2
- And `docs/deploy.md` names nobody to tell when a delivery to `staging` or `production` fails
- When the agent comes to what the release notes of 1.1 and 1.2 ask of a project
- Then the project's delivery procedure gains what 1.2 asks for, from Dana's answer
  - [ ] The agent does nothing for 1.1.
  - [ ] The agent asks Dana who is told for each target, and adds the answer to `docs/deploy.md`.
  - [ ] The rest of `docs/deploy.md` is unchanged.

## Agent meets a step that contradicts the project's text

Covers: UPDATE-7

- Given the agent has replaced the project's core with that of 1.2
- And `docs/deploy.md` already says that nobody is told when a delivery to `staging` fails, because it is retried
- When the agent comes to what the release notes of 1.2 ask of a project
- Then the agent reports the contradiction and leaves the project's text
  - [ ] The agent tells Dana that 1.2 asks for a person for `staging` and that `docs/deploy.md` says there is none.
  - [ ] The sentence about `staging` in `docs/deploy.md` is unchanged.

## Agent points to a loop rule the update touches

Covers: UPDATE-8

- Given the project's loop rule names `docs/balka/loop/AGENTS.md` as the core document it replaces
- When the agent updates to 1.2, which changes that document
- Then the loop rule stays, and Dana hears that it needs another look
  - [ ] `docs/loop.md` is unchanged.
  - [ ] The agent tells Dana that 1.2 changed `docs/balka/loop/AGENTS.md`, which the pull-request rule replaces.

## Agent ends the update

Covers: UPDATE-9

- Given the agent has updated the orders project from 1.0 to 1.2
- When the agent finishes
- Then Dana knows what changed and what was left to her
  - [ ] The agent tells Dana the project had 1.0 and has 1.2.
  - [ ] The agent names what it added to `docs/deploy.md`.
  - [ ] The agent repeats what it reported instead of changing.

# Test the agent configuration like code

Scenarios for the [Continuous evals](../docs/behavior.md#continuous-evals) clauses. They are Markdown checklists, which `make specs` runs.

The project in these scenarios steers its agents with `AGENTS.md` and the guidance it links to.

## Owner keeps an eval suite for the agent configuration

Covers: EVAL-1

- Given the project's agents follow `AGENTS.md`
- When the owner looks for how the configuration is tested
- Then there is a suite of real tasks with their accepted outcomes
  - [ ] Each task in the suite is a real task with its accepted outcome.

## CI runs the evals on a configuration change

Covers: EVAL-2

- Given a pull request changes `AGENTS.md`
- When CI runs for the pull request
- Then the eval suite runs
  - [ ] The CI run reports the suite's pass rate.

## CI runs the evals on a schedule

Covers: EVAL-2

- Given nothing in the agent configuration has changed
- When the scheduled time comes
- Then CI runs the eval suite
  - [ ] A scheduled CI run reports the suite's pass rate.

## Change that lowers the pass rate waits for review

Covers: EVAL-3

- Given the eval suite passes 18 of 20 tasks on the working branch
- When a pull request that changes the guidance passes 15 of 20
- Then the change does not merge without review
  - [ ] The pull request shows that the pass rate fell.
  - [ ] The pull request does not merge until someone reviews the fall.

## Incident adds a task that stays

Covers: EVAL-4

- Given an agent following the guidance committed an edit at acceptance that no one had verified
- When the incident is recorded
- Then the suite tests it from then on
  - [ ] The suite has a task that reproduces the incident, with its accepted outcome.
  - [ ] The task is still in the suite in later runs.

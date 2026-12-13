# Run a project's scenarios

Scenarios for the [Scenario runner](../docs/behavior.md#scenario-runner) clauses. They are Markdown checklists, which `make specs` runs.

These scenarios describe a project that imports orders, whose scenarios are pytest tests under `features/` and run with `make specs`.

## Contributor runs a project's scenarios as tests

Covers: RUN-1

- Given the scenario "Dana imports a returned order" is a pytest test in `features/order-import.py`
- When a contributor runs `make specs`
- Then the runner executes the scenario as written, as a test
  - [ ] The output has a result for "Dana imports a returned order".
  - [ ] No step code or second copy of the scenario exists outside `features/order-import.py`.

## Runner reports each scenario's outcome

Covers: RUN-2, RUN-3

- Given "Dana imports a returned order" fails because the summary counts the order twice
- And "Dana imports an order without a date" stops because a test fixture is missing
- When the runner finishes
- Then each outcome is reported for what it is
  - [ ] "Dana imports a returned order" is reported as failed, with the expectation on the count that was not met.
  - [ ] "Dana imports an order without a date" is reported as not run because of a setup error, not as failed or passed.

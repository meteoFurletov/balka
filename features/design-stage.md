# Agree on the behavior contract and its scenarios

Scenarios for the [Design stage](../docs/behavior.md#design-stage) clauses. Balka has no scenario runner: these scenarios are a manual acceptance checklist, and they are not executed.

Most scenarios here describe a project that imports orders, whose contract has a feature "Order import" with clauses `IMPORT-1` to `IMPORT-3`. Dana owns the change "Import orders" and its Design stage.

## Agent finds the Design guidance from the root

Covers: DESIGN-1

- Given Dana has accepted the intent in `balka/013-import-orders`
- When an agent asked to start Design for it follows root `AGENTS.md`
- Then the agent reads the Design guidance before it designs
  - [ ] The agent reads `docs/balka/loop/design-stage.md` before writing `spec.md`.

## Agent defines a new term before a clause uses it

Covers: DESIGN-2

- Given the accepted intent speaks of returned orders
- And `docs/product.md` does not define "returned order"
- When the agent writes the clauses for importing returned orders
- Then the term is defined before the clauses use it
  - [ ] `docs/product.md` defines "returned order".
  - [ ] The new clauses say "returned order", not another name for it.

## Agent writes the clauses before their scenarios

Covers: DESIGN-3

- Given the accepted intent asks for importing returned orders
- And `docs/behavior.md` has no clause about returned orders
- When the agent designs the change
- Then each layer exists before the one that depends on it
  - [ ] The clause about returned orders is in `docs/behavior.md` before a scenario covers it.
  - [ ] The design changes no implementation code.

## Agent adds a clause to its feature in the contract

Covers: DESIGN-4

- Given `docs/behavior.md` has the feature "Order import"
- When the agent writes the clause that returned orders are imported
- Then the clause joins its feature in the one contract
  - [ ] The clause is under "Order import" in `docs/behavior.md`.
  - [ ] No other file in the project holds requirements as clauses.

## Agent keeps clause IDs stable

Covers: DESIGN-5

- Given the change rewords `IMPORT-2`, retires `IMPORT-3`, and adds one requirement
- When the agent edits `docs/behavior.md`
- Then no clause ID changes its meaning
  - [ ] The reworded clause is still `IMPORT-2`.
  - [ ] The new clause is `IMPORT-4`.
  - [ ] No requirement uses `IMPORT-3`.

## Agent splits a compound requirement

Covers: DESIGN-6

- Given the accepted intent says each imported file is validated and Dana gets a summary of the import by email
- When the agent writes the clauses
- Then validation and the summary can change on their own
  - [ ] One clause states how the file is validated.
  - [ ] Another clause, with its own ID, states the email summary.

## Agent states what does not happen

Covers: DESIGN-7

- Given the accepted intent says orders are imported only after Dana confirms the preview
- When the agent writes the clause
- Then the clause states the outcome without the confirmation
  - [ ] The clause says that no order is imported when Dana does not confirm the preview.

## Agent refers to a rule instead of restating it

Covers: DESIGN-8

- Given `IMPORT-2` says an order that is already imported is skipped
- And the change adds importing orders from Excel files under the same rule
- When the agent writes the clause for Excel files
- Then the rule stays in one clause
  - [ ] The new clause refers to `IMPORT-2`.
  - [ ] The new clause does not restate when an order is skipped.

## Agent writes a scenario in the repository's language

Covers: DESIGN-9, DESIGN-10, DESIGN-11

- Given the project is written in Python and runs its scenarios with pytest
- And `features/order_import.py` holds the scenarios for "Order import"
- When the agent writes a scenario for `IMPORT-4`
- Then the scenario is one readable, executable test in the feature's file
  - [ ] The scenario is a test in `features/order_import.py`.
  - [ ] Its name says who acts and what they do.
  - [ ] It states `Given`, one `When`, and a `Then`, and names `IMPORT-4` as covered.
  - [ ] No `.feature` file or step code is added for it.

## Agent splits a scenario with two actions

Covers: DESIGN-11

- Given a draft scenario in which Dana uploads a file and then confirms the preview
- And each action has its own expected result
- When the agent checks the scenario's shape
- Then each action has its own scenario
  - [ ] The upload and the confirmation are separate scenarios, each with one `When`.

## Agent adds a scenario for new behavior

Covers: DESIGN-12

- Given an accepted scenario whose `Then` is that an order already imported is skipped
- And the change adds that the import summary lists skipped orders
- When the agent writes the scenarios for the change
- Then the new behavior gets its own scenario
  - [ ] A new scenario checks that the summary lists the skipped order.
  - [ ] The accepted scenario is unchanged and does not check the summary.

## Runner reports clause coverage

Covers: DESIGN-13

- Given the project's runner reads the clause IDs each scenario covers
- And a scenario covers `IMPORT-9`, which `docs/behavior.md` does not have
- And no scenario covers `IMPORT-1`
- When the runner runs the scenarios
- Then the run reports both coverage problems
  - [ ] The run rejects the scenario that covers `IMPORT-9`.
  - [ ] The run lists `IMPORT-1` as covered by no scenario.

## Agent writes scenarios as a checklist without a runner

Covers: DESIGN-14, DESIGN-15

- Given the project has no scenario runner
- When the agent writes the scenarios for a change
- Then the scenarios are a checklist that nobody has run
  - [ ] Each scenario is a Markdown checklist in its feature's file in `features/`, with the parts DESIGN-11 names.
  - [ ] The spec says the scenarios have not been run.

## Agent links the spec to the contract

Covers: DESIGN-16, DESIGN-17, DESIGN-21

- Given the change adds `IMPORT-4` and the scenario "Dana imports a returned order"
- When the agent writes `spec.md`
- Then the spec points to the contract instead of copying it
  - [ ] The spec links to the intent, to `IMPORT-4` in `docs/behavior.md`, and to the new scenario.
  - [ ] The spec does not copy the text of `IMPORT-4` or of the scenario.
  - [ ] The spec holds the design Build plans against.

## Agent explains a change to existing behavior

Covers: DESIGN-18

- Given the change rewords `IMPORT-2` so that an order already imported is reported instead of skipped
- When the agent writes `spec.md`
- Then the spec says why the behavior changes
  - [ ] The spec links to `IMPORT-2` and says why it changes.
  - [ ] The spec names each scenario for `IMPORT-2` that changes and says why.

## Agent names the scenarios that protect kept behavior

Covers: DESIGN-19

- Given the change must keep skipping orders that are already imported
- And the scenario "Dana imports a file with an order already imported" covers that
- When the agent writes `spec.md`
- Then the spec shows what protects the kept behavior
  - [ ] The spec names that scenario as covering behavior the change keeps.

## Agent reports missing coverage

Covers: DESIGN-20

- Given the change must keep rejecting files of more than 1,000 rows
- And no scenario covers that limit
- When the agent writes `spec.md`
- Then the gap goes to the owner
  - [ ] The agent tells Dana in chat that no scenario covers the row limit.
  - [ ] The agent adds no scenario for the row limit that Dana has not asked for.

## Agent shows a new scenario fails for the missing behavior

Covers: DESIGN-22

- Given the project runs its scenarios with pytest
- And the agent has written a scenario for importing a returned order, which the code does not support yet
- When the agent runs the new scenario before asking for acceptance
- Then the failure shows that the behavior is missing
  - [ ] The scenario fails because the returned order is not imported.
  - [ ] The agent shows Dana that failure.

## Agent does not count a setup error as a failing scenario

Covers: DESIGN-22

- Given the project runs its scenarios with pytest
- And a new scenario stops with an error that a test fixture is missing
- When the agent runs it before asking for acceptance
- Then the setup error is not presented as missing behavior
  - [ ] The agent does not show the error to Dana as the scenario failing.

## Agent lists a new scenario that already passes

Covers: DESIGN-23

- Given the agent has written a scenario that an order without a date is rejected
- And the code already rejects orders without a date
- When the agent runs the new scenarios before asking for acceptance
- Then Dana can tell real coverage from a check that tests nothing
  - [ ] The agent lists the scenario as already passing.
  - [ ] The agent says it passes because the code already rejects orders without a date.

## Agent keeps the shared checks passing

Covers: DESIGN-24

- Given the project's shared checks run every scenario on each push
- And the project marks scenarios that fail on purpose as expected to fail
- When the agent commits an accepted design whose new scenario fails
- Then the shared checks still pass
  - [ ] The new scenario carries the expected-to-fail marker.
  - [ ] The shared checks pass on the acceptance commit.

## Fresh agent checks the design against the intent

Covers: DESIGN-25

- Given the accepted intent asks for importing orders from CSV files with a preview
- And the draft clauses add importing from Excel files and leave out the preview
- When the agent prepares to ask Dana to accept the design
- Then a check with no prior context has reported both differences
  - [ ] An agent with no prior context compared the intent with the changed clauses and scenarios.
  - [ ] It reported the Excel import as added without being asked for.
  - [ ] It reported the preview as missing.

## Agent asks the owner to read the changed clauses

Covers: DESIGN-26

- Given the design changes `IMPORT-2` and adds `IMPORT-4`
- When the agent asks Dana to accept the design
- Then Dana sees every changed clause
  - [ ] The request presents `IMPORT-2` and `IMPORT-4` for Dana to read.

## Agent names the reviewer the documents require

Covers: DESIGN-27

- Given the project's documents name Kim as the reviewer for designs that change how users sign in
- And the design changes how users sign in
- When the agent asks Dana to accept the design
- Then Dana knows whom to consult
  - [ ] The agent names Kim as the reviewer the documents require for this design.

## Owner sends a design back for more work

Covers: LOOP-5, LOOP-28, LOOP-29

- Given the agent has asked Dana to accept the design for "Import orders"
- When Dana says the preview clause is wrong and does not accept the design
- Then Design continues instead of ending in a rejection
  - [ ] The agent revises the preview clause and asks Dana again.
  - [ ] The agent does not commit "Reject design: Import orders".
  - [ ] Build does not start.

## Builder leaves a wrong scenario as accepted

Covers: DESIGN-29, LOOP-21

- Given an accepted scenario's expectation names the wrong file
- When the builder finds the mistake while making the scenario pass
- Then the fix goes back to Design
  - [ ] The scenario is unchanged in Build.
  - [ ] The agent asks the owner of Design to decide.

## Builder removes the expected-to-fail marker

Covers: DESIGN-30

- Given an accepted scenario is marked expected to fail
- When Build makes the scenario pass
- Then the marker is the only change to the scenario file
  - [ ] The marker is removed.
  - [ ] Nothing else in the scenario file changes.

## Builder rewrites unit tests with the code

Covers: DESIGN-31

- Given Build reworks the import parser
- And the parser's unit tests call functions that the rework removes
- When the builder rewrites those unit tests
- Then the change stays in Build
  - [ ] The unit tests change in Build without going back to Design.
  - [ ] No clause or scenario changes.

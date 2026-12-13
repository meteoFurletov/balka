# Check the work and verify it before the owner sees it

Scenarios for the [Test stage](../docs/behavior.md#test-stage) clauses. They are Markdown checklists, which `make specs` runs.

Most scenarios here describe a project that imports orders, whose contract has a feature "Order import" with clauses `IMPORT-1` to `IMPORT-4`. Dana owns the change "Import orders" in `balka/013-import-orders` and its Build stage, and has accepted its plan. The project runs its scenarios with pytest behind `make specs` unless a scenario says otherwise.

## Agent finds the Test guidance from the root

Covers: TEST-1

- Given an agent is asked how changes are verified in a Balka project
- When the agent follows root `AGENTS.md`
- Then the agent reads the Test guidance
  - [ ] The agent reads `docs/loop/test-stage.md` before answering.

## Builder runs all the scenarios with one command

Covers: TEST-27

- Given the project has scenarios in several files under `features/`
- When the builder runs `make specs`
- Then every scenario runs
  - [ ] The output reports a result for every scenario in `features/`.

## Builder runs the app in a sandbox

Covers: TEST-28

- Given the project's configuration also names the production order database
- When the builder runs `make deploy`
- Then the app runs where the builder can use it, away from production
  - [ ] The app runs on the builder's machine or in a sandbox.
  - [ ] Nothing the builder does reaches the production order database.

## Builder lints the code and the documents

Covers: TEST-29

- Given the change edits `import/csv.py` and `docs/import.md`
- When the builder runs `make lint`
- Then both kinds of file are checked
  - [ ] The output covers `import/csv.py` and `docs/import.md`.

## Builder has a screenshot tool for a user interface

Covers: TEST-30

- Given the change adds an import summary page
- When the builder checks the page it built
- Then the project gives it a browser or screenshot tool
  - [ ] The builder takes a screenshot of the summary page with the tool the project names.

## Builder knows what a healthy result looks like

Covers: TEST-31

- Given the builder has not worked on the project before
- When the builder looks up the project's tools from root `AGENTS.md`
- Then each tool is named once, with an example of a healthy result
  - [ ] The documents name `make specs`, `make deploy`, `make lint`, and the screenshot tool, each in one place.
  - [ ] Each has an example of the output it gives when all is well.

## Builder reports a tool that is missing

Covers: TEST-32

- Given the project has no `make deploy`
- When the builder reports its evidence
- Then the evidence says what could not be checked
  - [ ] The evidence says the app could not be run, so the changed behavior was not used.
  - [ ] The evidence does not say the import works in the app.

## Agent helps a project without a runner choose one

Covers: TEST-33, TEST-34

- Given a project has scenarios in `features/` and nothing that runs them
- When an agent prepares the project's checks for Build
- Then the agent proposes a runner instead of a path without one
  - [ ] The agent proposes a runner that executes the scenario files as written, as `docs/loop/test-stage.md` describes.
  - [ ] The agent does not offer to walk through the scenarios by hand instead.

## Builder fixes what fails as it goes

Covers: TEST-35

- Given "Dana imports a returned order" fails because returned orders are skipped
- When the builder runs the checks again after changing the import
- Then the builder keeps going until the checks pass and the app does what the change promises
  - [ ] The builder runs `make specs` after each fix until the scenario passes.
  - [ ] The builder imports a returned order in the app started by `make deploy`.

## Builder shows the checks' output

Covers: TEST-36

- Given the builder believes the work is complete
- When the builder reports it
- Then the evidence comes from the tools
  - [ ] The report holds the output of `make specs` and `make lint` run after the last change.
  - [ ] The report does not rest on the builder's own account that the checks pass.

## Builder fixes the code, not the failing check

Covers: TEST-37

- Given the scenario "Dana imports a returned order" fails because the summary counts the order twice
- When the builder fixes the failure
- Then the code changes and the check stays as it was
  - [ ] The summary counts the returned order once.
  - [ ] The scenario and its expectations are unchanged.

## Builder matches the interface to the design

Covers: TEST-38

- Given the accepted design shows the import summary with the totals above the list
- And the built page shows the totals below the list
- When the builder compares a screenshot with the design
- Then the builder adjusts the page
  - [ ] The builder moves the totals above the list.
  - [ ] A new screenshot matches the design.

## Verifier reports a check weakened during a fix

Covers: TEST-39

- Given a unit test failed because the summary counted returned orders twice
- And the same work that changed the counting code loosened that test's assertion
- When the verifier checks the change
- Then the loosened test is a finding
  - [ ] The verifier reports the changed assertion as a finding.
  - [ ] The verifier does not count the failure as fixed.

## Builder starts a verifier when the work is done

Covers: TEST-3

- Given the builder believes the work is done
- When the builder finishes its own checks
- Then a verifier in a fresh context checks the work before Dana is asked
  - [ ] The builder starts a verifier as a subagent, a separate session, or a separate run.
  - [ ] The verifier starts with no earlier conversation.
  - [ ] The builder does not ask Dana to accept the built change yet.

## Verifier works without Build's conversation

Covers: TEST-4, TEST-5

- Given the builder discussed in its conversation why it skipped returned orders without a date
- When the verifier starts
- Then the verifier works from the change and its accepted documents
  - [ ] The verifier reads the intent, spec, and plan in `balka/013-import-orders` and the change as Build left it.
  - [ ] The verifier has no access to Build's conversation.

## Verifier uses the app as a person would

Covers: TEST-40, TEST-41

- Given the change lets Dana import returned orders
- When the verifier checks the change
- Then the verifier sees the changed behavior and its neighbors in the running app
  - [ ] The verifier runs `make specs` and the app with `make deploy`.
  - [ ] The verifier imports a returned order.
  - [ ] The verifier imports an ordinary order, the nearest flow the change could break.

## Verifier reports without fixing

Covers: TEST-15, TEST-20

- Given the plan says the summary lists returned orders separately
- And the running app lists them with ordinary orders
- When the verifier finishes
- Then the report names the mismatch and nothing is changed
  - [ ] The report says what the verifier ran and what it saw.
  - [ ] The report names the summary listing as not matching the plan.
  - [ ] The verifier changes no files.

## Every Build uses the same verifier

Covers: TEST-42

- Given one change is built with one agent harness and another change with a different one
- When each builder starts its verifier
- Then both verifiers have the same definition
  - [ ] Each builder gives its verifier `docs/loop/verifier.md`.
  - [ ] No other document in the repository defines the verifier.

## Builder fixes a finding and starts a fresh verifier

Covers: TEST-16, TEST-26, LOOP-20

- Given the verifier reported that the summary lists returned orders with ordinary ones
- When the builder fixes the summary
- Then a fresh verifier checks the fixed work, without Dana
  - [ ] The builder starts a new verifier on the fixed work.
  - [ ] The builder keeps going until a verifier reports nothing open.
  - [ ] Dana is not asked about the finding or the rounds.

## Finding comes back after Build fixed it

Covers: TEST-18

- Given the builder fixed the summary after a verifier reported it
- When a fresh verifier reports the same problem with the summary
- Then Build stops and tells Dana
  - [ ] The builder tells Dana what was reported and what it fixed.
  - [ ] The builder does not start another verifier.

## Verifier finds a contract finding

Covers: TEST-19

- Given the verifier reports that `IMPORT-3` cannot hold together with `IMPORT-4`
- When the builder reads the report
- Then the work stops and the finding goes to the owner
  - [ ] The builder takes the finding to Dana.
  - [ ] The builder does not change `IMPORT-3`, `IMPORT-4`, or their scenarios.

## Builder asks for one acceptance after a clean report

Covers: TEST-22

- Given a verifier reported nothing open
- When the builder asks Dana to accept the built change
- Then Dana sees the evidence and the report together
  - [ ] The request holds the output of the checks and the verifier's last report.
  - [ ] Dana is not asked to accept Test separately.

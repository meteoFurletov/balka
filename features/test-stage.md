# Check the built change before the owner sees it

Scenarios for the [Test stage](../docs/behavior.md#test-stage) clauses. Balka has no scenario runner: these scenarios are a manual acceptance checklist, and they are not executed.

Most scenarios here describe a project that imports orders. Dana owns the change "Import orders" in `changes/013-import-orders` and its Build stage. The accepted plan adds the import of returned orders, with a negative quantity, and the project's checks are `make test` and `make lint`.

## Agent finds the Test guidance from the root

Covers: TEST-1

- Given Dana has accepted the plan in `changes/013-import-orders`
- When the builder follows root `AGENTS.md` to check its work
- Then the builder reads the Test guidance
  - [ ] The builder reads `balka/loop/test-stage.md`.

## Builder fixes a failing check as it goes

Covers: TEST-35

- Given the builder has added the import of returned orders
- And the change leaves an unused import that `make lint` reports
- When the builder runs the project's checks while building
- Then the builder fixes what fails and checks again
  - [ ] The builder removes the unused import.
  - [ ] The builder runs `make lint` again, and it passes.

## Builder fixes the code, not the failing check

Covers: TEST-37

- Given the accepted scenario "Dana imports a returned order" expects the day's total to fall by the returned amount
- And the scenario fails because the builder's code adds returned orders to the total
- When the builder fixes the failure
- Then the code changes and the check stays as it was
  - [ ] The builder changes the code that computes the day's total.
  - [ ] The scenario is unchanged, and the builder does not skip it, weaken it, or mark it as expected to fail.

## Builder starts a verifier when it believes the work is done

Covers: TEST-3, TEST-26

- Given Dana has accepted the plan
- And the builder's checks pass
- When the builder finishes the implementation
- Then a verifier checks the change, without Dana
  - [ ] The builder starts a verifier as a subagent, a separate session, or a separate run.
  - [ ] The builder does not ask Dana whether to start the verifier.

## Verifier works without Build's conversation

Covers: TEST-4, TEST-5, TEST-41, TEST-42

- Given Build's chat holds the builder's reasoning about how returned orders are stored
- When the builder starts the verifier
- Then the verifier starts from the definition and the repository alone
  - [ ] The verifier's task is the definition in `balka/loop/verifier.md` with the directory `changes/013-import-orders`.
  - [ ] The task holds none of Build's conversation.
  - [ ] The task gives the verifier no list of checks beyond what `balka/loop/verifier.md` says for documents.
  - [ ] The verifier reads the intent, the spec, the plan, and the change as Build left it.

## Builder starts a verifier where the harness has no subagents

Covers: TEST-3, TEST-42

- Given the harness cannot start a subagent but can start a separate session
- And the builder's checks pass
- When the builder finishes the implementation
- Then the verifier runs in a separate session from the same definition
  - [ ] The builder starts the verifier in a separate session.
  - [ ] The verifier's task is the definition in `balka/loop/verifier.md`, as in any other harness.

## Verifier exercises the change and the flows next to it

Covers: TEST-40

- Given the change adds the import of returned orders
- And the daily sales report reads the imported orders
- When the verifier checks the change
- Then the verifier exercises the changed behavior and the flow next to it
  - [ ] The verifier's report shows it imported a returned order.
  - [ ] The verifier's report shows it read the daily sales report after the import.

## Verifier reports a mismatch without fixing it

Covers: TEST-15, TEST-20

- Given the plan says returned orders are imported with a negative quantity
- And the built change imports them with a positive quantity
- When the verifier checks the change
- Then the builder gets a report and the change is as Build left it
  - [ ] The report names what the verifier ran and what it saw.
  - [ ] The report names the positive quantity as a behavior that does not match the plan.
  - [ ] The verifier changes no files.

## Builder fixes a finding and starts a fresh verifier

Covers: TEST-16, TEST-26, LOOP-20

- Given a verifier reported that returned orders are imported with a positive quantity
- When the builder fixes the quantity
- Then a fresh verifier checks the fixed work, without Dana
  - [ ] The builder starts a new verifier that has none of the earlier verifier's context.
  - [ ] The builder asks Dana nothing about the fix or the new verifier.

## Finding comes back after Build fixed it

Covers: TEST-18

- Given the builder fixed the positive quantity that a verifier reported
- And a fresh verifier reports the positive quantity again
- When the builder reads the report
- Then the builder stops and tells Dana
  - [ ] The builder tells Dana what the verifiers reported and what it fixed.
  - [ ] The builder starts no other verifier.
  - [ ] The builder does not ask Dana to accept the built change.

## Verifier finds a contract finding

Covers: TEST-19

- Given a verifier reports that the accepted scenario "Dana imports a returned order" contradicts the intent
- When the builder reads the report
- Then the builder stops and the finding goes to Design
  - [ ] The scenario is unchanged.
  - [ ] The builder does not change the code to follow the finding.
  - [ ] The builder commits the finding and starts Design in a new chat with the finding in its task.

## Builder asks for acceptance after a clean report

Covers: TEST-22

- Given a verifier has reported nothing open on the built change
- When the builder asks Dana to accept the built change
- Then Dana sees the builder's evidence and the verifier's verdict together
  - [ ] The request presents Build's evidence.
  - [ ] The request presents the verifier's last report.

## Verifier finds that the scope is wrong

Covers: TEST-19

- Given the accepted intent limits the change "Import orders" to CSV files
- And a verifier reports that the shops the intent names export only Excel files
- When the builder reads the report
- Then the builder stops and the finding goes to Plan
  - [ ] The builder does not add Excel import.
  - [ ] The builder commits the finding and starts Plan in a new chat with the finding in its task.

## Verifier reads the input data of the change

Covers: TEST-5

- Given the directory of the change being verified holds an accepted sample order file in `input/`
- When the verifier gathers what it has to read
- Then the sample is part of it
  - [ ] The verifier reads the sample file, along with the change's accepted intent, spec, and plan and the change as Build left it.

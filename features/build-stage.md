# Plan and build a change against the contract

Scenarios for the [Build stage](../docs/behavior.md#build-stage) clauses. They are Markdown checklists, which `make specs` runs.

Most scenarios here describe a project that imports orders, whose contract has a feature "Order import" with clauses `IMPORT-1` to `IMPORT-4`. Dana owns the change "Import orders" in `balka/013-import-orders` and its Build stage.

## Agent finds the Build guidance from the root

Covers: BUILD-1

- Given Dana has accepted the design in `balka/013-import-orders`
- When an agent asked to start Build for it follows root `AGENTS.md`
- Then the agent reads the Build guidance before it plans
  - [ ] The agent reads `docs/loop/build-stage.md` before writing `plan.md`.

## Agent reads the contract before planning

Covers: BUILD-2

- Given the accepted spec adds `IMPORT-4` and the scenario "Dana imports a returned order"
- And `docs/import.md` describes how the import works
- When the agent prepares to write `plan.md`
- Then the agent plans from the accepted contract and the project as it is
  - [ ] The agent reads the intent, the spec, `IMPORT-4`, and the scenario.
  - [ ] The agent reads the import code and `docs/import.md`.

## Agent changes only the plan before it is accepted

Covers: BUILD-3, BUILD-4

- Given Dana has accepted the design and no plan
- When the agent asks Dana to accept the plan
- Then only the plan has been written
  - [ ] The plan is `balka/013-import-orders/plan.md`.
  - [ ] No other file has changed.

## Agent writes a plan another agent can follow

Covers: BUILD-5, BUILD-6, BUILD-8

- Given the accepted spec adds `IMPORT-4` and the scenario "Dana imports a returned order"
- When the agent asks Dana to accept `plan.md`
- Then an agent without the conversation could implement the plan
  - [ ] The plan links to the intent and the spec, and names `IMPORT-4` and the scenario as what the work proves.
  - [ ] The plan names the files that change, the order of work, the risks, how to roll back, the alternatives considered, and the commands that verify the work.
  - [ ] The plan relies on no decision that is only in the chat.

## Agent plans a change that touches no scenarios

Covers: BUILD-7

- Given the accepted spec makes the import faster and adds or changes no scenarios
- When the agent writes `plan.md`
- Then the plan says the scenarios do not change
  - [ ] The plan states that the change adds or changes no scenarios.
  - [ ] The plan lists no file in `features/` among the files that change.

## Agent names the reviewer a plan needs

Covers: BUILD-9

- Given the project's documents name Kim as the reviewer for plans that change the database
- And the plan changes the database
- When the agent asks Dana to accept the plan
- Then Dana knows whom to consult
  - [ ] The agent names Kim as the reviewer the documents require for this plan.

## Builder continues after the plan is accepted

Covers: BUILD-18

- Given the agent has asked Dana to accept `plan.md`
- When Dana accepts the plan
- Then the same chat implements it
  - [ ] The agent starts the implementation in the same chat.
  - [ ] No new chat starts for the implementation.

## Builder makes the failing scenarios pass

Covers: BUILD-10

- Given the project runs its scenarios with pytest
- And the new scenario "Dana imports a returned order" fails because returned orders are not imported
- And Dana has accepted the plan
- When the builder finishes the implementation
- Then the new scenario and the project's checks pass
  - [ ] "Dana imports a returned order" passes.
  - [ ] The project's applicable build, test, and lint checks pass.

## Builder has passing unit tests and a scenario that did not run

Covers: BUILD-12

- Given the import's unit tests pass
- And the scenario "Dana imports a returned order", which covers `IMPORT-4`, could not run
- When the builder records its evidence
- Then the unit tests do not stand in for the scenario
  - [ ] The evidence says the scenario did not run.
  - [ ] The evidence does not offer the unit tests as proof of `IMPORT-4`.

## Builder finds a scenario that cannot reach the implementation

Covers: BUILD-13

- Given an accepted scenario expects the import summary on a page the project does not have
- When the builder finds that the scenario cannot reach the implementation
- Then the work stops and the finding goes to Design
  - [ ] The builder stops and returns the finding to Design.
  - [ ] The builder does not add code whose only purpose is to make the scenario pass.

## Builder departs from the plan

Covers: BUILD-14

- Given the accepted plan changes the parser in `import/csv.py`
- And the builder finds that `import/rows.py` has to change instead
- When the builder changes `import/rows.py`
- Then the plan records the departure
  - [ ] `plan.md` says that `import/rows.py` changed instead of `import/csv.py`, and why.

## Builder records a check that could not run

Covers: BUILD-15, BUILD-16

- Given `make specs` and `make lint` pass
- And the build check cannot run because its server is down
- When the builder records its evidence
- Then the evidence shows what each check showed
  - [ ] The evidence holds the output of `make specs` and `make lint`.
  - [ ] The evidence says the build check did not run, and why, and does not say it passed.

## Builder records the evidence and the verifier's report

Covers: BUILD-19

- Given the lint check passed and the build check could not run
- And the last verifier reported nothing open
- When Dana accepts the built change
- Then the acceptance commit holds the evidence and the report
  - [ ] `plan.md` holds the output of the lint check.
  - [ ] `plan.md` says the build check did not run, and why.
  - [ ] `plan.md` holds the verifier's last report.
  - [ ] The acceptance commit holds `plan.md`.

## Builder's checks pass without verifying the change

Covers: BUILD-17

- Given Dana has accepted the plan
- When Build's own checks pass
- Then the change still needs independent verification
  - [ ] The agent does not call the change verified.
  - [ ] The agent starts a verifier.

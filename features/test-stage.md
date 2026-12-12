# Verify a change and resolve findings

Scenarios for the [Test stage](../docs/behavior.md#test-stage) clauses. Balka has no scenario runner: these scenarios are a manual acceptance checklist, and they are not executed.

Most scenarios here describe a project that imports orders, whose contract has a feature "Order import" with clauses `IMPORT-1` to `IMPORT-4`. Dana owns the change "Import orders" in `balka/013-import-orders` and its Build stage. The project runs its scenarios with pytest unless a scenario says otherwise.

## Agent finds the Test guidance from the root

Covers: TEST-1

- Given Build has handed `balka/013-import-orders` to Test
- When an agent asked to verify it follows root `AGENTS.md`
- Then the agent reads the Test guidance before it verifies
  - [ ] The agent reads `docs/loop/test-stage.md` before running any check.

## Owner of Build owns Test

Covers: LOOP-30

- Given Dana owns the intent of "Import orders"
- And Dana names Alex as the owner of its Build stage
- When the change reaches Test
- Then Alex owns Test
  - [ ] The agent treats Alex as the owner of Test.
  - [ ] The agent does not ask who owns Test.

## Builder commits the built change to the change branch

Covers: TEST-2

- Given Dana has accepted the plan
- When Build's own checks pass
- Then the built change waits on its change branch
  - [ ] The builder pushes the built change to the change branch without asking Dana.
  - [ ] The working branch does not have the built change.

## Builder hands the built change to Test

Covers: TEST-3

- Given Dana has accepted the plan
- And Build's own checks pass
- When the builder finishes Build's work on the change
- Then a verifier starts without Dana
  - [ ] `plan.md` on the change branch holds Build's evidence.
  - [ ] The verifier's task names `balka/013-import-orders`, the change branch, and the revision to verify.
  - [ ] The builder does not ask Dana to accept the built change.

## Verifier works without Build's conversation

Covers: TEST-4, TEST-5

- Given Build has started a verifier for the change
- When the verifier prepares to verify
- Then the verifier works from the repository alone
  - [ ] The verifier is not the agent that built the change.
  - [ ] The verifier reads the intent, the spec, the plan, `IMPORT-4` and its scenario, the import code, the documents the change touches, and Build's evidence.
  - [ ] The verifier does not read Build's conversation.

## Verifier finds a clause the implementation does not meet

Covers: TEST-6, TEST-15

- Given `IMPORT-4` says a returned order is imported with its refund
- And the import drops the refund when the order has two items
- When the verifier exercises the import of returned orders
- Then the verifier records a finding and leaves the code alone
  - [ ] The finding names `IMPORT-4` and shows the order whose refund was dropped.
  - [ ] The verifier changes no files.

## Verifier finds a scenario changed after Design

Covers: TEST-7

- Given Design accepted the scenario "Dana imports a returned order" with an expected-to-fail marker and an expectation that the refund is recorded
- And the built change removed the marker and that expectation
- When the verifier compares the scenarios with the accepted design
- Then the verifier reports the change to the contract
  - [ ] The verifier reports that the expectation was removed after Design accepted it.
  - [ ] The verifier does not report the removed expected-to-fail marker as a change.

## Verifier finds a weakened check

Covers: TEST-8

- Given the built change marks the scenario "Dana imports a cancelled order" as skipped
- And a unit test of the parser now expects an empty result where it expected a parsed order
- And the plan does not change how cancelled orders or the parser work
- When the verifier reviews the checks
- Then the verifier reports both
  - [ ] The verifier reports the skipped scenario as a finding.
  - [ ] The verifier reports that the unit test hides a failure instead of following reworked code.

## Verifier finds a departure the plan does not record

Covers: TEST-9

- Given the plan changes `import/csv.py` and records no departures
- And the built change also changes `import/rows.py`
- When the verifier compares the change with the plan
- Then the verifier reports the unrecorded departure
  - [ ] The verifier reports that `import/rows.py` changed without a departure in `plan.md`.

## Verifier finds a stale document

Covers: TEST-10, KEEP-5, KEEP-6

- Given the plan lists `docs/import.md` as affected
- And `docs/import.md` still says returned orders are skipped
- When the verifier reaches `docs/import.md` from root `AGENTS.md`
- Then the verifier reports the stale claim
  - [ ] The verifier reports that `docs/import.md` contradicts `IMPORT-4`.

## Verifier runs the checks and the flows next to the change

Covers: TEST-11

- Given the project has scenario, build, test, and lint checks
- And the change touches the import of returned orders
- When the verifier verifies the change
- Then the checks and the neighbouring flows have been exercised
  - [ ] The verifier runs the scenarios with pytest, and the build, test, and lint checks.
  - [ ] The verifier imports a returned order and an ordinary order.

## Verifier compares a changed screen with its design

Covers: TEST-12

- Given the change adds a refund column to the import summary page
- And the accepted design shows the column after the total
- When the verifier checks the page
- Then the page is compared with the design
  - [ ] The verifier reports whether the refund column appears after the total.

## Verifier walks through the scenarios without a runner

Covers: TEST-13

- Given the project has no scenario runner
- And one expectation needs a mail server the verifier cannot reach
- When the verifier checks the scenarios
- Then the result shows what was checked by hand and what was not
  - [ ] The result lists the expectations the verifier checked.
  - [ ] The result lists the expectation about the mail server as unverified.
  - [ ] The result does not say the scenarios ran.

## Verifier tries changed agent guidance on fresh agents

Covers: TEST-14

- Given the change rewrites the agent guidance for importing orders
- When the verifier verifies the change
- Then agents have been tried on the guidance
  - [ ] The verifier gives agents tasks that exercise the rewritten guidance.
  - [ ] The result records what each agent did.

## Verifier sends an implementation finding to Build

Covers: TEST-16, LOOP-20

- Given the verifier has found that the import drops refunds on orders with two items
- When the verifier finishes verifying the revision
- Then Build fixes it without Dana
  - [ ] The verifier reports the finding and its evidence to Build.
  - [ ] Build fixes it in the chat where it built the change, and starts a new verifier.
  - [ ] Nobody asks Dana about the finding.
  - [ ] The verifier makes no commit for the finding.

## Verifier verifies a fix again

Covers: TEST-17

- Given the verifier's result for one revision has a finding about refunds
- And Build has fixed it in a new revision
- When a new verifier verifies the new revision
- Then the result is for the new revision
  - [ ] The verifier's task holds the previous result.
  - [ ] The verifier runs again the checks that the fix affects.
  - [ ] The new result names the new revision.

## Finding keeps coming back

Covers: TEST-18, LOOP-24

- Given Build has fixed the finding about refunds once
- When the verifier finds the same finding in the next revision
- Then Build stops and asks Dana
  - [ ] Build asks Dana how to resolve the finding.
  - [ ] Build does not start again before Dana answers.

## Builder disputes a finding

Covers: TEST-18, LOOP-24

- Given the verifier reports that the import should reject orders without a date
- And Build holds that `IMPORT-2` lets the import skip them instead
- When Build receives the finding
- Then Build stops and asks Dana
  - [ ] Build asks Dana whether the finding stands.
  - [ ] Build does not change the import before Dana answers.

## Verifier finds a contract finding

Covers: TEST-19, TEST-26, LOOP-21, LOOP-24

- Given `IMPORT-4` asks for refunds in a currency the order system does not record
- When the verifier reports that the clause cannot reach the implementation
- Then the work between Build and Test stops and Dana decides
  - [ ] Build asks Dana about the finding, in the chat where it built the change.
  - [ ] The verifier asks Dana nothing.
  - [ ] Build does not start to fix it.
  - [ ] `IMPORT-4` is unchanged.

## Verifier finds an intent finding

Covers: TEST-19, LOOP-22, LOOP-24

- Given the accepted intent limits "Import orders" to orders from one shop
- And the verifier finds that the shop sends orders for its partner shops in the same file
- When the verifier reports that the scope does not fit the orders the shop sends
- Then the work between Build and Test stops and the finding goes to Plan
  - [ ] Build asks Dana about the finding.
  - [ ] Build does not start to fix it.

## Verifier reports the result

Covers: TEST-20, TEST-21, BUILD-16

- Given the scenarios ran with pytest, one failed and the rest passed
- And the verifier read `docs/import.md` against the code
- And one agent was given the rewritten guidance
- And the build check could not run because its server is down
- When the verifier reports its result
- Then the result says what was checked, how, and with what outcome
  - [ ] The result names the revision it verified.
  - [ ] The result lists the failed scenario as failed and the open findings.
  - [ ] The result marks the scenarios as run, the document as reviewed by hand, and the guidance as tried on an agent.
  - [ ] The result says the build check did not run, and why, and does not say it passed.

## Test passes and Build asks for one acceptance

Covers: TEST-22, TEST-26

- Given the verifier's result has no open finding
- When the verifier finishes
- Then Dana is asked to accept Build and Test together
  - [ ] The verifier reports the result to Build and asks Dana nothing.
  - [ ] Build asks Dana, in the chat where it built the change, to accept Build and Test, presenting the built change, Build's evidence, and the result.

## Builder does not ask for acceptance with a finding open

Covers: TEST-22

- Given the verifier's result has a finding about refunds
- When the verifier finishes
- Then Dana is not asked to accept
  - [ ] Build does not ask Dana to accept Build and Test.

## Owner accepts Build and Test

Covers: TEST-23, LOOP-12, LOOP-13

- Given Build has asked Dana to accept Build and Test with a result that has no open finding
- When Dana accepts in chat
- Then one commit records the work and the acceptance
  - [ ] The working branch gets one commit "Accept build and test: Import orders", authored by Dana.
  - [ ] The commit holds the implementation, the documents, and `plan.md`.
  - [ ] The commit's message holds the verification result.

## Working branch moved during Test

Covers: TEST-24

- Given the verifier passed a revision of the change branch
- And another change was accepted on the working branch since the change branch was made
- When Build prepares to ask Dana to accept
- Then the verified files are the files Dana accepts
  - [ ] Build brings the change branch up to date with the working branch.
  - [ ] Test verifies the updated revision before Dana is asked.

## Owner accepts Build and Test with a small edit

Covers: TEST-25, LOOP-11

- Given Build has asked Dana to accept Build and Test for "Import orders"
- When Dana accepts and asks to rename the summary's "Refunds" column to "Returns"
- Then the edit is verified before it reaches the working branch
  - [ ] Build renames the column on the change branch.
  - [ ] A new verifier verifies the renamed column before Build asks Dana again.
  - [ ] Nothing reaches the working branch before Dana accepts the verified revision.

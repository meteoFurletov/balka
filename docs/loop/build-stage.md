# Build

Build agrees with its owner on how a change will be made, then makes it against the contract accepted in Design until its checks pass. Design writes the scenarios, and Build tries to pass them. Build never grades its own work: Test runs inside Build, and a verifier in a fresh context checks the work before the owner sees it, as [`docs/loop/test-stage.md`](test-stage.md) says. Owners, acceptance commits, and handing off to the next stage follow [`docs/loop/AGENTS.md`](AGENTS.md). The exact behavior is in the [Build stage](../behavior.md#build-stage) clauses and [`features/build-stage.md`](../../features/build-stage.md).

## Reading the design

Before planning, read (BUILD-2):

- the change's accepted `intent.md` and `spec.md`;
- the clauses the change adds, changes, or retires in [`docs/behavior.md`](../behavior.md), and their scenarios in [`features/`](../../features/);
- the code and the documents the work touches, and the project knowledge it needs, starting from root [`AGENTS.md`](../../AGENTS.md).

## The plan

The plan is `plan.md` in the change's directory, next to the intent and the spec. Until the owner accepts it, change nothing else (BUILD-3, BUILD-4). The plan holds (BUILD-5 to BUILD-7, LOOP-26, KEEP-1, KEEP-2):

- **What the work proves.** Links to the intent and the spec, and the clauses and scenarios the work proves. When the change adds or changes no scenarios, say so.
- **Files that change**, and what changes in each.
- **Affected documents.** The documents whose facts the change affects, or why none are, as "Keeping it current" in [`docs/project-knowledge.md`](../project-knowledge.md#keeping-it-current) says.
- **Delivery and maintenance.** What changes in the project's deployment and maintenance procedures, or why nothing does, as [Delivery and maintenance](AGENTS.md#delivery-and-maintenance) says.
- **Order of work.**
- **Verification.** The commands that verify the work: the scenarios, and the project's applicable build, test, and lint checks.
- **Risks and rollback.**
- **Alternatives considered.**
- **Open questions.** Ask each one in chat and write the owner's answer into the plan.
- **Departures** and **Evidence**, empty until the plan is accepted. "Evidence" later also holds the verifier's last report.

Ask for acceptance only once another agent could implement the plan without the conversation: no decision it relies on is only in the chat (BUILD-8).

Copy this template:

```markdown
# Plan: <change title>

Author: <developer>. Date: <YYYY-MM-DD>.

<One paragraph linking to intent.md and spec.md.>

## What the work proves

## Files that change

## Affected documents

## Delivery and maintenance

## Order of work

## Verification

## Risks and rollback

## Alternatives considered

## Open questions

## Departures

## Evidence
```

## Accepting the plan

- **The request.** Show the owner the plan. When the project's documents name a reviewer that this plan needs, name them so the owner can consult them (BUILD-9).
- **Accepted.** Commit `plan.md` as [Ending a stage](AGENTS.md#ending-a-stage) says, with `Accept plan: <change title>`. Then implement it in the same chat, unless the owner says to wait. Accepting the plan does not end Build, so no new chat starts (BUILD-18).
- **Not accepted.** Revise the plan as [Not accepted](AGENTS.md#owners-and-acceptance) in the loop says, and ask again. Implementation does not start.

## Building

- **Checking and verifying.** Check your work as you go, and have a verifier check it once you believe it is done, as [`docs/loop/test-stage.md`](test-stage.md) says.
- **With a runner.** Start from the new scenarios that Design showed failing because the behavior is missing. Implement the plan until they pass, along with the project's applicable build, test, and lint checks (BUILD-10). Removing the marker that let a scenario fail on purpose is the only edit to scenario files (DESIGN-30).
- **Without a runner.** Walk through the scenarios by hand. Record which expectations you checked and which remain unchecked, and do not claim that the scenarios ran (BUILD-11).
- **Unit tests.** Unit tests are the builder's own tool for checking parts of the code while building. They are not part of the contract and define no behavior (DESIGN-31). Any Build may add, rewrite, or remove unit tests, including ones an earlier change wrote, whenever the code they check changes. An existing unit test is not a requirement to preserve: when it disagrees with the accepted plan, change the test, not the plan, and do not return it to Design. Only the clauses and the scenarios define what the code must do, and passing unit tests do not replace scenario evidence (BUILD-12).
- **The contract stays fixed.** When a clause or a scenario is wrong, missing, or cannot reach the implementation, stop and return the finding to Design, as [Where findings go](AGENTS.md#where-findings-go) says. Do not work around it, for example with code whose only purpose is to make a scenario pass (BUILD-13).
- **Documents.** Update the affected documents in the same commit as the implementation, checking each changed claim against its source (KEEP-3, KEEP-4).
- **Departures.** Record in the plan's "Departures" where and why the work departed from the plan. Work that would go beyond the accepted intent or spec is not a departure: it returns to Plan or Design (BUILD-14).

## Accepting the built change

- **Evidence.** Record in the plan's "Evidence" the checks that ran and their output, the scenarios walked through by hand, and the checks that could not run and why, before starting a verifier. Once a verifier reports nothing open, add its report (BUILD-19). A blocked or unrun check is reported as such, never as passed (BUILD-16).
- **The request.** Ask only once a verifier reports nothing open. Present the built change with the same evidence and the verifier's last report (BUILD-15, TEST-22).
- **Accepted.** Commit the implementation, the documents, and `plan.md` together, with `Accept build: <change title>`. Then start Deploy as [Starting the next stage](AGENTS.md#starting-the-next-stage) says. The change is verified because the last verifier reported nothing open; neither Build's checks nor the owner's acceptance makes it verified (BUILD-17).
- **Not accepted.** Revise the built change as [Not accepted](AGENTS.md#owners-and-acceptance) in the loop says, and ask again. Deploy does not start.

# Test

Build never grades its own work. Test checks the built change against the contract accepted in Design, records what it finds, and fixes nothing (TEST-4, TEST-15). Build and Test work through implementation findings between themselves, and the owner accepts both together once Test passes. Test has no owner of its own: the owner of Build owns it (LOOP-30). Owners, acceptance commits, and handoff follow [`docs/loop/AGENTS.md`](AGENTS.md). The exact behavior is in the [Test stage](../behavior.md#test-stage) clauses and [`features/test-stage.md`](../../features/test-stage.md).

## Reading the change

The verifier is a new chat that did not build the change and does not read Build's conversation (TEST-4). Its task names the change's directory, the change branch, and the revision to verify. Check out that revision and read (TEST-5):

- the change's accepted `intent.md`, `spec.md`, and `plan.md`, with Build's evidence and departures in `plan.md`;
- the clauses the change adds, changes, or retires in [`docs/behavior.md`](../behavior.md), and their scenarios in [`features/`](../../features/);
- the change itself: the diff of the revision from the working branch;
- the project knowledge the change touches, starting from root [`AGENTS.md`](../../AGENTS.md).

## What to check

- **The contract holds.** Every clause and scenario the change covers holds in the implementation (TEST-6).
- **The contract is unchanged.** Compare the clauses and scenarios with the `Accept design` commit. The only allowed difference is a removed expected-to-fail marker (TEST-7).
- **No check was weakened.** No scenario or check passes because it was weakened, skipped, or removed. A unit test may change with the code it checks, but must follow the reworked code, not hide a failure (TEST-8).
- **Departures.** Compare the diff with the plan. Every departure is recorded in the plan's "Departures", and each stays within the accepted intent and spec (TEST-9).
- **Documents.** The affected documents are current, as "Verifying" in [`docs/project-knowledge.md`](../project-knowledge.md#verifying) says (TEST-10).
- **Checks and flows.** Run the project's applicable scenario, build, test, and lint checks. Exercise the changed behavior and the flows next to it (TEST-11). Where an accepted design of a changed user interface exists, compare the interface with it (TEST-12).
- **Without a runner.** Walk through the scenarios by hand. Say which expectations you checked and which remain unverified, and do not claim that the scenarios ran (TEST-13).
- **Agent guidance.** A change to guidance or controls for agents is also tried on fresh agents, with tasks that exercise it, such as those the spec's "Verification" lists. Record what each agent read and did (TEST-14).

## Findings

- **Record, do not fix.** Record each finding with its evidence. Change no files and make no commits (TEST-15).
- **Implementation findings** go back to Build without the owner. Start Build in a new chat with the findings and their evidence in the task. Build fixes them on the change branch and hands over to Test again (TEST-16, LOOP-23).
- **Verifying again.** A result applies only to the revision it names. Run again the checks that Build's changes affect; the new result replaces the old one (TEST-17).
- **Disagreement.** When Build disputes a finding, or a finding Build has fixed comes back, stop and ask the owner. Neither agent continues until the owner answers (TEST-18).
- **Contract and intent findings.** A finding that a clause or a scenario is wrong, missing, or cannot reach the implementation, or one that changes the problem, the outcome, or the scope, stops the work between Build and Test and goes to the owner, as [Where findings go](AGENTS.md#where-findings-go) says (TEST-19).

## The result

The verification result names the revision it verified, what was checked and how, the outcomes, the findings still open, and the checks that could not run and why. It tells apart checks that ran, manual review, and agent exercises. A failed, blocked, or unrun check is reported as such, never as passed (TEST-20, TEST-21, BUILD-16).

The result is text passed in the next chat's task, and it ends in the message of the acceptance commit. It is not a file. Copy this template:

```markdown
Verification result: <change title>
Revision: <commit> on <change branch>

Ran: <check>: <outcome>.
Reviewed by hand: <scenario, clause, or document>: <outcome>.
Tried on agents: <task>: <what the agent read and did>.
Could not run: <check>: <why>.
Open findings: <each finding with its evidence>, or none.
```

## One acceptance

- **Test passes.** When the result has no open finding, the verifier starts Build in a new chat with the result in its task. Build does not ask for acceptance while a finding is open (TEST-22).
- **Up to date.** Build checks that the change branch contains the working branch, for example with `git merge-base --is-ancestor <working branch> <change branch>`. If the working branch has moved, Build brings the change branch up to date and hands it to Test again; the owner is asked only about a verified revision (TEST-24).
- **The request.** Build asks the owner to accept Build and Test together, presenting the built change, Build's evidence, and the result (TEST-22).
- **Accepted.** Bring the change branch onto the working branch as one commit `Accept build and test: <change title>`, authored by the owner, with the result in its message, for example with `git merge --squash <change branch>`. The commit holds the implementation, the documents, and `plan.md` (TEST-23). Check that it has the same files as the verified revision, for example with `git diff <verified revision> HEAD`, which prints nothing (TEST-24). Push, then start Deploy as [Starting the next stage](AGENTS.md#starting-the-next-stage) says. A verified change is not yet delivered.
- **Not accepted.** Revise the built change as [Not accepted](AGENTS.md#owners-and-acceptance) in the loop says, hand it to Test, and ask again only once Test passes the revision (TEST-25).

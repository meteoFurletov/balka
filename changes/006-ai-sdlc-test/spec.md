# Spec: AI SDLC Test — independently verify the change and resolve findings

Author: Nikita Furletov. Date: 2026-12-13.

The problem and outcome are in [intent.md](intent.md), as narrowed and accepted on 2026-12-13. Test runs inside Build, without the owner. Build checks its own work as it goes. When it believes the work is done, a verifier that is defined once in the repository checks it in a fresh context, and Build fixes what it reports and verifies again until nothing is open. The owner then accepts the built change once. The tools the verifier would use, a scenario runner for every project, continuous evals, and controls stay out, as the intent's constraints say. This design replaces the two designs reverted in commit `5bc2f75`; nothing of theirs is in the contract now.

## Vocabulary

In [`docs/product.md`](../../docs/product.md):

- **Verifier** is new. KEEP-5 to KEEP-7 already used the word without a definition.
- **Built change** changes: it holds the verifier's last report, and it is verified only when a verifier reports nothing open, not when "Test checks it" as a later stage.
- **Stage** changes: Test runs inside Build, without the owner, and has no acceptance of its own.

## Clauses

All are in [`docs/behavior.md`](../../docs/behavior.md).

### Added

- [Test stage](../../docs/behavior.md#test-stage), a new feature:
  - TEST-1: the route from root `AGENTS.md` to `docs/loop/test-stage.md`.
  - TEST-35 and TEST-37: the feedback loop. Build checks as it goes and fixes the code, not the check.
  - TEST-3, TEST-4, TEST-5, TEST-40, TEST-41, TEST-15, TEST-20: the verifier. It starts in a fresh context when Build believes the work is done, does not see Build's conversation, works out what to check, exercises the change and its neighboring flows, fixes nothing, and reports what it ran, what it saw, and what does not match the plan.
  - TEST-42: the one definition, `docs/loop/verifier.md`.
  - TEST-16, TEST-18, TEST-19: the rounds. Build fixes and starts a fresh verifier; a fixed problem that comes back stops the work and goes to the owner; a contract or intent finding returns to Design or Plan, as BUILD-13 and LOOP-21 to LOOP-23 already say for Build's own findings.
  - TEST-26: the owner manages neither the verifier nor the rounds.
  - TEST-22: one request to accept, with Build's evidence and the verifier's last report.
- [LOOP-30](../../docs/behavior.md#loop): Test runs inside Build with Build's owner, the acceptance of the built change ends both, and the next stage is Deploy.

These IDs are the ones the reverted designs gave the same requirements (TEST-1 to TEST-42, LOOP-30), so an ID still means one requirement across the history. Open question 1 asks the owner to confirm this reading of DESIGN-5.

### Changed

- [LOOP-12](../../docs/behavior.md#loop): the `test` step is removed, because Test has no acceptance of its own.
- [LOOP-20](../../docs/behavior.md#loop): implementation findings no longer go from Build "then to Test" as a later stage; Build fixes them and has the fixed work verified again.
- [BUILD-15](../../docs/behavior.md#build-stage): the request presents the checks' output, not only their results, as the intent's feedback loop asks.
- [BUILD-17](../../docs/behavior.md#build-stage): the built change is verified when a verifier reports nothing open, not by a later Test stage.
- [BUILD-19](../../docs/behavior.md#build-stage): `plan.md` also records the verifier's last report. The evidence is no longer recorded for a later Test to read, since Test runs inside Build.

### Retired

None.

### Relied on, unchanged

LOOP-3 (six stages in the playbook's order), LOOP-5 to LOOP-9, LOOP-11, LOOP-21 to LOOP-24, LOOP-29, BUILD-10 to BUILD-13, BUILD-16, DESIGN-29 to DESIGN-31, and KEEP-5 to KEEP-8. KEEP-5 to KEEP-7 apply to the documents a verifier chooses to check; they do not give it a checklist (TEST-41).

## Scenarios

Balka has no scenario runner: **these scenarios have not been run**. They are Markdown checklists, walked through by hand.

### Added

- [`features/test-stage.md`](../../features/test-stage.md), a new file with 13 scenarios covering every Test clause.
- In [`features/loop.md`](../../features/loop.md), "Owner accepts the built change and Test ends with it" for LOOP-12, LOOP-16, and LOOP-30.

### Changed

- In `features/loop.md`:
  - "Build owner accepts the built change": a verifier has reported nothing open before the agent reports the built change, and Deploy, not Test, waits for the acceptance (TEST-22, LOOP-30).
  - "Owner sends a built change back without a fix": Deploy, not Test, does not start.
  - "Deploy and Maintain record a change that affects neither": the owner has accepted the built change, not Test.
  - "Verifier reports a finding that changes an accepted scenario": the finding comes from a verifier, not from Test as a stage. Its clauses and expectations are unchanged.
- In [`features/build-stage.md`](../../features/build-stage.md):
  - "Builder presents a built change with a check that could not run": the request lists the checks' output (BUILD-15).
  - "Builder leaves the evidence for Test" becomes "Builder records the evidence and the verifier's report" (BUILD-19).
  - "Owner accepts a built change that is not yet verified" becomes "Builder's checks pass before a verifier has run" (BUILD-17). The old Given had Build ask for acceptance before any verification, which TEST-22 now forbids.
- In [`features/knowledge-through-a-change.md`](../../features/knowledge-through-a-change.md), "Verifier reports a check that could not be run" says "the verifier's report", the intent's term, instead of "verification result". Its promise is unchanged.
- In [`features/project-knowledge.md`](../../features/project-knowledge.md), "Agent documents a build target instead of its steps" no longer speaks of "handing a change to Test". Its promise, naming the target, is unchanged.

### Retired

None.

### Kept behavior

- In `features/loop.md`: "Builder finds that the scope is wrong" (LOOP-22, LOOP-23), "Owner sends a plan back with a fix" (LOOP-9, LOOP-28, LOOP-29), and "Owner holds the next stage" (LOOP-15).
- In `features/build-stage.md`: "Builder makes the failing scenarios pass" (BUILD-10), "Builder walks through the scenarios without a runner" (BUILD-11), "Builder has passing unit tests and a scenario that did not run" (BUILD-12), and "Builder finds a scenario that cannot reach the implementation" (BUILD-13).
- In `features/knowledge-through-a-change.md`: "Verifier catches a claim that contradicts its source" and "Verifier reports a check that could not be run" (KEEP-5 to KEEP-7).

No scenario covers LOOP-3 (the six stages in order), LOOP-11 (a small edit at acceptance), LOOP-14 (a failed commit or push), or LOOP-17 (the next stage reads the repository), which this change relies on. They were uncovered before this change.

### What the scenarios freeze

- The paths `docs/loop/test-stage.md` and `docs/loop/verifier.md`.
- That the builder starts the verifier without asking the owner, before any request to accept, and gives it no part of Build's conversation.
- That the verifier changes no files and that its definition holds no checklist.
- That a fresh verifier, with none of an earlier verifier's context, checks each round of fixes.
- That there is no `Accept test` commit.

They do not freeze the wording of the guidance, the layout of the verifier's report, or how a harness starts the verifier.

## Design

What Build plans against. All of it is guidance in Markdown; Balka has nothing to install or run.

- **`docs/loop/verifier.md` (new).** The verifier's definition, written as a task an agent can be given directly. Build gives its text, with the change's directory, to each verifier it starts (TEST-42). It says what to read (TEST-5), to exercise the changed behavior and the nearest neighboring flows with the project's checks (TEST-40), to fix nothing and change no files (TEST-15), and what the report holds (TEST-20). It gives no checklist (TEST-41), and links to "Verifying" in [`docs/project-knowledge.md`](../../docs/project-knowledge.md#verifying) for documents the verifier chooses to check (KEEP-5 to KEEP-7).
- **`docs/loop/test-stage.md` (new).** How Test runs inside Build, for the builder: the feedback loop (TEST-35, TEST-37); when and how to start a verifier in a fresh context and what to give it (TEST-3, TEST-4); the rounds, the stop rule, and contract or intent findings (TEST-16, TEST-18, TEST-19); and that the owner is not involved until the one request (TEST-26, TEST-22). It links to `docs/loop/verifier.md` and does not repeat it.
- **`docs/loop/build-stage.md`.** The opening no longer says Test verifies after Build; it links to `docs/loop/test-stage.md`. "Accepting the built change" asks only after a verifier reports nothing open, presents the checks' output and the verifier's last report, records both in `plan.md` (BUILD-15, BUILD-17, BUILD-19), and starts Deploy, not Test, after the commit. The plan template's "Evidence" section holds the verifier's last report.
- **`docs/loop/AGENTS.md`.** The Test line says Test runs inside Build and links to `docs/loop/test-stage.md`; the paragraph on stage documents lists it. The commit steps drop `test` (LOOP-12), and "Where findings go" follows LOOP-20. It states LOOP-30 next to "Build is accepted twice".
- **Root `AGENTS.md`.** "Verifying a change" starts at `docs/loop/test-stage.md`.
- **`docs/product.md`, "Current scope".** Lists Test's guidance and the verifier's definition, and no longer says Test has no guidance.

## Delivery and maintenance

The change does not affect how Balka is deployed or maintained. Accepted commits are pushed to the working branch as before, and nothing runs in CI.

## Out of scope

- [Verification tools](../todo.md#other-work) such as `make specs`, `make deploy`, and `make lint` for every project.
- A [scenario runner](../todo.md#other-work) for every project. The path for a project without one (DESIGN-14, DESIGN-15, BUILD-11) stays.
- [Continuous evals in CI](../todo.md#other-work).
- [Controls](../todo.md#agent-development) that enforce these rules, such as blocking edits to checks during a fix.
- Delivery, in [Deploy](../007-ai-sdlc-deploy/intent.md).

## Verification

- Walk through every scenario in `features/test-stage.md` and the changed ones listed above by hand. Record the expectations checked and those left unchecked; none have been run.
- Check that every clause ID in a `Covers` line exists in `docs/behavior.md`, and that each added or changed clause is covered.
- Run `git diff --check`, and check that relative links in the changed Markdown resolve.
- Follow the route from root `AGENTS.md` to `docs/loop/test-stage.md` and `docs/loop/verifier.md`, as a future builder would.
- This change's own Build is the first to follow the new clauses: it starts a verifier from `docs/loop/verifier.md` on the built change and runs the rounds before asking for acceptance.

## Fresh-eyes check

An agent with no prior context compared the intent with the diff of `docs/product.md`, `docs/behavior.md`, and `features/`. The design now addresses these findings:

- **Routing of contract findings.** TEST-19 sent them to Build's owner, against BUILD-13 and LOOP-21 to LOOP-23. It now returns them to Design or Plan, and "Verifier finds that the scope is wrong" covers the Plan branch.
- **Checks before the verifier.** TEST-3 now starts the verifier only once Build's checks pass, as the intent's "verification is part of done" asks.
- **TEST-41 against KEEP-5 to KEEP-7.** TEST-41 now keeps the KEEP clauses for the documents the verifier checks.
- **The next stage.** LOOP-30 now says Deploy follows the acceptance of the built change, which LOOP-16 relies on.
- **TEST-15.** "Changes no files" now means files in the repository; using the app, as TEST-40 needs, is allowed.
- **Scenarios.** Two Whens that were states ("believes the work is done") are now actions, expectations that went past their Then were removed, and "Verifier exercises the change and the flows next to it" no longer prescribes the checks.

Not changed, for the owner to judge:

- **Additions beyond the intent's words.** TEST-5 (what the verifier reads, which includes `plan.md` and so Build's own departures and evidence), "the verifier asks the owner nothing" (TEST-26), recording the verifier's report in `plan.md` (BUILD-19), and a separate `docs/loop/test-stage.md` next to `docs/loop/verifier.md` (TEST-1). The verifier needs the plan to report mismatches with it, as the intent says.
- **Overlaps.** TEST-35 overlaps BUILD-10, and TEST-22's second sentence overlaps BUILD-15. Each states the intent's own wording of the feedback loop and the one acceptance; they could be merged.
- **Coverage.** "Builder's checks pass before a verifier has run" no longer checks that the owner's acceptance does not make a change verified, which BUILD-17 still says. Acceptance now comes after verification, so no scenario can show it alone.
- **"Not delivered."** This rests on the definition of evidence in `docs/product.md`, with no new clause.

## Open questions

The agent assumed these answers. Each needs the owner's decision:

1. **Clause IDs.** The added clauses take the IDs the reverted designs gave the same requirements (TEST-1, TEST-3 and so on, LOOP-30). The alternative reading of DESIGN-5 treats the reverted IDs as retired and numbers the clauses from TEST-43 and LOOP-31.
2. **Test as a stage.** Test stays the fourth of six stages, in the playbook's order, owned by Build's owner and ended by the acceptance of the built change (LOOP-3, LOOP-30). The alternative drops Test from the list of stages.
3. **A small edit at acceptance.** LOOP-11 is unchanged: an owner's small edit when accepting the built change is applied and committed without a fresh verifier. `balka/todo.md` names an unverified edit at acceptance as an incident, so the owner may want a fresh verifier for it instead.
4. **"Nothing open".** A check the verifier could not run is reported as unverified (KEEP-7). It is not an open finding, so it does not hold back the request to accept, and the owner sees it in the verifier's last report (BUILD-16, TEST-22).

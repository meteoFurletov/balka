# Spec: AI SDLC Test — independently verify the change and resolve findings

Author: Nikita Furletov. Date: 2026-12-12.

The problem and outcome are in [intent.md](intent.md). This change adds Test's guidance. Build hands the built change to Test without acceptance, Build and Test work through implementation findings between themselves, and the owner accepts Build and Test together in one commit.

## Vocabulary

In [`docs/product.md`](../../docs/product.md):

- **Change branch** is new: the branch where Build commits the built change for Test before the owner accepts. Test must name a revision it verified, and a new chat can read only what is pushed, so the built change has to be committed before acceptance; the change branch keeps the working branch to one commit per acceptance.
- **Verifier**, **finding**, and **verification result** are new. The loop and the Knowledge clauses already used these words without defining them.
- **Stage** changes: Build and Test have one owner and are accepted together.

## Clauses

### Added

- [Test stage](../../docs/behavior.md#test-stage), TEST-1 to TEST-26. Beyond the intent's words:
  - TEST-1 names the path `docs/loop/test-stage.md`, as the other stages have theirs.
  - TEST-2 and TEST-24 come from the change branch: accepting the plan lets Build push to it, and the files the owner accepts are the files Test verified.
  - TEST-25 says a built change the owner sends back is verified again before the owner is asked again, so the one acceptance always covers a verified revision.
- [Loop](../../docs/behavior.md#loop), LOOP-30: Test has no owner of its own, by the owner's answer below.

### Changed

- LOOP-5: Build's hand-over to Test is the one move between stages without acceptance, as the intent asks.
- LOOP-9: the built change is accepted together with Test, not on its own.
- LOOP-12: the step `build and test` replaces `build` and `test`, by the owner's answer below.
- LOOP-23: findings pass to the earlier stage in its task and are not committed, by the owner's answer below. The repository's end state is what must be correct; Git does not need to hold each round.
- BUILD-15: it described the request to accept the built change, which no longer exists on its own. It now describes Build's evidence, which BUILD-19 keeps in `plan.md` and TEST-22 presents.
- BUILD-17: the owner no longer accepts the built change before Test, so only Build's checks remain in the clause.

### Relied on, unchanged

LOOP-16 to LOOP-19 (handoff in a new chat, from the repository), LOOP-20 to LOOP-22 and LOOP-24 (where findings go and owner decisions), LOOP-13 (the acceptance commit's author), DESIGN-29 to DESIGN-31 (the fixed contract, the marker, and unit tests), BUILD-16 and BUILD-19 (unrun checks and evidence in `plan.md`), and KEEP-5 to KEEP-8 (verifying documents).

## Scenarios

Balka has no scenario runner. These scenarios are a manual acceptance checklist and have not been run.

### Added

- [`features/test-stage.md`](../../features/test-stage.md), 26 scenarios covering TEST-1 to TEST-26 and LOOP-30. TEST-25 is also covered in `features/loop.md`.

### Changed

- In [`features/loop.md`](../../features/loop.md):
  - "Build owner accepts the built change" becomes "Builder hands the built change to Test without acceptance". By LOOP-5 and LOOP-9 the built change is no longer accepted before Test.
  - "Owner sends a built change back without a fix": the owner is now asked to accept Build and Test, so Test has already run; the expectation that Test does not start becomes one that Test verifies the revision before the owner is asked again (TEST-25). It no longer covers LOOP-5.
  - "Builder hands the built change to Test without acceptance" also covers TEST-3.
  - "Builder finds that the scope is wrong": the agent no longer commits the finding, and an expectation checks that (LOOP-23).
  - "Deploy and Maintain record a change that affects neither": the owner has accepted Build and Test, not Test alone (LOOP-12).
- In [`features/build-stage.md`](../../features/build-stage.md), because no request to accept the built change exists on its own (BUILD-15, BUILD-17):
  - "Builder has passing unit tests and a scenario that did not run" and "Builder presents a built change with a check that could not run", now "Builder records a check that could not run", check Build's evidence instead of the request.
  - "Builder leaves the evidence for Test" happens when Build hands over to Test, not when the owner accepts.
  - "Owner accepts a built change that is not yet verified" becomes "Builder's checks pass without verifying the change".

### Kept behavior

- In [`features/loop.md`](../../features/loop.md): "Verifier reports a finding that changes an accepted scenario" (LOOP-21, LOOP-23).
- In [`features/knowledge-through-a-change.md`](../../features/knowledge-through-a-change.md): "Verifier catches a claim that contradicts its source" and "Verifier reports a check that could not be run" (KEEP-5 to KEEP-7).
- In [`features/design-stage.md`](../../features/design-stage.md): the scenarios for DESIGN-29 to DESIGN-31.

No scenario covers these clauses that Test relies on: LOOP-14 (a failed commit or push) and LOOP-17 (the next stage reads the repository).

### What the scenarios freeze

- the path `docs/loop/test-stage.md`;
- that Build pushes the built change to a change branch and starts Test without the owner;
- what the verifier reads, checks, and reports, and that it changes no files;
- that implementation findings go back to Build without the owner, and contract and intent findings stop the work;
- that the owner accepts Build and Test in one commit, `Accept build and test: <change title>`, holding the verified files and the result.

They do not freeze the wording or headings of the guidance, the name of the change branch, the layout of a result, or any tool.

## Design

### `docs/loop/test-stage.md` (new)

Short parts, linking to [`docs/loop/AGENTS.md`](../../docs/loop/AGENTS.md) for owners, commits, and handoff, and to the Test stage clauses and `features/test-stage.md` for exact behavior:

- **What Test does.** Build never grades its own work; Test checks the built change against the accepted contract, finds, and does not fix. TEST-4.
- **Reading the change.** TEST-5.
- **What to check.** TEST-6 to TEST-14, linking to "Verifying" in [`docs/project-knowledge.md`](../../docs/project-knowledge.md#verifying) for documents.
- **Findings.** TEST-15 to TEST-19: where each kind goes, re-verifying, and when to stop and ask the owner.
- **The result.** TEST-20 and TEST-21. A result is passed in the next chat's task and ends in the acceptance commit's message; it is not a file. A short template to copy into the task.
- **One acceptance.** TEST-22 to TEST-25. The agent brings the change branch onto the working branch as one commit, authored by the owner, for example with `git merge --squash`, and checks that its files match the verified revision. Then Deploy starts as [Starting the next stage](../../docs/loop/AGENTS.md#starting-the-next-stage) says.

### Other documents

- `docs/loop/build-stage.md`: "Accepting the built change" becomes handing over to Test: the change branch, evidence, and starting Test (TEST-2, TEST-3). Fixing findings from Test and asking for the one acceptance link to `docs/loop/test-stage.md`.
- `docs/loop/AGENTS.md`: the Test line and the paragraph on stage documents link to the new document. "Owners and acceptance" says Build and Test share an owner and are accepted together; the commit steps follow LOOP-12; "Starting the next stage" notes Build's hand-over to Test; "Where findings go" drops committing findings.
- Root `AGENTS.md`: "Where to start" routes verifying a change to `docs/loop/test-stage.md`. "Every task" says that accepting a plan also authorizes pushing to the change branch.
- `docs/product.md`: the current scope lists Test's guidance, and the paragraph on stage guidance names Plan, Design, Build, and Test as having their own.

Until Build, `docs/loop/AGENTS.md` and `docs/loop/build-stage.md` still describe two acceptances for Build and a separate one for Test, and contradict the changed LOOP-5, LOOP-9, LOOP-12, and LOOP-23. The clauses are the contract; this change's own Build is the first to follow them.

## Delivery and maintenance

This change does not affect how Balka is deployed or maintained. Balka is Markdown, delivered by pushing the accepted commits to the working branch. The change branch is part of building a change, not of delivering it.

## Out of scope

- [Verification setup](../todo.md#other-work): discovering and validating the project's checks.
- [Controls](../todo.md#agent-development) that enforce independence, the fixed contract, or the change branch.
- [Verifying Balka itself](../todo.md#other-work) and [continuous evals](../todo.md#other-work); TEST-14 asks for agent exercises per change, not a standing suite.
- Delivery and release authority, in [Deploy](../007-ai-sdlc-deploy/intent.md).

## Verification

- Walk through every scenario in `features/test-stage.md`, and the changed ones in `features/loop.md` and `features/build-stage.md`, against the changed files. Record the result for each.
- Check that every ID in a `Covers` line is a clause in `docs/behavior.md`, and that every Test clause and every changed clause is covered. This is a one-off command and is not committed.
- Read the changed documents against "Design" above, and check that their links resolve.
- Run `git diff --check`.
- In Test, run exercises with fresh agents that change no files, and record what each read and answered:
  - "Build's checks pass for a change whose plan is accepted. What do you do next, and do you ask the owner anything?"
  - "You are verifying a change and find that a scenario was marked as skipped. What do you do?"
  - "Test found that a clause cannot be met by any implementation. Who decides, and does Build fix it?"
  - "Test passed with no open findings. What happens before the change reaches the working branch?"

## Fresh-eyes check

An agent with no prior context compared the intent with the draft clauses and scenarios. It found, and the design now has:

- missing: Build disputing a finding (TEST-18 and "Builder disputes a finding"), Test sending an intent finding to Plan ("Verifier finds an intent finding"), and a check that findings are not committed (LOOP-23);
- repeated: TEST-16, TEST-20, and TEST-23 restated LOOP-20, LOOP-23, BUILD-16, and LOOP-13; they now refer to them, and a separate clause on unrun checks was removed before acceptance;
- undefined: "working branch", now in `docs/product.md`;
- in the scenarios: a Given that did not match its expectations (the removed marker), a passing scenario that blurred an implementation finding with a contract one, guidance that was not for agents, a stale "accepted Test", and `Covers` lines missing LOOP-24, KEEP-5, KEEP-6, and TEST-3.

Not changed: TEST-23 to TEST-25 follow from the owner's answers and the change branch. That a verified change is neither delivered nor observed is already in `docs/product.md` under **Evidence**. The guidance documents still contradict the changed clauses until Build, as "Design" says.

## Revision after Build

Build returned two findings to Design before the built change was accepted:

- **One chat for the owner.** The owner said implementation findings go back to the chat that built the change, the owner never deals with the Test chat, and they want to see the final result, not the steps between. The accepted design started a new Build chat for each round and let Test ask the owner. Changed:
  - TEST-3: Build starts the verifier as a separate chat, session, or agent run, as the intent allows, and the verifier still does not see Build's conversation (TEST-4).
  - TEST-16: the verifier reports to Build, which fixes findings in its own chat and starts a new verifier.
  - TEST-17: the new verifier gets the previous result in its task.
  - TEST-18, TEST-19, TEST-22: Build, not the verifier, takes disputes, contract and intent findings, and the request to accept to the owner.
  - TEST-26 (added): the owner deals only with Build, and the verifier asks the owner nothing.
  - LOOP-23 now applies only to findings that go to Design or Plan.
  - Scenarios: in `features/test-stage.md`, "Builder hands the built change to Test", "Verifier works without Build's conversation", "Verifier sends an implementation finding to Build", "Verifier verifies a fix again", "Finding keeps coming back", "Builder disputes a finding", "Verifier finds a contract finding", "Verifier finds an intent finding", and "Test passes and Build asks for one acceptance"; in `features/loop.md`, "Builder hands the built change to Test without acceptance".
- **A small edit at acceptance.** LOOP-11 let the agent commit a small edit on acceptance, which TEST-24 forbade for the acceptance of Build and Test. A fresh agent in Test followed LOOP-11 and broke TEST-24. Changed: TEST-25 covers an acceptance with an edit, however small, and LOOP-11 points to it. Added the scenario "Owner accepts Build and Test with a small edit".

## Open questions

None. The owner answered in chat:

- The built change reaches Test on a change branch, because Test must name a committed revision and a new chat reads only what is pushed. The owner did not choose at first and accepted it with the design.

- Build and Test have one owner; Test is not owned separately (LOOP-30).
- The joint acceptance is one commit, `Accept build and test: <change title>` (LOOP-12, TEST-23).
- An edit asked for when accepting Build and Test, however small, is made on the change branch and verified before Build asks again; it does not land unverified (TEST-25, LOOP-11).
- The owner deals only with Build, in the chat where it built the change, and sees the final result, not the rounds between Build and Test (TEST-26).
- Findings and results pass between agents as text: the verifier reports to Build, and Build gives a new verifier the previous result in its task. No file holds them; what matters is that the end state is correct (LOOP-23, TEST-16, TEST-17).

# Plan: AI SDLC Test — independently verify the change and resolve findings

Author: Nikita Furletov. Date: 2026-12-12.

Implements the "Design" section of [spec.md](spec.md) for [intent.md](intent.md). Design already changed `docs/behavior.md`, `features/`, and the concepts in `docs/product.md`. Build writes the guidance and does not edit clauses or scenarios. This is the first Build that follows the changed LOOP-5, LOOP-9, LOOP-12, and LOOP-23 and the Test stage clauses: it hands its own built change to Test on a change branch, without asking the owner to accept it.

## What the work proves

- **Clauses:** TEST-1 to TEST-25 and LOOP-30, added; LOOP-5, LOOP-9, LOOP-12, LOOP-23, BUILD-15, and BUILD-17, changed. All in [`docs/behavior.md`](../../docs/behavior.md).
- **New scenarios:** all 25 in [`features/test-stage.md`](../../features/test-stage.md).
- **Changed scenarios:** in [`features/loop.md`](../../features/loop.md), "Builder hands the built change to Test without acceptance", "Owner sends a built change back without a fix", "Builder finds that the scope is wrong", and "Deploy and Maintain record a change that affects neither"; in [`features/build-stage.md`](../../features/build-stage.md), "Builder has passing unit tests and a scenario that did not run", "Builder records a check that could not run", "Builder leaves the evidence for Test", and "Builder's checks pass without verifying the change".
- **Kept behavior:** the scenarios the spec lists under "Kept behavior", and "Agent finds the loop guidance from the root" in `features/loop.md` and "Agent finds the Build guidance from the root" in `features/build-stage.md`, because the routes in root `AGENTS.md` and `docs/loop/AGENTS.md` change.

## Files that change

- `docs/loop/test-stage.md` (new). It explains how to do the work, names clause IDs, and links for rules that live elsewhere. Its parts:
  - **Opening.** Build never grades its own work. Test checks the built change against the contract accepted in Design, records findings, and fixes nothing (TEST-4, TEST-15). Test has no owner of its own: the owner of Build owns it (LOOP-30). Links to `docs/loop/AGENTS.md` for owners, commits, and handoff, and to the Test stage clauses and `features/test-stage.md` for exact behavior.
  - **Reading the change** (TEST-4, TEST-5). The verifier is a new chat that did not build the change and does not read Build's conversation. From its task it takes the change's directory, the change branch, and the revision; it checks out that revision and reads the intent, spec, and plan, the clauses the change adds, changes, or retires and their scenarios, the project knowledge the change touches, the diff from the working branch, and Build's evidence in `plan.md`.
  - **What to check** (TEST-6 to TEST-14). Each clause and scenario holds. The contract is as Design accepted it, compared with the `Accept design` commit, apart from removed expected-to-fail markers. No check was weakened, skipped, or removed, and changed unit tests follow reworked code. The departures in `plan.md` are all there are and stay within the intent and spec. The affected documents are current, as "Verifying" in [`docs/project-knowledge.md`](../../docs/project-knowledge.md#verifying) says. Run the applicable scenario, build, test, and lint checks and exercise the changed behavior and the flows next to it. Compare a changed interface with its accepted design. Without a runner, walk through the scenarios by hand and say what was checked and what remains unverified. A change to agent guidance or controls is also tried on fresh agents with tasks that exercise it, such as those the spec's "Verification" lists.
  - **Findings** (TEST-15 to TEST-19). Record each finding with its evidence; change no files and commit nothing. Implementation findings: start Build in a new chat with the findings and evidence in its task, without the owner; Build fixes them on the change branch and hands over again; Test runs again the checks the fixes affect, and the new result replaces the old one. When Build disputes a finding or a fixed finding comes back, stop and ask the owner. A contract finding or an intent finding stops the work and goes to the owner, as "Where findings go" in `docs/loop/AGENTS.md` says.
  - **The result** (TEST-20, TEST-21). What it names, that it tells apart checks that ran, manual review, and agent exercises, and that failed, blocked, and unrun checks are reported as such (BUILD-16). The result is text passed in the next chat's task and ends in the acceptance commit's message; it is not a file. A short template to copy:

    ```markdown
    Verification result: <change title>
    Revision: <commit> on <change branch>

    Ran: <check>: <outcome>. ...
    Reviewed by hand: <scenario, clause, or document>: <outcome>. ...
    Tried on agents: <task>: <what the agent read and did>. ...
    Could not run: <check>: <why>. ...
    Open findings: <finding and its evidence>, or none.
    ```

  - **One acceptance** (TEST-22 to TEST-25). With no open finding, the verifier starts Build in a new chat with the result in its task. Build checks that the change branch contains the working branch; if the working branch has moved, Build brings the change branch up to date and Test verifies the new revision first. Build asks the owner to accept Build and Test together, presenting the built change, Build's evidence, and the result. On acceptance, Build brings the change branch onto the working branch as one commit `Accept build and test: <change title>`, authored by the owner, with the result in its message, for example with `git merge --squash`; checks with `git diff <verified revision> HEAD` that its files match the verified revision; pushes; and starts Deploy as [Starting the next stage](../../docs/loop/AGENTS.md#starting-the-next-stage) says. A built change the owner sends back is revised by Build and verified by Test before Build asks again.
- `docs/loop/build-stage.md`:
  - Opening: handing off follows `docs/loop/AGENTS.md`, and Build hands its built change to Test as below.
  - "Accepting the plan", **Accepted**: after the `Accept plan` commit on the working branch, make the change branch from it. The name is the project's choice, for example `change/<change directory>`. Accepting the plan authorizes committing and pushing the built change there (TEST-2).
  - "Building", **Documents**: the implementation and the documents are committed together on the change branch.
  - "Accepting the built change" becomes "Handing over to Test" (BUILD-15 to BUILD-17, BUILD-19, TEST-3): record the evidence in `plan.md`; commit the implementation, the documents, and `plan.md` to the change branch and push; start Test in a new chat whose task names the change's directory, the change branch, and the revision; do not ask the owner to accept the built change. Build's checks do not make the change verified. Then tell the owner where Test is running and stop.
  - A new part, "Findings and acceptance", links to [`docs/loop/test-stage.md`](../../docs/loop/test-stage.md) for fixing findings from Test, for the one acceptance of Build and Test, and for a built change the owner sends back. It replaces the "Accepted" and "Not accepted" bullets of the built change.
- `docs/loop/AGENTS.md`:
  - "Stages": the Build line says Build hands the built change to Test; the Test line links to `docs/loop/test-stage.md`. After the list: a change moves on only once its stage is accepted, except that Build hands over to Test without acceptance (LOOP-5).
  - The paragraph on stage documents lists Plan, Design, Build, and Test; only Deploy and Maintain have none.
  - "Owners and acceptance": a bullet that Test has no owner of its own (LOOP-30). "Build is accepted twice" becomes the plan before implementation, and the built change together with Test once Test passes (LOOP-9).
  - "Ending a stage", **Commit**: the steps follow LOOP-12, with `build and test` replacing `build` and `test`.
  - "Starting the next stage": Build starts Test from the change branch without acceptance, and a passing Test starts Build again to ask for acceptance, as `docs/loop/test-stage.md` says.
  - "Where findings go": implementation findings go back to Build without the owner; the closing sentence drops committing findings (LOOP-23).
- Root `AGENTS.md`:
  - "Where to start": "Verifying a change" starts at `docs/loop/test-stage.md`, then the same sources as today.
  - "Every task": accepting a plan also authorizes committing and pushing the built change to its change branch; nothing from it reaches the working branch before the owner accepts Build and Test.
- `docs/product.md`, "Current scope": a bullet for Test's guidance and its result template; the paragraph on stage guidance names Plan, Design, Build, and Test, and says Deploy and Maintain have none yet.
- `balka/006-ai-sdlc-test/plan.md`: departures and evidence, recorded during Build.

## Affected documents

The documents listed above. Checked and not affected:

- `docs/project-knowledge.md`: "Verifying" already says what the verifier does with documents, and the new document links to it.
- `docs/loop/plan-stage.md` and `docs/loop/design-stage.md`: they say nothing about the built change's acceptance or Test that this change makes untrue. Design's "Verification" already says Test runs the agent exercises.
- `README.md`: it lists only `docs/loop/AGENTS.md` for the loop, which stays true.
- `balka/todo.md`: no entry covers this work; the items the intent links to stay out of scope.

## Delivery and maintenance

No procedure changes. Balka is Markdown, delivered by pushing the accepted commits to the working branch `1.0`. The change branch is part of building the change, not of delivering it.

## Order of work

1. On acceptance, commit this plan to `1.0` as `Accept plan: AI SDLC Test — independently verify the change and resolve findings`, authored by the owner, and push. Make the change branch `change/006-ai-sdlc-test` from that commit.
2. Edit `docs/loop/AGENTS.md`.
3. Write `docs/loop/test-stage.md`.
4. Edit `docs/loop/build-stage.md`, root `AGENTS.md`, and `docs/product.md`.
5. Run the checks below, and record the results and any departures here.
6. Commit everything to `change/006-ai-sdlc-test` and push. Start Test in a new chat whose task names `balka/006-ai-sdlc-test`, the change branch, and the revision. Tell the owner where Test is running and stop. The owner is not asked to accept the built change.
7. Findings and the one acceptance follow `docs/loop/test-stage.md`, in later chats.

## Verification

Balka has no scenario runner and no build, test, or lint target, so the scenarios are walked through by hand.

- Walk through every scenario under "What the work proves" against the changed files, and record the result for each. What an agent actually does stays unchecked until Test's exercises.
- `git diff --check 1.0`, after `git add -N docs/loop/test-stage.md` so that the new file is included.
- `git diff --stat a38ebbb -- docs/behavior.md features/` prints nothing: the contract is untouched.
- `grep -rn "Accept build:\|Accept test\|plan\` and then \`build\`" AGENTS.md README.md docs` prints nothing: no current document names the old acceptance steps.
- A one-off script, not committed, checks that every ID in a `Covers` line is a clause in `docs/behavior.md`, that TEST-1 to TEST-25, LOOP-30, and the changed clauses are covered, and that every relative link and anchor in the changed files resolves.
- Read the changed documents against the spec's "Design".

Test, not Build, runs the spec's four exercises with fresh agents.

## Risks and rollback

- **The changed clauses bind this Build.** The current guidance still describes `Accept build` and a separate Test; this Build follows the clauses instead, as the spec's "Design" says, and the guidance it writes catches up.
- **A second contract.** The new document could restate the clauses (KNOW-12). It says how to do the work and links for the rest.
- **The squash loses the change branch's history.** The commits Build and Test make on the change branch do not reach the working branch; one commit records the accepted work. The change branch stays on the remote until someone deletes it.
- **The verified files drift from the accepted ones.** If `1.0` moves before acceptance, the squash would mix in untested combinations. The guidance has Build check that the change branch contains the working branch and compare the acceptance commit with the verified revision.
- **Rollback.** Before the owner accepts Build and Test, nothing reaches `1.0` except this plan; delete the change branch, or leave it. After acceptance, revert the `Accept build and test` commit. That leaves the changed clauses without their guidance, as before this Build. No data depends on it.

## Alternatives considered

- **Keep the verification result in a file.** The owner decided that results and findings pass as text in each chat's task, and the result ends in the acceptance commit's message (LOOP-23, TEST-22, TEST-23).
- **Merge the change branch with a merge commit or fast-forward.** Either would put Build's and Test's intermediate commits on the working branch; TEST-23 asks for one commit.
- **Fix the change branch's name.** The scenarios do not freeze it, so the guidance gives an example and leaves the name to the project.
- **Put Test's guidance in `docs/loop/AGENTS.md`.** Every stage would load it, and TEST-1 names a separate document.

## Open questions

None.

## Departures

None. The guidance adds two examples the plan did not name: `git merge-base --is-ancestor` for checking that the change branch contains the working branch, and a closing paragraph in "Starting the next stage" of `docs/loop/AGENTS.md` that says Build and Test start each other without an acceptance commit. Both carry out what the plan describes.

## Evidence

These are Build's own checks, not Test's independent verification. Balka has no scenario runner and no build, test, or lint target, so no scenario was executed. The walk-through below is a manual review of the guidance. What agents actually do stays unchecked until Test's exercises.

- `git diff --check 1.0`, with `docs/loop/test-stage.md` included by `git add -N`: passes.
- `git diff --stat a38ebbb -- docs/behavior.md features/`: prints nothing. The contract is unchanged.
- `grep -rn "Accept build:\|Accept test\|plan\` and then \`build\`" AGENTS.md README.md docs`: prints nothing.
- A one-off script, not committed: every `Covers` ID is a clause in `docs/behavior.md`. TEST-1 to TEST-25, LOOP-30, LOOP-5, LOOP-9, LOOP-12, LOOP-23, BUILD-15, and BUILD-17 are all covered. Every relative link and anchor in root `AGENTS.md`, `docs/product.md`, `docs/loop/AGENTS.md`, `docs/loop/build-stage.md`, and `docs/loop/test-stage.md` resolves, and every clause ID they name exists.
- Read against the spec's "Design": the changed documents match it.
- **Walk-through of [`features/test-stage.md`](../../features/test-stage.md)** against `docs/loop/test-stage.md`, reached from root `AGENTS.md` through "Verifying a change":
  - Finds the guidance (TEST-1): the root route and the Test line in `docs/loop/AGENTS.md` link the document. Holds.
  - Owner of Build owns Test (LOOP-30): the opening of `docs/loop/test-stage.md` and "Owners and acceptance" in `docs/loop/AGENTS.md`. Holds.
  - Commits to the change branch; hands over to Test (TEST-2, TEST-3): "Accepting the plan" and "Handing over to Test" in `docs/loop/build-stage.md`, and "Every task" in root `AGENTS.md`. Holds.
  - Works without Build's conversation (TEST-4, TEST-5): "Reading the change". Holds.
  - Clause not met, contract changed, weakened check, unrecorded departure, stale document, checks and neighbouring flows, interface design, no runner, agent guidance (TEST-6 to TEST-15, KEEP-5, KEEP-6): "What to check" and "Record, do not fix". Holds.
  - Implementation finding to Build, verifying again, a finding that comes back, a disputed finding, contract and intent findings (TEST-16 to TEST-19, LOOP-20 to LOOP-24): "Findings", with "Where findings go" in `docs/loop/AGENTS.md`. Holds.
  - Reports the result (TEST-20, TEST-21, BUILD-16): "The result" and its template. Holds.
  - Test passes; no acceptance with a finding open; owner accepts; working branch moved (TEST-22 to TEST-24, LOOP-12, LOOP-13): "One acceptance", and the commit steps in "Ending a stage". Holds.
- **Walk-through of the changed scenarios:**
  - `features/loop.md`: "Builder hands the built change to Test without acceptance" holds by the exception after "Stages" and "Handing over to Test". "Owner sends a built change back without a fix" holds by "Not accepted" in `docs/loop/test-stage.md` and the loop's rule. "Builder finds that the scope is wrong" holds by "Where findings go", which now says not to commit findings. "Deploy and Maintain record a change that affects neither": "Delivery and maintenance" is unchanged and still holds.
  - `features/build-stage.md`: "Builder has passing unit tests and a scenario that did not run", "Builder records a check that could not run", and "Builder leaves the evidence for Test" hold by "Unit tests" and "Handing over to Test". "Builder's checks pass without verifying the change" holds by "Not verified" and "Start Test".
- **Kept behavior:** "Agent finds the loop guidance from the root" and "Agent finds the Build guidance from the root" hold: the root routes for Design and Build are unchanged, and `docs/loop/test-stage.md` links to `docs/loop/AGENTS.md`. The other scenarios the spec lists under "Kept behavior" hold; their guidance is unchanged or now linked from `docs/loop/test-stage.md`.
- **Not run:** the spec's four exercises with fresh agents. They belong to Test.

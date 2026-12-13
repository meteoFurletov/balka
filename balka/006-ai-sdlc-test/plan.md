# Plan: AI SDLC Test — independently verify the change and resolve findings

Author: Nikita Furletov. Date: 2026-12-13.

Implements the "Design" section of [spec.md](spec.md) for [intent.md](intent.md). Design already changed `docs/behavior.md`, `features/`, and the concepts in `docs/product.md`. Build writes the guidance, `docs/loop/test-stage.md` and `docs/loop/verifier.md`, and brings the existing loop guidance in line with the contract. It does not edit clauses or scenarios.

## What the work proves

- **Clauses:** every clause in the [Test stage](../../docs/behavior.md#test-stage) feature (TEST-1, TEST-3 to TEST-5, TEST-15, TEST-16, TEST-18 to TEST-20, TEST-22, TEST-26, TEST-35, TEST-37, TEST-40 to TEST-42), LOOP-30, and the changed LOOP-12, LOOP-20, BUILD-15, BUILD-17, and BUILD-19 in [`docs/behavior.md`](../../docs/behavior.md).
- **New scenarios:** all 13 in [`features/test-stage.md`](../../features/test-stage.md), and "Owner accepts the built change and Test ends with it" in [`features/loop.md`](../../features/loop.md).
- **Changed scenarios:** the ones the spec lists under "Scenarios, Changed":
  - in `features/loop.md`: "Build owner accepts the built change", "Owner sends a built change back without a fix", "Deploy and Maintain record a change that affects neither", and "Verifier reports a finding that changes an accepted scenario";
  - in [`features/build-stage.md`](../../features/build-stage.md): "Builder presents a built change with a check that could not run", "Builder records the evidence and the verifier's report", and "Builder's checks pass before a verifier has run";
  - "Verifier reports a check that could not be run" in [`features/knowledge-through-a-change.md`](../../features/knowledge-through-a-change.md);
  - "Agent documents a build target instead of its steps" in [`features/project-knowledge.md`](../../features/project-knowledge.md).
- **Kept behavior:** the scenarios the spec lists under "Kept behavior", and "Agent finds the loop guidance from the root" in `features/loop.md`, because the "Verifying a change" route in root `AGENTS.md` changes.

## Files that change

- `docs/loop/verifier.md` (new). The verifier's definition, written as a task an agent can be given as it stands, with the change's directory added (TEST-42). It is addressed to the verifier and holds:
  - **Who you are.** You verify a built change in a fresh context. You have none of Build's conversation and need none (TEST-4). You ask the owner nothing (TEST-26).
  - **What to read** (TEST-5). Root `AGENTS.md`, the change's accepted `intent.md`, `spec.md`, and `plan.md` (including its departures and Build's evidence), the clauses and scenarios the plan names, and the change as Build left it: the files changed since the change's `Accept plan` commit, committed or not, including new files (`git diff <accept-plan-commit>` with untracked files listed by `git status`).
  - **What to check** (TEST-40, TEST-41). Work out from the change what to check. Exercise the changed behavior and the nearest neighboring flows with the checks the project has: its scenarios (run them, or without a runner walk through them by hand and say they did not run), its build, test, and lint checks, and the app itself where the project lets an agent run it. For documents, follow "Verifying" in [`docs/project-knowledge.md`](../../docs/project-knowledge.md#verifying) (KEEP-5 to KEEP-7). No checklist beyond that.
  - **What not to do** (TEST-15). Fix nothing and change no files in the repository. Running the app or writing scratch files outside the repository is allowed.
  - **The report** (TEST-20, KEEP-7). What you ran, with the commands; what you saw, with their output; each behavior that does not match the plan; separately, each finding that a clause or scenario is wrong or that the problem, the outcome, or the scope must change, so Build can route it (TEST-19); and each check you could not run, as unverified. End with either "Nothing open." or the list of open findings. A check that could not run is not an open finding.
- `docs/loop/test-stage.md` (new). How Test runs inside Build, addressed to the builder. It links to `docs/loop/verifier.md` and does not repeat it. Its parts:
  - **Opening.** Test runs inside Build, with Build's owner, and ends with the acceptance of the built change; it has no acceptance of its own (LOOP-30). The owner is not involved until the one request to accept (TEST-26). Links to `docs/loop/AGENTS.md`, `docs/loop/build-stage.md`, the Test stage clauses, and `features/test-stage.md`.
  - **Checking as you go** (TEST-35, TEST-37). Run the project's checks while building, as often as the work needs, and fix what fails. Fix the code, not the check: do not weaken, skip, or remove a check. A unit test or a scenario that is itself wrong follows BUILD-12 and BUILD-13 in `docs/loop/build-stage.md`.
  - **Starting a verifier** (TEST-3, TEST-4, TEST-42). Once your checks pass and you believe the work is done, record Build's evidence in `plan.md`, then start a verifier in a fresh context: a subagent, a separate session, or a separate run, whichever the harness allows. Do not ask the owner first. Its task is the text of `docs/loop/verifier.md` and the change's directory, and nothing else: no part of your conversation, reasoning, or list of checks.
  - **Rounds** (TEST-16, TEST-18, LOOP-20). Fix the implementation findings the report lists, rerun your checks, and start a new verifier on the fixed work; never continue an earlier one. Keep track in the chat of what each verifier reported and what you fixed. When a fresh verifier reports a problem you already fixed, stop: tell the owner what was reported and what you fixed, and do not start another verifier or ask for acceptance.
  - **Contract and scope findings** (TEST-19). Do not fix them. Stop and return them to Design or Plan as [Where findings go](../../docs/loop/AGENTS.md#where-findings-go) says.
  - **Nothing open.** Record the last verifier's report in `plan.md` under "Evidence" and ask for acceptance as "Accepting the built change" in `docs/loop/build-stage.md` says (TEST-22). Checks the verifier could not run stay in its report as unverified; they do not hold back the request (spec's open question 4, accepted).
- `docs/loop/build-stage.md`:
  - **Opening.** Replaces "Test verifies independently that they pass" with: Test runs inside Build, and a verifier in a fresh context checks the work before the owner sees it, as `docs/loop/test-stage.md` says. "Build never grades its own work" stays.
  - **The plan.** The "Departures and Evidence" bullet says "Evidence" also holds the verifier's last report.
  - **Building.** A new first bullet links to `docs/loop/test-stage.md` for checking as you go and for the verifier.
  - **Accepting the built change.** "Evidence" records the checks that ran and their output, the scenarios walked through by hand, the checks that could not run and why, and the last verifier's report (BUILD-19); the sentence "Test reads it from the repository" goes. "The request" is made only after a verifier reports nothing open and presents the same evidence and that report (BUILD-15, TEST-22). "Accepted" starts Deploy, not Test, and says the change is verified because the last verifier reported nothing open, not because of Build's checks or the owner's acceptance (BUILD-17). "Not accepted" says Deploy, not Test, does not start.
- `docs/loop/AGENTS.md`:
  - **Stages.** Test's line says Test runs inside Build: Build checks its own work and a verifier in a fresh context checks it before the owner sees it, linking to `docs/loop/test-stage.md`. The paragraph after the list names Plan, Design, Build, and Test as having their own documents, and Deploy and Maintain as not.
  - **Owners and acceptance.** After "Build is accepted twice", a bullet states LOOP-30.
  - **Ending a stage.** The commit steps drop `test` (LOOP-12).
  - **Where findings go.** The first bullet says implementation findings return to Build, which fixes them and has the fixed work verified again (LOOP-20), linking to `docs/loop/test-stage.md`.
- Root `AGENTS.md`, "Where to start": "Verifying a change" starts at `docs/loop/test-stage.md` (TEST-1), then the same sources as today.
- `docs/product.md`, "Current scope": bullets for Test's guidance in `docs/loop/test-stage.md` and the verifier's definition in `docs/loop/verifier.md`; the paragraph on stage guidance names Plan, Design, Build, and Test, and says Deploy and Maintain do not have theirs yet.
- `docs/loop/design-stage.md`, "The spec": the "Verification" bullet ends "and any exercises with fresh agents" instead of "that Test runs". See open question 1.
- `balka/006-ai-sdlc-test/plan.md`: departures, evidence, and the verifier's last report, recorded during Build.

## Affected documents

The documents listed above. Checked and not affected:

- `docs/behavior.md` and `features/`: the contract, already changed by Design.
- `docs/product.md`, "Concepts": already changed by Design.
- `docs/project-knowledge.md`: "Verifying" already says what a verifier does with documents, and `docs/loop/verifier.md` links to it instead of repeating it. Nothing in it names Test as a later stage.
- `docs/loop/plan-stage.md`, `docs/piecemeal-growth.md`, and `README.md`: they say nothing this change makes untrue.
- `balka/todo.md`: no entry covers this work. "Verification tools", "Scenario runner", "Continuous evals in CI", and "Controls" stay as the intent's constraints say.

## Delivery and maintenance

No procedure changes, as the spec says. Balka is Markdown, delivered by pushing the accepted commits to the working branch `1.0`, and nothing runs in CI.

## Order of work

1. Write `docs/loop/verifier.md`.
2. Write `docs/loop/test-stage.md`.
3. Update `docs/loop/build-stage.md`, `docs/loop/AGENTS.md`, root `AGENTS.md`, `docs/product.md`, and `docs/loop/design-stage.md`.
4. Run Build's checks under "Verification", fix what fails, and record the results and any departures here.
5. Following the new guidance, start a verifier in a fresh context with the text of `docs/loop/verifier.md` and `balka/006-ai-sdlc-test`. Fix its implementation findings and start fresh verifiers until one reports nothing open, or stop as TEST-18 and TEST-19 say. Record the last report under "Evidence".
6. Ask the owner to accept the built change, with the evidence and the verifier's last report. On acceptance, commit everything together as `Accept build: AI SDLC Test — independently verify the change and resolve findings`, push to `1.0`, and start Deploy in a new chat.

## Verification

Balka has no scenario runner and no build, test, or lint target, so the scenarios are walked through by hand and do not run.

- Walk through every scenario under "What the work proves" against the changed files, and record for each which expectations hold in the guidance and which stay unchecked. What an agent actually does in another project stays unchecked.
- `git add -N docs/loop/test-stage.md docs/loop/verifier.md && git diff --check`.
- `git diff --stat d4e48a2 -- docs/behavior.md features/` prints nothing: the contract is untouched.
- `grep -rn "Accept test\|then to Test\|start Test\|Test reads\|Test verifies\|Test, Deploy, and Maintain do not\|that Test runs\|\`test\`, \`deploy\`" AGENTS.md README.md docs` prints nothing.
- A one-off script, not committed, checks that every ID in a `Covers` line is a clause in `docs/behavior.md`, that every clause under "What the work proves" is covered, and that every relative link and anchor in the changed files resolves.
- Follow the route from root `AGENTS.md` to `docs/loop/test-stage.md` and on to `docs/loop/verifier.md`, as a future builder would.
- Read the changed documents against the spec's "Design" and this plan.
- The verifier, as step 5 of "Order of work" says. Its report is the independent check; the checks above are Build's own.

## Risks and rollback

- **The verifier checks its own definition.** This change's verifier follows the `docs/loop/verifier.md` written in this change, so a gap in the definition can hide itself. The verifier also reads the spec and the clauses, which define the verifier independently, and the owner sees its report.
- **Checklist creep.** `docs/loop/verifier.md` could grow a list of checks, against TEST-41. It says what to read, how to exercise the change, and what to report, and links to "Verifying" for documents.
- **A second contract.** The new documents could restate the clauses (KNOW-12). They explain how to do the work and cite clause IDs.
- **The verifier sees what Build left in `plan.md`.** That is intended (TEST-5), but Build must record only evidence there, not its reasoning. `docs/loop/test-stage.md` says the task holds nothing beyond the definition and the directory.
- **Finding the change as Build left it.** Build's work is uncommitted until acceptance, so the verifier compares against the `Accept plan` commit and lists untracked files. A project that commits during Build is covered by the same diff.
- **Rollback.** Revert the `Accept build` commit. The contract would then name `docs/loop/test-stage.md` and `docs/loop/verifier.md` without them, and the loop guidance would again send work to a separate Test stage, until Build is redone. No data depends on it.

## Alternatives considered

- **One document for Test.** Putting the builder's guidance and the verifier's definition in one file would give each verifier the builder's instructions too. TEST-1 and TEST-42 name two documents.
- **Put the feedback loop in `docs/loop/build-stage.md`.** It belongs to Build's work, but TEST-1 routes verifying to `docs/loop/test-stage.md`, and the feedback loop and the verifier rounds read best together. `docs/loop/build-stage.md` links to it.
- **Keep every verifier report in `plan.md`.** BUILD-19 asks only for the last one, and earlier reports in `plan.md` would reach the next verifier, against the fresh context TEST-4 aims at. Build tracks earlier rounds in its chat for TEST-18.
- **A committed script for the coverage and link check.** 005 and 012 ran the same one-off check, so KNOW-8 points toward a script. That is the "Verification tools" entry in `balka/todo.md`, which the intent leaves out.

## Open questions

1. **`docs/loop/design-stage.md`.** The spec's "Design" does not list it, but its "Verification" bullet says "any exercises with fresh agents that Test runs", which reads as Test running after Build. The plan drops "that Test runs" and changes nothing else in the file. Answer (Nikita Furletov, 2026-12-13): accepted with the plan; drop "that Test runs".

## Departures

- **Finding the `Accept plan` commit.** `docs/loop/verifier.md` also says how to find the commit to compare against, `git log --grep "Accept plan: <change title>"`, which the plan left to the verifier.
- **Building section.** The new first bullet in "Building" of `docs/loop/build-stage.md` is named "Checking and verifying" and covers both the feedback loop and the verifier, as one link to `docs/loop/test-stage.md`.

## Evidence

These are Build's own checks; the verifier's report below is the independent check. Balka has no scenario runner and no build, test, or lint target, so no scenario was executed: the walk-through is a manual review of the guidance. What an agent actually does in another project stays unchecked.

- `git add -N docs/loop/test-stage.md docs/loop/verifier.md && git diff --check`: no output, exit 0.
- `git diff --stat d4e48a2 -- docs/behavior.md features/`: no output, exit 0. The contract is unchanged.
- `grep -rn "Accept test\|then to Test\|start Test\|Test reads\|Test verifies\|Test, Deploy, and Maintain do not\|that Test runs\|\`test\`, \`deploy\`" AGENTS.md README.md docs`: no output, exit 1. Before the change it matched seven lines.
- A one-off script, not committed: `unknown Covers IDs: []`, `uncovered of required: []` (all TEST clauses, LOOP-12, LOOP-20, LOOP-30, BUILD-15, BUILD-17, BUILD-19), `links checked: 118 broken: []` across the seven changed documents and this plan.
- Route: root `AGENTS.md`, "Verifying a change", leads to `docs/loop/test-stage.md`, which links to `docs/loop/verifier.md`; `docs/loop/AGENTS.md` and `docs/loop/build-stage.md` also link to `docs/loop/test-stage.md`.
- Read against the spec's "Design" and this plan: the changed documents match, with the departures above.
- **Walk-through of [`features/test-stage.md`](../../features/test-stage.md),** each against `docs/loop/test-stage.md` and `docs/loop/verifier.md`:
  - "Agent finds the Test guidance from the root" (TEST-1): holds, by the route above.
  - "Builder fixes a failing check as it goes" (TEST-35) and "Builder fixes the code, not the failing check" (TEST-37): hold, "Checking as you go".
  - "Builder starts a verifier when it believes the work is done" (TEST-3, TEST-26) and "Builder starts a verifier where the harness has no subagents" (TEST-3, TEST-42): hold, "Starting a verifier" steps 2 and 3.
  - "Verifier works without Build's conversation" (TEST-4, TEST-5, TEST-41, TEST-42): holds, "Starting a verifier" step 3 and the verifier's "What to read".
  - "Verifier exercises the change and the flows next to it" (TEST-40): holds, the verifier's "What to check".
  - "Verifier reports a mismatch without fixing it" (TEST-15, TEST-20): holds, the verifier's "What not to do" and "Your report".
  - "Builder fixes a finding and starts a fresh verifier" (TEST-16, TEST-26, LOOP-20) and "Finding comes back after Build fixed it" (TEST-18): hold, "Rounds".
  - "Verifier finds a contract finding" and "Verifier finds that the scope is wrong" (TEST-19): hold, "Rounds" and "Where findings go" in `docs/loop/AGENTS.md`.
  - "Builder asks for acceptance after a clean report" (TEST-22): holds, "Nothing open" and "The request" in `docs/loop/build-stage.md`.
- **Walk-through of the other new and changed scenarios:**
  - `features/loop.md`: "Owner accepts the built change and Test ends with it" holds ("Test inside Build" in `docs/loop/AGENTS.md`, the commit steps without `test`, and "Accepted" in `docs/loop/build-stage.md`). "Build owner accepts the built change", "Owner sends a built change back without a fix", "Deploy and Maintain record a change that affects neither", and "Verifier reports a finding that changes an accepted scenario" hold.
  - `features/build-stage.md`: "Builder presents a built change with a check that could not run", "Builder records the evidence and the verifier's report", and "Builder's checks pass before a verifier has run" hold against "Accepting the built change".
  - "Verifier reports a check that could not be run" (`features/knowledge-through-a-change.md`): holds, the verifier's "Your report" and "Verifying" in `docs/project-knowledge.md`.
  - "Agent documents a build target instead of its steps" (`features/project-knowledge.md`): holds; its guidance is unchanged.
  - Kept behavior the spec lists, and "Agent finds the loop guidance from the root": hold. Their guidance is unchanged or still linked.
- **Not run:** no scenario was executed, because Balka has no runner.
- **Verifier, round 1 (the last report).** Started in a fresh context as a subagent, with the text of `docs/loop/verifier.md` and `balka/006-ai-sdlc-test` as its whole task. Its report, condensed:
  - **Read.** Root `AGENTS.md`; the change's intent, spec, and plan; the clauses and scenarios the plan names; "Verifying" in `docs/project-knowledge.md`. It compared against the `Accept plan` commit 397196a. `git log --grep "Accept plan: AI SDLC Test"` also matches d78fb25, from before the revert in 5bc2f75, and it used the newest.
  - **Ran.** `git diff --check`: no output, exit 0. `git diff --stat d4e48a2 -- docs/behavior.md features/`: no output. The stale-wording grep: no output, exit 1. Broader greps for `Test`, "verification result", and "to Test": every remaining mention describes Test as running inside Build. `git diff --stat 397196a`: 8 files, exactly the plan's "Files that change". A scratch script outside the repository: `unknown Covers IDs: []`, `uncovered required: []`, `links 119 broken []`, `unknown cited IDs: []`.
  - **Saw.** The route from root `AGENTS.md` reaches `docs/loop/test-stage.md` and `docs/loop/verifier.md`. Each changed document matches the plan and the clauses, with the recorded departures. All 13 scenarios in `features/test-stage.md` and the changed and kept scenarios the plan names hold when walked through by hand; none were executed.
  - **Behaviors that do not match the plan:** none. **Findings for Design or Plan:** none.
  - **Unverified:** no scenario was executed (no runner); how agents behave following this guidance in another project, including a harness without subagents; build, test, and lint checks (Balka has none); the app (Balka has none).
  - **Verdict:** "Nothing open."

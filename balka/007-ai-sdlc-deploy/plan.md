# Plan: AI SDLC Deploy — deliver the verified change and stop at the release gate

Author: Nikita Furletov. Date: 2026-12-13.

Implements the "Design" section of [spec.md](spec.md) for [intent.md](intent.md). Design already changed `docs/behavior.md`, `features/`, and the concepts in `docs/product.md`. Build writes the guidance, `docs/loop/deploy-stage.md`, and Balka's delivery procedure, `docs/deploy.md`, and brings the existing loop guidance in line with the contract. It does not edit clauses or scenarios.

## What the work proves

- **Clauses:** every clause in the [Deploy stage](../../docs/behavior.md#deploy-stage) feature (DEPLOY-1 to DEPLOY-18), and the changed LOOP-5, LOOP-7, LOOP-10, LOOP-12, and LOOP-27 in [`docs/behavior.md`](../../docs/behavior.md).
- **New scenarios:** all 14 in [`features/deploy-stage.md`](../../features/deploy-stage.md).
- **Changed scenarios:** "Maintain records a change that does not affect maintenance" in [`features/loop.md`](../../features/loop.md), and "Fresh agent tells an accepted intent from built guidance" in [`features/project-knowledge.md`](../../features/project-knowledge.md).

Balka has no scenario runner, so the scenarios are walked through by hand and none are run.

## Files that change

- `docs/loop/deploy-stage.md` (new). Deploy, addressed to the delivering agent. It opens by saying that Deploy is the agent's work, starts once the built change is accepted, takes every change, and has no acceptance (DEPLOY-6, DEPLOY-7), and links to `docs/loop/AGENTS.md`, the Deploy stage clauses, and `features/deploy-stage.md`. Its parts:
  - **The delivery procedure** (DEPLOY-2 to DEPLOY-4). The project keeps it in its `docs/`, and its root `AGENTS.md` routes delivering a change to it. It names each target, the command that delivers to it, the check that shows a delivery to it worked, how to roll it back, and which targets need a release authorization and who gives it. Read it before delivering. Balka's is `docs/deploy.md`.
  - **The revision** (DEPLOY-8, DEPLOY-9). Deliver the change's `Accept build` commit; find it with `git log -1 --grep "Accept build: <change title>"`. List the commits after it and the uncommitted changes. When any of them alters what the change built, deliver nothing and return the change to Build, naming what changed, as [Where findings go](../../docs/loop/AGENTS.md#where-findings-go) says.
  - **Delivering** (DEPLOY-4, DEPLOY-7, DEPLOY-18). For each target, run the procedure's command for that revision. Ask the owner nothing first. Use only the procedure's commands and the access you already have.
  - **The release gate** (DEPLOY-10 to DEPLOY-12). For a target that needs a release authorization, prepare the release, stop, and ask the person the procedure names to authorize that revision for that target. Deliver only once they do. An authorization covers one revision and one target. An accepted intent, plan, or built change, a verifier's report, or a passing check is not one.
  - **Checking and recording** (DEPLOY-13, DEPLOY-14). After delivering to a target, run the procedure's check. The delivery worked only when the check shows the revision at the target. Then make a commit `Deliver: <change title>` that changes no files (`git commit --allow-empty`), whose message names the revision, the target, and the check's output, and push it to the current working branch. One commit for each target. Do not ask the owner to confirm.
  - **When a delivery fails or cannot be checked** (DEPLOY-16 to DEPLOY-18). Roll back as the procedure says, and tell Deploy's owner what happened, with the command's output. Make no `Deliver` commit, do not say the change is delivered, and do not start Maintain. When the procedure's commands or your access are not enough, do not try another route, another command, or another credential; this section applies.
  - **Ending Deploy** (DEPLOY-15). Deploy ends once the change is delivered to every target in the procedure and each delivery is recorded. Then start Maintain in a new chat as [Starting the next stage](../../docs/loop/AGENTS.md#starting-the-next-stage) says, with one difference: send the owner no message about a delivery that worked. A delivered change is not yet observed in use; say which state you mean, as [Evidence](../../docs/loop/AGENTS.md#evidence) says.
- `docs/deploy.md` (new). Balka's delivery procedure (DEPLOY-5), short:
  - **Target.** One: the branch `1.0` at the origin. It needs no release authorization.
  - **Deliver.** `git push origin 1.0`. The `Accept build` commit is already pushed when the built change is accepted, so this push usually finds nothing to send; the check is what establishes the delivery.
  - **Check.** `git fetch origin 1.0:refs/remotes/origin/1.0`, then `git branch -r --contains <revision>`, which lists `origin/1.0` when the revision is there. This fetch differs from the spec's, as open question 1 says.
  - **Roll back.** `git revert` the change's commits and push to `1.0`. Never force-push. When the push itself failed, nothing reached `1.0` and there is nothing to revert.
- `docs/loop/AGENTS.md`:
  - **Stages.** Deploy's line links to `docs/loop/deploy-stage.md`. "A change moves to the next stage only once its current stage is accepted" adds "or, for Deploy, has ended" (LOOP-5). The paragraph after the list names Deploy among the stages with a document and leaves only Maintain without one.
  - **Owners and acceptance.** "Accepting a stage" excepts Deploy (LOOP-7). A new bullet says Deploy is the agent's work and has no acceptance: it ends as `docs/loop/deploy-stage.md` says, and its owner hears from it only when a change is not delivered (DEPLOY-7, DEPLOY-16, LOOP-6). "Accepting the change" says "once the stages the change needs have ended" (LOOP-10).
  - **Ending a stage.** The commit steps drop `deploy` and say that Deploy has no acceptance commit and records each delivery in a `Deliver: <change title>` commit, linking to `docs/loop/deploy-stage.md` (LOOP-12).
  - **Starting the next stage.** Says that after Deploy the agent starts Maintain the same way but does not tell the owner where it runs (DEPLOY-15).
  - **Delivery and maintenance.** The last bullet becomes: Deploy delivers every change, including one that leaves the delivery procedure as it is; when the change does not affect maintenance, Maintain records that in its acceptance commit, which changes no files, and its owner accepts it (LOOP-27).
- Root `AGENTS.md`, "Where to start": a new route, "Delivering a change", to `docs/loop/deploy-stage.md`, then `docs/deploy.md` (DEPLOY-1, DEPLOY-2). In "Every task", the acceptance bullet notes that Deploy is not accepted, linking to `docs/loop/AGENTS.md` as it does now.
- `docs/product.md`, "Current scope": bullets for Deploy's guidance in `docs/loop/deploy-stage.md` and Balka's delivery procedure in `docs/deploy.md`; the paragraph on stage guidance names Plan, Design, Build, Test, and Deploy, and says only Maintain has none yet.
- `README.md`: one line in the list linking `docs/deploy.md`, "how Balka's changes are delivered". The front page says how to develop the project, and delivery is part of that.
- `balka/007-ai-sdlc-deploy/plan.md`: departures, evidence, and the verifier's last report, recorded during Build.

## Affected documents

The documents listed above. Checked and not affected:

- `docs/behavior.md` and `features/`: the contract, already changed by Design.
- `docs/product.md`, "Concepts": already changed by Design.
- `docs/loop/build-stage.md`: it already starts Deploy after `Accept build`, as the spec expects.
- `docs/loop/test-stage.md`, `docs/loop/verifier.md`, `docs/loop/plan-stage.md`, `docs/loop/design-stage.md`, `docs/project-knowledge.md`, and `docs/piecemeal-growth.md`: they say nothing this change makes untrue.
- `balka/todo.md`: "Review in Deploy", "Agents in CI/CD", and "Controls" stay, as the intent's constraints say. No entry covers this work.

## Delivery and maintenance

This change defines Balka's delivery: it writes the procedure in `docs/deploy.md` and replaces Deploy's acceptance commit with `Deliver` commits. What is delivered and where stays the same: the accepted commits, pushed to `1.0`. No maintenance procedure exists or changes.

## Order of work

1. Write `docs/deploy.md`.
2. Write `docs/loop/deploy-stage.md`.
3. Update `docs/loop/AGENTS.md`, root `AGENTS.md`, `docs/product.md`, and `README.md`.
4. Run Build's checks under "Verification", fix what fails, and record the results and any departures here.
5. Start a verifier in a fresh context with the text of `docs/loop/verifier.md` and `balka/007-ai-sdlc-deploy`, as `docs/loop/test-stage.md` says. Fix its implementation findings and start fresh verifiers until one reports nothing open. Record the last report under "Evidence".
6. Ask the owner to accept the built change. On acceptance, commit everything together as `Accept build: AI SDLC Deploy — deliver the verified change and stop at the release gate`, push to `1.0`, and start Deploy in a new chat. That Deploy is the first to follow the new guidance and makes the first `Deliver` commit.

## Verification

Nothing here is executed by a runner.

- Walk through all 14 scenarios in `features/deploy-stage.md` and the two changed scenarios by hand against the new guidance. Record each expectation as checked or unchecked.
- Coverage: every clause ID in a `Covers` line of `features/deploy-stage.md` exists in `docs/behavior.md`, and each of DEPLOY-1 to DEPLOY-18 and the changed LOOP clauses is covered by a scenario.
- `git diff --check`.
- Every relative link in the changed and new Markdown files resolves, including its anchor.
- Follow the route from root `AGENTS.md` to `docs/loop/deploy-stage.md` and `docs/deploy.md`, as a delivering agent would.
- Run the check in `docs/deploy.md` against a revision on `origin/1.0` and one that is not there, and record both outputs.
- Search `docs/`, root `AGENTS.md`, and `README.md` for "Accept deploy", "acceptance commit", and statements that Deploy has no guidance or is accepted, and confirm none remains.

## Risks and rollback

- **The guidance contradicts itself.** `docs/loop/AGENTS.md` states the general rules for acceptance and handoff, and Deploy is now the exception to both. Each exception is stated where the general rule is, with the detail in `docs/loop/deploy-stage.md` only.
- **The gate is an instruction.** Nothing enforces it until controls exist, as the intent says.
- **Rollback.** The change is Markdown. Revert the `Accept build` commit and push to `1.0`.

## Alternatives considered

- **A script for Balka's check.** `docs/project-knowledge.md` asks for a script where agents repeat a procedure. Not taken: the spec's design is guidance in Markdown only, and the check is two Git commands.
- **Putting Balka's procedure in `docs/loop/deploy-stage.md`.** Not taken: the stage guidance applies to any project, and DEPLOY-5 names `docs/deploy.md`.
- **Leaving `README.md` as it is.** Not taken; the spec leaves it to Build.

## Open questions

1. **The check's fetch.** The spec's design gives the check as `git fetch origin 1.0`, then `git branch -r --contains <revision>`. In a clone whose fetch refspec does not include `1.0`, that fetch updates only `FETCH_HEAD` and leaves `origin/1.0` where it was. This happened in the clone this plan was written in: `origin/1.0` stayed at `ab86e69` while the origin's `1.0` was at `981f560`, and the check did not list `origin/1.0` for `981f560`, a revision that was delivered. Proposed: `git fetch origin 1.0:refs/remotes/origin/1.0`, which updates `origin/1.0` in any clone; with it the check listed `origin/1.0` for `981f560` and not for `90f575a`, which is only on `main`. The clauses and the scenarios do not name the command. The owner accepted the proposed command in chat on 2026-12-13.

## Departures

## Evidence

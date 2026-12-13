# Spec: AI SDLC Deploy — deliver the verified change and stop at the release gate

Author: Nikita Furletov. Date: 2026-12-13.

The problem and outcome are in [intent.md](intent.md). Deploy becomes the agent's work: it delivers the revision Build ended with by the project's delivery procedure, checks the delivery, records it in Git, and stops where the procedure asks for a release authorization. The owner hears from Deploy only when a change is not delivered. Balka gets its own delivery procedure. Review in Deploy, agents in CI/CD, and controls stay out, as the intent's constraints say.

## Vocabulary

In [`docs/product.md`](../../docs/product.md):

- **Delivery procedure**, **target**, and **release authorization** are new.
- **Stage** changes: Deploy is the agent's work and has no acceptance.
- **Evidence** changes: a change is delivered when the delivery procedure's check shows its revision at its target, not when the revision "reaches" it, so that a delivery nobody checked does not count.

## Clauses

All are in [`docs/behavior.md`](../../docs/behavior.md).

### Added

[Deploy stage](../../docs/behavior.md#deploy-stage), a new feature:

- DEPLOY-1: the route from root `AGENTS.md` to `docs/loop/deploy-stage.md`.
- DEPLOY-2 to DEPLOY-4: the delivery procedure, where it lives, and what it names.
- DEPLOY-5: Balka's own procedure.
- DEPLOY-6 and DEPLOY-7: Deploy starts once the built change is accepted, takes every change, and runs without the owner and without an acceptance.
- DEPLOY-8 and DEPLOY-9: the revision that is delivered, and what happens when the change was altered after it.
- DEPLOY-10 to DEPLOY-12: the release gate.
- DEPLOY-13 to DEPLOY-15: the check, the record, and the end of the stage.
- DEPLOY-16 to DEPLOY-18: a delivery that failed or could not be checked, and the limits on the agent's route and access.

No `DEPLOY` ID was used before.

### Changed

- [LOOP-5](../../docs/behavior.md#loop) and LOOP-7: Deploy ends without an acceptance, as DEPLOY-15 says. Both said every stage ends by acceptance.
- LOOP-10: the intent's owner accepts the change once its stages "have ended", not once they "are accepted", because Test and Deploy are not accepted.
- LOOP-12: the `deploy` step is removed, because Deploy has no acceptance commit. Its record is DEPLOY-14's `Deliver` commit.
- LOOP-27: only Maintain records that a change does not affect it and has that accepted. Deploy no longer records "nothing affected": it delivers every change (DEPLOY-6).

### Retired

None.

### Relied on, unchanged

LOOP-6 (Deploy still has an owner, the one who is notified), LOOP-14, LOOP-16, LOOP-17, LOOP-19, LOOP-23, LOOP-25, LOOP-26, LOOP-30, BUILD-17, and TEST-22. That a delivered change is not yet observed rests on the definition of evidence in `docs/product.md`, with no new clause.

## Scenarios

Balka has no scenario runner: **these scenarios have not been run**. They are Markdown checklists, walked through by hand.

### Added

[`features/deploy-stage.md`](../../features/deploy-stage.md), a new file with 14 scenarios covering every Deploy clause.

### Changed

In [`features/loop.md`](../../features/loop.md), "Deploy and Maintain record a change that affects neither" becomes "Maintain records a change that does not affect maintenance", because LOOP-27 no longer covers Deploy. The Deploy half is now "Agent delivers a change that leaves the procedure as it is" in `features/deploy-stage.md`.

In [`features/project-knowledge.md`](../../features/project-knowledge.md), "Fresh agent tells an accepted intent from built guidance" uses Maintain and intent 008 as its example instead of Deploy and intent 007, because its Given, that `docs/` describes no Deploy guidance, stops holding once this change is built. Its promise is unchanged.

### Retired

None.

### Kept behavior

In `features/loop.md`: "Owner accepts the built change and Test ends with it" (Deploy is next, LOOP-30), "Agent hands off to a new chat" and "Agent hands off when the harness cannot start a chat" (LOOP-16, LOOP-19), "Intent's owner accepts the whole change" (LOOP-10), and "Agent plans the changes to delivery and maintenance" (LOOP-26).

No scenario covers LOOP-14 (a failed commit or push), which a failed push of a `Deliver` commit relies on, or LOOP-17. They were uncovered before this change.

### What the scenarios freeze

- The paths `docs/loop/deploy-stage.md` and, for Balka, `docs/deploy.md`.
- That the agent delivers and records without asking the owner, and that there is no `Accept deploy` commit.
- The record: a commit `Deliver: <change title>` that changes no files and names the revision, the target, and the check's output.
- That the agent rolls back and tells the owner after a failed or unchecked delivery, and delivers by no command the procedure does not name.
- That an authorization for one revision does not cover the next.
- That `1.0` needs no release authorization.

They do not freeze the wording of the guidance, the layout of a delivery procedure, what "preparing the release" consists of in a project, or how the agent notifies the owner.

## Design

What Build plans against. All of it is guidance in Markdown.

- **`docs/loop/deploy-stage.md` (new).** Deploy for the delivering agent: read the project's delivery procedure; find the `Accept build` commit and check the change was not altered after it (DEPLOY-8, DEPLOY-9); deliver to each target, stopping for a release authorization where the procedure asks for one (DEPLOY-10 to DEPLOY-12); run the check and make the `Deliver` commit (DEPLOY-13, DEPLOY-14); start Maintain (DEPLOY-15); and what to do when a delivery fails or cannot be checked (DEPLOY-16 to DEPLOY-18). It also says what a project's delivery procedure must name (DEPLOY-2 to DEPLOY-4).
- **`docs/deploy.md` (new).** Balka's delivery procedure (DEPLOY-5). One target, the branch `1.0` at the origin. Deliver with `git push origin 1.0`. Check with `git fetch origin 1.0`, then `git branch -r --contains <revision>`, which lists `origin/1.0` when the revision is there. Roll back with `git revert` of the change's commits, pushed to `1.0`; never force-push. No release authorization. Because LOOP-12 already pushes the `Accept build` commit, the push in Deploy usually finds nothing to send, and the check is what establishes the delivery.
- **`docs/loop/AGENTS.md`.** The Deploy line links to `docs/loop/deploy-stage.md`; only Maintain is left without a document. "Owners and acceptance" says Deploy has no acceptance. The commit steps drop `deploy` and name the `Deliver` commit. "Delivery and maintenance" follows the new LOOP-27.
- **`docs/loop/build-stage.md`.** No change expected: it already starts Deploy after `Accept build`.
- **Root `AGENTS.md`.** A route for delivering a change: `docs/loop/deploy-stage.md`, then `docs/deploy.md`.
- **`docs/product.md`, "Current scope".** Lists Deploy's guidance and Balka's delivery procedure, and says only Maintain has none.
- **`README.md`.** Links `docs/deploy.md` if Build finds it belongs on the front page.

## Delivery and maintenance

The change defines how Balka is delivered: it writes the procedure down in `docs/deploy.md` and replaces Deploy's acceptance commit with a `Deliver` commit. What is delivered and where, accepted commits pushed to `1.0`, stays the same. Maintenance is not affected.

## Out of scope

- [Review in Deploy](../todo.md#other-work) and [agents in CI/CD](../todo.md#other-work).
- [Controls](../todo.md#agent-development) that enforce the gate. Until they exist it is an instruction.
- Watching the delivered change in use, in [Maintain](../008-ai-sdlc-maintain/intent.md).
- What happens after a release authorization is refused, beyond that the agent does not deliver (DEPLOY-10). Nobody has met the case.

## Verification

- Walk through every scenario in `features/deploy-stage.md` and the changed one in `features/loop.md` by hand. Record the expectations checked and those left unchecked; none have been run.
- Check that every clause ID in a `Covers` line exists in `docs/behavior.md`, and that each added or changed clause is covered.
- Run `git diff --check`, and check that relative links in the changed Markdown resolve.
- Follow the route from root `AGENTS.md` to `docs/loop/deploy-stage.md` and `docs/deploy.md`, as a delivering agent would.
- Run the check in `docs/deploy.md` against a revision that is on `origin/1.0` and one that is not, and record both outputs.
- This change's own Deploy is the first to follow the new clauses: it delivers by `docs/deploy.md` and makes the first `Deliver` commit.

## Fresh-eyes check

An agent with no prior context compared the intent with the diff of `docs/product.md`, `docs/behavior.md`, and `features/`. The design now addresses these findings:

- **Starting Maintain.** DEPLOY-15 pointed to LOOP-16 to LOOP-19, which start from an acceptance commit and have the agent tell the owner where the next stage runs. It now says the agent starts Maintain in a new chat and tells the owner nothing about a delivery that worked, as the owner confirmed in open question 3.
- **Who is notified.** DEPLOY-16 said "the owner"; it now says Deploy's owner.
- **"Explicit".** DEPLOY-11 now says a release authorization is an explicit decision.
- **A scenario going stale.** "Fresh agent tells an accepted intent from built guidance" assumed Balka has no Deploy guidance; it now uses Maintain.
- **Scenario shape.** Two Whens that were states are now actions, and four Thens now state everything their expectations check.

Not changed, for the owner to judge:

- **Additions beyond the intent's words.** The `Deliver: <change title>` commit that changes no files (DEPLOY-14); the route from root `AGENTS.md` to the procedure (DEPLOY-2); the path `docs/deploy.md` and that `1.0` needs no release authorization (DEPLOY-5); the `Accept build` commit as the revision (DEPLOY-8); and delivery to all the procedure's targets before Maintain (DEPLOY-15).
- **No clause of its own.** "A delivered change is not yet observed" rests on the definition of evidence. Nothing checks "watches the delivery to its end" beyond the check in DEPLOY-13.
- **Cases nobody has met.** A failure at a later target after an earlier delivery was recorded, a refused authorization, and a `Deliver` commit whose push fails, where LOOP-14 speaks only of acceptance commits.
- **Thin coverage.** No scenario shows an authorization used for another target (DEPLOY-11), or an accepted intent or plan taken as one (DEPLOY-12). The Balka scenario does not walk Balka's check and `Deliver` commit; DEPLOY-13 and DEPLOY-14 apply to it as to any project.
- **Whens with an outcome.** Three Whens join the agent's action with its result, such as "runs `make deploy-staging`, and it fails partway".

## Open questions

The owner confirmed each of these answers in chat on 2026-12-13:

1. **`1.0` and release authorization.** Balka's target `1.0` needs no release authorization (DEPLOY-5): the acceptance of the built change already authorizes pushing to the working branch, and the intent makes Deploy the agent's work. The alternative, not taken, names the owner as the person who authorizes each release to `1.0`.
2. **The record.** A delivery is recorded as a commit `Deliver: <change title>` that changes no files, one for each target (DEPLOY-14), in place of the `Accept deploy` commit. The alternative, not taken, is a file in the change's directory.
3. **Starting Maintain.** After the last `Deliver` commit the agent starts Maintain in a new chat and sends the owner no message, so the owner first hears of the change again from Maintain (DEPLOY-15). The alternative, not taken, keeps LOOP-18: the agent tells the owner where Maintain is running.

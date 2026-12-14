# Deploy

Deploy delivers a verified change by the project's delivery procedure and stops where a person must authorize the release. It is the agent's work. It starts once the built change is accepted, and every change goes through it, including one that leaves the delivery procedure as it is (DEPLOY-6). You deliver, watch the delivery to its end, and record the result without the owner; Deploy has no acceptance of its own (DEPLOY-7). Its owner hears from it only when a change is not delivered. The rest of the loop follows [`docs/loop/AGENTS.md`](AGENTS.md). The exact behavior is in the [Deploy stage](../behavior.md#deploy-stage) clauses and [`features/deploy-stage.md`](../../features/deploy-stage.md).

## The delivery procedure

A project keeps its delivery procedure in its `docs/`, and its root `AGENTS.md` routes delivering a change to it (DEPLOY-2). Balka's is [`docs/deploy.md`](../deploy.md). The procedure names, for each target (DEPLOY-3, DEPLOY-4):

- the command that delivers to it;
- the check that shows a delivery to it worked;
- how to roll it back;
- whether it needs a release authorization, and who gives it.

Read it before you deliver.

## The revision

- **What is delivered.** Deliver the revision Build ended with: the change's `Accept build` commit, which holds what the last verifier reported nothing open on and the owner accepted (DEPLOY-8). Find it with `git log -1 --grep "Accept build: <change title>"`.
- **Changed after Build.** List the commits after that commit and the uncommitted changes. When any of them alters what the change built, deliver nothing. Return the change to Build, naming what changed, as [Where findings go](AGENTS.md#where-findings-go) says (DEPLOY-9).

## Delivering

- **Open targets.** For each target that needs no release authorization, run the procedure's command for the revision. Ask the owner nothing first (DEPLOY-4, DEPLOY-7).
- **Within the procedure.** Deliver only by the procedure's commands and with the access you already have (DEPLOY-18).

## The release gate

- **Stop and ask.** For a target that needs a release authorization, prepare the release, stop, and ask the person the procedure names to authorize the release of that revision to that target. Do not deliver to the target until they do (DEPLOY-10).
- **One revision, one target.** A release authorization is an explicit decision for one revision and one target. It does not cover a later revision or another target; ask again (DEPLOY-11).
- **What is not one.** An accepted intent, plan, or built change, a verifier's report, or a passing check is not a release authorization (DEPLOY-12).

## Checking and recording

- **The check.** After delivering to a target, run the procedure's check for it. The delivery worked only when the check shows the revision at the target (DEPLOY-13).
- **The record.** Record each delivery that worked in a commit `Deliver: <change title>` that changes no files, made with `git commit --allow-empty`. Its message names the revision, the target, and the check's output. Push it to the current working branch. Make one commit for each target, and do not ask the owner to confirm the delivery (DEPLOY-14).

## When a delivery fails or cannot be checked

- **Roll back and tell the owner.** Roll back as the procedure says, and tell Deploy's owner what happened, with the output of the command that failed (DEPLOY-16).
- **Not delivered.** Make no `Deliver` commit, do not say the change is delivered, and do not start Maintain (DEPLOY-17).
- **No other route.** When the procedure's commands or your access are not enough, the delivery has failed. Do not deliver by another command or route, and do not look for or use another credential (DEPLOY-18).

## Ending Deploy

Deploy ends once the change is delivered to every target in the procedure and each delivery is recorded. When the project's maintenance procedure names something to observe after a delivery, then start Maintain in a new chat, as [Starting the next stage](AGENTS.md#starting-the-next-stage) says. When it names nothing, Deploy is the change's last stage, and the change is complete (LOOP-10). Either way, send the owner no message about a delivery that worked (DEPLOY-15).

A delivered change is not yet observed working in use; [`docs/loop/maintain-stage.md`](maintain-stage.md#observing-a-delivered-change) says what makes it observed. Say which state you mean, as [Evidence](AGENTS.md#evidence) says.

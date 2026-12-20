# Deploy

Deploy delivers a verified change by the project's delivery procedure and stops where a person must authorize the release. It is the agent's work. It starts once the built change is accepted, and every change goes through it, including one that leaves the delivery procedure as it is. You deliver, watch the delivery to its end, and record the result without the owner; Deploy has no acceptance of its own. Its owner hears from it only when a change is not delivered. The rest of the loop follows [`balka/loop/AGENTS.md`](AGENTS.md).

## The delivery procedure

A project keeps its delivery procedure in [`docs/deploy.md`](../../docs/deploy.md). The procedure names, for each target:

- the command that delivers to it;
- the check that shows a delivery to it worked;
- how to roll it back;
- whether it needs a release authorization, and who gives it.

Read it before you deliver.

## The revision

- **What is delivered.** Deliver the revision Build ended with: the change's `Accept build` commit, which holds what the last verifier reported nothing open on and the owner accepted. Find it with `git log -1 --grep "Accept build: <change title>"`.
- **Changed after Build.** List the commits after that commit and the uncommitted changes. When any of them alters what the change built, deliver nothing. Return the change to Build, naming what changed, as [Where findings go](AGENTS.md#where-findings-go) says.

## Delivering

- **Open targets.** For each target that needs no release authorization, run the procedure's command for the revision. Ask the owner nothing first.
- **Within the procedure.** Deliver only by the procedure's commands and with the access you already have.

## The release gate

- **Stop and ask.** For a target that needs a release authorization, prepare the release, stop, and ask the person the procedure names to authorize the release of that revision to that target. Do not deliver to the target until they do.
- **One revision, one target.** A release authorization is an explicit decision for one revision and one target. It does not cover a later revision or another target; ask again.
- **What is not one.** An accepted intent, plan, or built change, a verifier's report, or a passing check is not a release authorization.

## Checking and recording

- **The check.** After delivering to a target, run the procedure's check for it. The delivery worked only when the check shows the revision at the target.
- **The record.** Record each delivery that worked in a commit `Deliver: <change title>` that changes no files, made with `git commit --allow-empty`. Its message names the revision, the target, and the check's output. Push it as [Ending a stage](AGENTS.md#ending-a-stage) says. Make one commit for each target, and do not ask the owner to confirm the delivery.

## When a delivery fails or cannot be checked

- **Roll back and tell the owner.** Roll back as the procedure says, and tell Deploy's owner what happened, with the output of the command that failed.
- **Not delivered.** Make no `Deliver` commit, do not say the change is delivered, and do not start Maintain.
- **No other route.** When the procedure's commands or your access are not enough, the delivery has failed. Do not deliver by another command or route, and do not look for or use another credential.

## Ending Deploy

Deploy ends once the change is delivered to every target in the procedure and each delivery is recorded. When the project's maintenance procedure names something to observe after a delivery, then start Maintain in a new chat, as [Starting the next stage](AGENTS.md#starting-the-next-stage) says. When it names nothing, Deploy is the change's last stage, and the change is complete: suggest the reflection, as [`balka/loop/reflection.md`](reflection.md) says. Either way, send the owner no message about a delivery that worked.

A delivered change is not yet observed working in use; [`balka/loop/maintain-stage.md`](maintain-stage.md#observing-a-delivered-change) says what makes it observed. Say which state you mean, as [Evidence](AGENTS.md#evidence) says.

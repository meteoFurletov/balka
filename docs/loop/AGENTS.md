# The loop

Every change moves through one loop, taken from Anthropic's AI-native SDLC playbook, kept in [`docs/ai-native-sdlc-playbook.md`](../ai-native-sdlc-playbook.md). This document says:

- what each stage produces;
- who accepts each stage;
- how work moves from one stage to the next.

The terms are defined in [`docs/product.md`](../product.md). The exact behavior is in the [Loop](../behavior.md#loop) clauses and [`features/loop.md`](../../features/loop.md).

## Stages

1. **Plan** agrees on the problem, the outcome, and the scope, and produces `intent.md`, as [`docs/loop/plan-stage.md`](plan-stage.md) describes.
2. **Design** agrees on the vocabulary, the clauses, and the scenarios, and produces `spec.md` and its changes to `docs/product.md`, `docs/behavior.md`, and `features/`, as [`docs/loop/design-stage.md`](design-stage.md) describes.
3. **Build** writes `plan.md`, then implements the change against the accepted scenarios until its checks pass, as [`docs/loop/build-stage.md`](build-stage.md) describes. Planning the implementation is part of Build, not a separate stage.
4. **Test** runs inside Build: Build checks its own work as it goes, and a verifier in a fresh context checks it before the owner sees it, as [`docs/loop/test-stage.md`](test-stage.md) describes.
5. **Deploy** delivers the change by the project's delivery procedure, checks the delivery, and records it, as [`docs/loop/deploy-stage.md`](deploy-stage.md) describes.
6. **Maintain** watches the change in use and turns what is observed into a new intent.

A change moves to the next stage only once its current stage is accepted or, for Deploy, has ended.

Plan, Design, Build, Test, and Deploy have their own documents, [`docs/loop/plan-stage.md`](plan-stage.md), [`docs/loop/design-stage.md`](design-stage.md), [`docs/loop/build-stage.md`](build-stage.md), [`docs/loop/test-stage.md`](test-stage.md), and [`docs/loop/deploy-stage.md`](deploy-stage.md). Maintain does not have one yet; until it does, follow this document and root [`AGENTS.md`](../../AGENTS.md). The intents under `balka/` named `ai-sdlc-<stage>` record what each stage is meant to do, not what Balka does today. Maintain has no guidance beyond "Delivery and maintenance" below.

## Owners and acceptance

- **Owners.** The intent names its owner, the person who requested the change. Each stage has one owner: the intent's owner, unless they name someone else for that stage.
- **Accepting a stage.** A stage ends only when its owner accepts it by an explicit decision in chat, except Deploy. How closely the owner reviews first is up to them. Drafts, silence, and answers to individual questions are not acceptance.
- **Build is accepted twice:** the plan before implementation, and the built change after it. The implementation follows the accepted plan in the same chat.
- **Test inside Build.** Build's owner owns Test. The acceptance of the built change ends Test as well as Build, so Test has no acceptance of its own, and the next stage is Deploy.
- **Deploy without acceptance.** Deploy is the agent's work and has no acceptance. It ends as [`docs/loop/deploy-stage.md`](deploy-stage.md#ending-deploy) says, and its owner hears from it only when a change is not delivered.
- **Not accepted.** Only an intent is rejected, as [`docs/loop/plan-stage.md`](plan-stage.md) says. The work of every other stage, including Build's plan and built change, is accepted or worked on further. When the owner sends work back, they say what is wrong and, if they choose, how to fix it. Revise the work, working out the fix yourself when the owner gives none, and ask again.
- **Accepting the change.** Once the stages the change needs have ended, the intent's owner accepts the change as a whole.
- **Edits on acceptance.** If an owner accepts with a small edit, such as a word or a string, apply it and commit. For a larger edit, show the result and ask again.
- **Settled decisions.** Within a stage, do not ask again about decisions already settled.

## Ending a stage

- **Commit.** Commit the accepted work with the message `Accept <step>: <change title>`, for example `Accept design: Import orders`, and push it to the current working branch. The step is `intent` for Plan, `design` for Design, `plan` and then `build` for Build's two acceptances, `maintain` for Maintain, and `change` for the change as a whole. Deploy has no acceptance commit: it records each delivery in a `Deliver: <change title>` commit, as [`docs/loop/deploy-stage.md`](deploy-stage.md#checking-and-recording) says.
- **Who accepted.** The acceptance commit's author shows who accepted, so the stage runs under the Git identity of its owner. Balka does not check this.
- **Failures.** If the commit or the push fails, report it and do not move on.
- **Holding.** If the owner accepts and says to wait, commit and do not start the next stage.
- **Owner decisions.** When a stage needs a decision only an owner can make, ask in chat and wait. Do not guess to keep moving.

## Starting the next stage

After the commit, start the next stage in a new chat, session, or agent run, using whatever the harness provides. Give it a short task that names:

- the change's directory;
- the stage to start;
- the stage's owner, if it is not the intent's owner.

The new chat reads the accepted artifacts from the repository, not the previous conversation. Tell the owner where the next stage is running, then stop. If the harness cannot start a new chat, give the owner the task to paste into one.

After Deploy, start Maintain the same way once the last delivery is recorded, but do not tell the owner where it is running: the owner hears nothing about a delivery that worked.

## Where findings go

- Implementation findings return to Build, which fixes them and has the fixed work verified again, as [`docs/loop/test-stage.md`](test-stage.md#rounds) says.
- Any change to an accepted clause or scenario, including one a finding calls for, goes back to Design and its owner. The clause or scenario stays as accepted until Design changes it.
- A finding that changes the problem, the outcome, or the scope goes back to Plan.

Commit the findings, then start the earlier stage in a new chat with the findings in its task.

## Delivery and maintenance

The project's procedures for delivering and maintaining it live in its `docs/`. For each change:

- The spec states whether the change affects how the project is deployed or maintained.
- `plan.md` names what changes in those procedures, or says why nothing does.
- Deploy delivers every change, including one that leaves the delivery procedure as it is.
- When the change does not affect maintenance, Maintain records that in its acceptance commit, which changes no files, and its owner accepts it.

## Evidence

A claim that work is done says which state it means: accepted, verified, delivered, or observed. Evidence for one does not establish the others. The terms are defined in [`docs/product.md`](../product.md).

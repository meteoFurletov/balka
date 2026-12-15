# Intent: AI SDLC loop — the core of Balka

Author: Nikita Furletov. Owner: Nikita Furletov. Date: 2026-12-07.

## Problem

Balka needs one development loop for agents to follow. Without it, each agent decides for itself when a change is ready to move on, who accepts it, and where a finding belongs.

The intents for the loop's stages say what each stage should do, but no guidance has been built from them. [`docs/product.md`](../../docs/product.md) says so. For now, the owner and an agent work out the steps in chat for each change.

## Proposed outcome

Balka provides one loop, taken from Anthropic's [AI-native SDLC playbook](https://claude.com/resources/articles/the-ai-native-sdlc-playbook):

1. Plan — agree on the problem, the outcome, and the scope, and write `intent.md`.
2. Design — agree on the requirements and the acceptance scenarios, and write `spec.md` and the scenarios in `features/`.
3. Build — write `plan.md`, then implement the change until its checks pass. Planning the implementation is part of Build; it is not a seventh stage.
4. Test — verify the change independently and resolve the findings.
5. Deploy — deliver the change by the project's procedure.
6. Maintain — watch the change in use and turn what is observed into a new intent.

A change moves through the loop like this:

- **Owners.** The intent has one named owner, and so does each stage. A stage's owner can be a different person from the intent's owner, so a team can share the loop. When no one else is named, the intent's owner owns the stage. The change's recorded stages, owners, decisions, evidence, and outstanding work let another agent see where to continue.
- **Stage conditions.** A change moves to the next stage only once the current stage's conditions hold.
- **Every stage is accepted.** Each stage ends only when its owner accepts what it produced, by an explicit decision in chat. In Build, the stage's owner accepts the plan before implementation and the built change after it. Once the stages the change needs are accepted, the intent's owner accepts the change as a whole. How closely an owner reviews before accepting is up to them, but acceptance is always a decision they state. Drafts, silence, and answers to individual questions are not acceptance. Within a stage, the agent does not ask again about decisions already settled. Delivery that needs someone else's authorization still needs it.
- **Where findings go.**
  - Implementation findings return to Build, and then to Test.
  - A finding that changes the accepted scenarios stops the work and goes back to Design and its owner.
  - A finding that changes the problem, the outcome, or the scope goes back to Plan.
- **Project knowledge.** Agents use the relevant project knowledge throughout. The documents a change affects are planned, updated, and verified with the change.
- **Delivery and maintenance.** Every change considers how the project is delivered and maintained. The project's procedures for both live in its `docs/`.
  - Design states whether the change affects them.
  - Build's `plan.md` names what changes in those procedures, or says why nothing does, the same way it lists affected documents.
  - When a change affects neither, Deploy and Maintain record that and end. Otherwise they follow the project's procedures.
- **Evidence.** A claim that work is done says which kind of state it means: accepted, verified, delivered, or observed. Evidence for one does not establish the others.
- **Back to Plan.** Maintain can turn evidence into a new draft intent. That intent follows the same loop as work a person asks for.

The guidance lives in `docs/loop/`. `docs/loop/AGENTS.md` describes the loop and points to one document per stage: `plan.md`, `design.md`, `build.md`, `test.md`, `deploy.md`, and `maintain.md`. Each stage document covers:

- what the stage starts from;
- what the agent does;
- the artifact the stage produces, with that artifact's sections;
- how the stage ends;
- where findings go.

Root [`AGENTS.md`](../../AGENTS.md) points to the folder. The rules for writing intents move from it into `docs/loop/plan.md`. `docs/loop/` joins the [standard folder structure](../009-project-folder-structure/intent.md).

This change builds `docs/loop/AGENTS.md`, including the [stage handoff](../011-ai-sdlc-stage-handoff/intent.md). Each stage document is then built from that stage's accepted intent, in its own directory and in loop order:

1. Plan ([003](../003-ai-sdlc-plan/intent.md));
2. Design ([004](../004-ai-sdlc-design/intent.md), with the BDD contract from [010](../010-ai-sdlc-design-bdd-contract/intent.md));
3. Build ([005](../005-ai-sdlc-build/intent.md));
4. Test ([006](../006-ai-sdlc-test/intent.md));
5. Deploy ([007](../007-ai-sdlc-deploy/intent.md));
6. Maintain ([008](../008-ai-sdlc-maintain/intent.md)).

Once a stage is built, its guidance shapes the work on the next. Where a stage intent differs from this one on acceptance or on delivery and maintenance, its guidance follows this intent. For Balka itself, how changes are delivered and maintained is decided when Deploy and Maintain are built.

## Affected users and systems

This affects owners accepting each stage, and agents carrying changes through the loop. In the repository, it affects:

- root `AGENTS.md` and `docs/product.md`;
- the new `docs/loop/` folder;
- the specs and plans added to the stage intents' directories.

## Constraints

Keep the guidance short and give each fact one home, following [`docs/project-knowledge.md`](../../docs/project-knowledge.md) and [`docs/piecemeal-growth.md`](../../docs/piecemeal-growth.md). Each artifact's sections live in its stage document, with no separate templates folder. Keep the scenarios for this work few and simple. Balka has no scenario runner, so they are a manual checklist.

Keep the process independent of the app, model, or harness. This intent does not choose storage, APIs, commands, enforcement mechanisms, review tools, or deployment platforms.

Setup, a board, and reflection on the process support the loop but are not stages. These stay as separate work in the [todo list](../todo.md):

- operations for reading and updating change artifacts;
- change state;
- controls.

## Open questions

None.

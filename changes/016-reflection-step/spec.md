# Spec: Reflection step — improve how the owner and the agent work together

Author: Nikita Furletov. Date: 2026-12-20.

The problem and outcome are in [intent.md](intent.md). Once a change is complete, the agent that finished it reads the change's chats and sends the intent's owner its view of how the two worked together. If the owner takes it up, the lessons they agree on go into the project's own documents in an `Accept reflection` commit.

## Vocabulary

In [`balka/concepts.md`](../../balka/concepts.md), where Balka keeps the terms every project uses:

- **Reflection**, **chat history**, and **lesson** are added.
- **Owner** and **acceptance** change: the intent's owner also accepts the change's reflection, which is not a stage.

No term is retired.

## Clauses

All are in [`docs/behavior.md`](../../docs/behavior.md).

### Added

- [REFLECT-1 to REFLECT-13](../../docs/behavior.md#reflection), a new feature, Reflection: the route to its guidance (REFLECT-1), when it is suggested and what it is not (REFLECT-2, REFLECT-3), the chat history (REFLECT-4, REFLECT-5), the suggestion and leaving it (REFLECT-6, REFLECT-7), and the lessons, where they go, and their acceptance (REFLECT-8 to REFLECT-13).

### Changed

- [LOOP-12](../../docs/behavior.md#loop): `reflection` is a step an acceptance commit can name.
- [DEPLOY-15](../../docs/behavior.md#deploy-stage): when Deploy is the last stage, the suggestion follows it. The owner still hears nothing about the delivery itself.
- [MAINTAIN-16](../../docs/behavior.md#maintain-stage): it said that nothing follows Maintain. No stage does, and the suggestion follows.
- MAINTAIN-28: it says the suggestion is not one of the messages it limits, because Maintain has ended by then.

### Retired

None.

### Relied on, unchanged

LOOP-10, by which a change is complete without anyone accepting it. LOOP-14, by which a failed commit or push is reported. CORE-7, by which only a change in Balka's repository changes the core, and CORE-8, which says where a project's rules go.

## Scenarios

Balka has no scenario runner: **these scenarios have not been run**. They are Markdown checklists, walked through by hand.

### Added

- [`features/reflection.md`](../../features/reflection.md), a new file with eleven scenarios for the Reflection feature.

### Changed

In [`features/maintain-stage.md`](../../features/maintain-stage.md), because the owner now gets the suggestion where they got no message:

- "Agent ends Maintain with nothing found": no message to Dana becomes no message about the observation.
- "Agent finishes a change to Balka at its delivery": no message to the owner becomes no message about the delivery.

### Retired

None.

### Kept behavior

"Agent ends Deploy and starts Maintain" in [`features/deploy-stage.md`](../../features/deploy-stage.md) covers the silence about a delivery that worked, and the two changed scenarios cover that nobody accepts the change as a whole.

### What the scenarios freeze

The path `balka/loop/reflection.md`, the commit message `Accept reflection: <change title>`, the one message with the agent's view before the owner says anything, and that lessons stay out of the contract and the core. They do not freeze the wording of the message or of the guidance, or how an agent finds the chats.

## Design

What Build plans against.

- **Getting the chats.** The core cannot name where a harness keeps chats, so the agent uses what its harness gives it. What connects the chats is the change: they name its directory or its title, so the agent can search for those. Nothing new is stored, and no chat is copied into the repository. Alternatives not taken: each stage writing notes for the reflection as it ends, which adds work to every stage and keeps only what the agent noticed; and asking the owner to supply the chats, which makes the reflection work for them.
- **The suggestion is the agent's view.** One message does both, so the owner is not asked whether to reflect before there is anything to react to.
- **Lessons and the core.** An edit to the core raises its version and is released, so it goes through the loop as a change. In Balka's own repository a lesson for every project therefore becomes a todo item, and a lesson only for work on Balka goes directly into its own documents. Another project cannot edit the core, so it writes the lesson as its own rule.
- **`balka/loop/reflection.md` (new).** Reflection for the agent, in the order it happens: when, reading the chats, the suggestion, the discussion, the lessons and where they go, and the acceptance commit. Short.
- **`balka/loop/AGENTS.md`.** Says that a reflection follows a complete change and is not a stage, with a link; names `reflection` among the commit steps; and replaces "tell the owner nothing" after Deploy.
- **`balka/loop/deploy-stage.md` and `balka/loop/maintain-stage.md`.** Their endings send the agent to the reflection when the change is complete.
- **`balka/AGENTS.md` and `balka/README.md`.** The entry gains a line for reflecting on a complete change, and its rule on acceptance covers the reflection. The README names the document among the loop guidance.
- **`docs/deploy.md`.** "A change to the core" says that a lesson from a reflection on Balka that calls for an edit to the core goes into `changes/todo.md`. The core does not say this, since it holds nothing about Balka's own project.
- **`docs/product.md`.** The current scope lists reflection.
- **`balka/VERSION` and `balka/release-notes.md`.** The next minor version, 1.3, with a section that says what reflection adds and that a project has nothing to do.

## Delivery and maintenance

How Balka is delivered and maintained does not change; `docs/deploy.md` only gains the line above. The change is delivered to `main` and, because it changes the core, comes to the release as version 1.3, which Nikita authorizes.

## Out of scope

- How a project sends a lesson about the core to Balka: [Improvements from projects](../todo.md#other-work).
- Collecting friction that recurs across changes: [Process feedback](../todo.md#other-work).

## Verification

- Walk through each new and changed scenario by hand against the guidance, and record the expectations checked and those left unchecked.
- Check that every clause ID in a `Covers` line exists, and that every REFLECT clause is covered.
- Check by search that nothing in the core still says that the owner hears nothing once a change is complete.
- Check that relative links in the changed Markdown resolve, and run `git diff --check`.
- Give a fresh agent a finished change to reflect on, and record whether it finds the guidance, reads the chats, and writes one short message. It sends nothing and commits nothing.
- After delivery, this change is the first to get a reflection by the new guidance.

## Fresh-eyes check

An agent with no prior context compared the intent with the diff of `balka/concepts.md`, `docs/behavior.md`, and `features/`. The design now addresses these findings:

- MAINTAIN-28 still read as forbidding the suggestion; it now names it.
- Nothing said what happens when the discussion yields no lesson; REFLECT-7 does, with a scenario.
- A lesson about the core had two possible homes outside Balka's repository; REFLECT-12 gives one for each case, with scenarios.
- The scenario for a change to the contract used a product requirement as its lesson, and REFLECT-9 held two requirements; both are corrected.

Not changed, as choices for the owner:

- Lessons that edit the core wait as todo items in Balka's repository, where the intent only says this of accepted behavior.
- The agent does not ask again when the owner does not answer, and no time limit is set.
- When other people own some stages, the suggestion still goes only to the intent's owner, in the chat of the last stage.

## Open questions

None.

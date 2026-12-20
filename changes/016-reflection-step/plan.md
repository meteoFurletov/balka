# Plan: Reflection step — improve how the owner and the agent work together

Author: Nikita Furletov. Date: 2026-12-20.

This plan implements the accepted [intent.md](intent.md) and [spec.md](spec.md): the core gains `balka/loop/reflection.md`, the endings of Deploy and Maintain lead to it, and the core's version becomes 1.3.

## What the work proves

The added clauses REFLECT-1 to REFLECT-13 and the changed clauses LOOP-12, DEPLOY-15, MAINTAIN-16, and MAINTAIN-28 in [`docs/behavior.md`](../../docs/behavior.md), and RELEASE-2 and RELEASE-3, which this change follows. The eleven scenarios in [`features/reflection.md`](../../features/reflection.md), and "Agent ends Maintain with nothing found" and "Agent finishes a change to Balka at its delivery" in [`features/maintain-stage.md`](../../features/maintain-stage.md). Balka has no runner: the scenarios are walked through by hand.

## Files that change

New, `balka/loop/reflection.md`, about a page, in this order:

- **Opening.** What a reflection is, that it is not a stage, and that the change is complete and no other work waits for it.
- **When.** Once the change is complete, the agent that finished its last stage suggests it to the intent's owner, in the same chat, without asking first whether to reflect.
- **Reading the chats.** Read the chats of every stage of the change, by whatever means the harness gives and with the access the agent already has. The chats name the change's directory or its title, so search for those. Copy no chat into the repository. When a stage's chats cannot be read, look for no other access, name the stage in the suggestion, and do not say what happened in them; a commit or a record does not show it.
- **The suggestion.** One short message: what went well between the two, what did not, such as a request the owner had to repeat, and what the agent would do differently. It is about how they worked together, not about what was built. It ends by asking for the owner's view.
- **The discussion.** If the owner leaves it, by saying so or by not answering, do not ask again and record nothing. If they take it up, work their corrections and additions into the lessons. If no lesson comes of it, the reflection is over: record nothing and ask for no acceptance.
- **The lessons.** Each is a general rule, not an account of the conversation, in the project's own documents: root `AGENTS.md` if every task needs it, otherwise the document in `docs/` for its topic. None is kept in an agent's private memory instead. A lesson that calls for a change to a clause or a scenario goes into `changes/todo.md` as an item, and reflection edits neither. Reflection edits nothing in the core: a lesson that differs from it is written as the project's own rule.
- **Acceptance.** Show the owner each lesson as it would be written and where, then ask them to accept the reflection. Only once they do, commit the lessons as `Accept reflection: <change title>` and push, as "Ending a stage" in `balka/loop/AGENTS.md` says.

The core, edited in place:

- `balka/loop/AGENTS.md`: "Owners and acceptance" gains a bullet, after "A complete change", that a reflection follows a complete change, is not a stage, and is accepted by the intent's owner, with a link. "Ending a stage" names the step `reflection`. "Starting the next stage" replaces "Either way, tell the owner nothing…": the owner hears nothing about a delivery that worked, and when nothing is started the change is complete and the agent suggests the reflection.
- `balka/loop/deploy-stage.md`, "Ending Deploy": when Deploy is the last stage, the agent then suggests the reflection. The owner still gets no message about a delivery that worked.
- `balka/loop/maintain-stage.md`: "Ending Maintain", for a change, sends the agent to the reflection; "Nothing else" under "Telling people" says the suggestion comes after Maintain has ended. Maintain without a change leads to no reflection.
- `balka/AGENTS.md`: "Where to start" gains "Reflecting on a complete change"; the acceptance rule adds that the intent's owner accepts a reflection the same way.
- `balka/README.md`: the bullet on `balka/loop/` names `reflection.md`.
- `balka/VERSION`: `1.3`. Version 1.2 is released (`v1.2` is at the origin).
- `balka/release-notes.md`: a section for 1.3 above 1.2: what reflection adds, that the owner now gets one message after a change is complete, and that a project has nothing to do.

Balka's own documents:

- `docs/deploy.md`, "A change to the core": a lesson from a reflection on Balka that calls for an edit to the core goes into `changes/todo.md`, to become a change of its own.
- `docs/product.md`, "Current scope": a bullet for reflection, after Maintain's.

Not changed: `docs/behavior.md`, `features/`, and `balka/concepts.md`, which Design changed.

## Affected documents

All the documents above. Root `README.md` and root `AGENTS.md` are not affected: the README describes the stages and who accepts them, which stay as they are, and root `AGENTS.md` already sends work on a change to `balka/AGENTS.md`. `balka/adopt.md` and `balka/update.md` do not describe how a change ends.

## Delivery and maintenance

Neither procedure changes; `docs/deploy.md` only gains the line above. The change raises the version to 1.3, so Deploy brings it to the release, which Nikita authorizes. `docs/maintain.md` still names nothing to observe, so the reflection on a change to Balka follows Deploy.

## Order of work

1. Write `balka/loop/reflection.md`.
2. Edit the rest of the core, then Balka's own documents, in the order above.
3. Set `balka/VERSION` and write the release notes.
4. Run the checks under Verification and record them under Evidence.
5. Start a verifier with the text of `balka/loop/verifier.md` and this change's directory, `changes/016-reflection-step`.

## Verification

- A hand walk of each new and changed scenario against the guidance, each expectation recorded as checked or unchecked. They are checks of what the guidance says; no reflection with an owner is run.
- Every clause ID in a `Covers` line of the two scenario files exists, and every REFLECT clause is covered.
- A search of `balka/` for text that still says the owner hears nothing once a change is complete, or that nothing follows Maintain.
- A search of `balka/loop/reflection.md` for anything about Balka's own project or a particular harness: none.
- Every relative link in the changed Markdown resolves, including its heading.
- `python3 -m unittest discover tests`, which the change should not affect.
- `git diff --check`.
- The exercise from the spec: a fresh agent is given the finished change 015 and asked to reflect on it, as a dry run. Record whether it finds the guidance from root `AGENTS.md`, reads the chats it can reach and names the stages it cannot, and writes one short message. It sends nothing and commits nothing.

## Risks and rollback

- **The harness may not give the chats.** Then the suggestion names the stages it could not read. If it can read none, the suggestion has little to say, and the owner can leave it.
- **One more message after every change.** It is short, needs no answer, and is not repeated.
- **Rollback.** Revert the change's commits on `main`. A released 1.3 is corrected by a later version.

## Alternatives considered

- **The guidance inside `balka/loop/AGENTS.md`.** The spec fixes `balka/loop/reflection.md`, and an agent at another stage does not need it.
- **A template for the message.** It would fix the wording, which the spec leaves open, and three things to say need no form.

The alternatives for getting the chats are in the [spec](spec.md#design).

## Open questions

None.

## Departures

## Evidence

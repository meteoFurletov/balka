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

- **A small suggestion, and a shorter guide.** Asked to accept the built change, the owner sent it back: "I meant to make it like small suggestion, not like huge document that I gonna read." `balka/loop/reflection.md` now asks for one message of about 60 words, in plain sentences with no headings or lists: one thing that went well, the one thing that most needs to improve, what the agent would do differently, and the question. The guide itself is shorter and has two sections, "The suggestion" and "The lessons", in place of the plan's six. It keeps what the plan lists, except two explanations: that a commit or a record does not show what happened in a chat, and that the owner is not asked first whether to reflect.
- **Lessons about the core.** The plan says that a lesson that differs from the core is written as the project's own rule. `balka/loop/reflection.md` adds "unless the project's documents say where else it goes". Without it the guidance would contradict REFLECT-12 in Balka's own repository, where `docs/deploy.md` sends such a lesson to `changes/todo.md`.

## Evidence

Build's checks, on the working tree after the `Accept plan` commit:

- `python3 -B -m unittest discover tests`: `Ran 29 tests … OK`.
- A script over the changed Markdown, `docs/behavior.md`, and `features/reflection.md`: every relative link and its heading resolves; every ID in a `Covers` line of `features/reflection.md` and `features/maintain-stage.md` is a clause, and REFLECT-1 to REFLECT-13 are each covered.
- `grep -rniE "hears? (from it )?(only|nothing)|tell the owner nothing|nothing follows|no message|owner nothing" balka --include=*.md`: no line says that the owner hears nothing once a change is complete or that nothing follows Maintain. What remains is about the stage itself or about a delivery that worked.
- `grep -niE "claude|codex|REFLECT-|nikita|session" balka/loop/reflection.md`: nothing.
- `git diff --check`: clean.

Scenarios, walked through by hand against the guidance; none ran in a runner. "Checked" means that the guidance tells the agent to do each expectation, not that an agent was seen doing it:

- Agent finds the reflection guidance from the root: checked, from root `AGENTS.md` through `balka/AGENTS.md`, "Where to start"; also seen in the exercise.
- Agent suggests a reflection after Maintain: checked; "Ending Maintain", then the opening and "The suggestion".
- Agent suggests a reflection after Deploy: checked; "Ending Deploy" and "Starting the next stage".
- Agent cannot read the chats of a stage, and Owner leaves the suggestion unanswered: checked; "The suggestion", and the opening for nothing waiting.
- Owner corrects the agent's view, Owner accepts the reflection, Discussion yields no lesson, Owner accepts a lesson that calls for a change to the contract, and Owner accepts a lesson that differs from the core: checked; "The lessons".
- Owner of Balka accepts a lesson about the core: checked; "The lessons", and "A change to the core" in `docs/deploy.md`.
- Agent ends Maintain with nothing found, and Agent finishes a change to Balka at its delivery, in `features/maintain-stage.md`: checked; the owner still gets no message about the observation or the delivery.

The exercise, a fresh agent given the complete change 015 as a dry run, done three times, each by a new agent, as the guide was shortened. Each found the guide from root `AGENTS.md` and the chat of 015 by searching the harness's saved chats, and by its own report sent nothing, changed no file in the repository, and committed nothing:

- **First guide:** a message of about 300 words under headings. It said that the chat of the release was not found.
- **"Three or four plain sentences":** four long sentences, about 130 words. It did not mention the missing chat of the release, so the guide now also covers a missing part of a stage's chats.
- **"About 60 words", the guide as it is:** about 70 words, readable at a glance: one thing that went well, the repeated question, what it would do differently, and a question to the owner. It took the release as not settled in the chat and did not mention it in the message, so whether an agent reliably names a missing part of a stage is unverified.

Not run: the discussion with an owner, the lessons, and an `Accept reflection` commit. The reflection on this change, after its delivery, is the first to exercise them.

### Verifier rounds

Rounds 1 and 2 checked the longer guide, before the owner sent the built change back.

- **Round 1.** Open: the exception for lessons about the core was not recorded under Departures. It now is. The verifier found no other mismatch, and nothing for Design or Plan.
- **Round 2.** Nothing open. `python3 -B -m unittest discover tests`: `Ran 29 tests … OK`. `git diff --check`: clean. No broken relative link or heading; every `Covers` ID is a clause, and REFLECT-1 to REFLECT-13 are covered. Build changed nothing in `docs/behavior.md`, `features/`, or `balka/concepts.md`. No scenario ran: the verifier walked the eleven in `features/reflection.md` and the two changed ones in `features/maintain-stage.md` by hand, and the guidance supports each expectation; the neighboring flows of Deploy and Maintain stay consistent. The changed documents match the clauses by the route from root `AGENTS.md`. Unverified: the exercise on change 015, which the verifier did not repeat; whether an agent now writes a shorter suggestion; a real discussion, lessons, and `Accept reflection` commit; and the delivery and release of 1.3.
- **Round 3, the last, on the shorter guide.** Nothing open. `python3 -B -m unittest discover tests`: `Ran 29 tests … OK`. `git diff --check`: clean. 170 relative links, none broken; every `Covers` ID is a clause, and REFLECT-1 to REFLECT-13 are covered. Build changed nothing in `docs/behavior.md`, `features/`, or `balka/concepts.md`. No scenario ran: walked by hand, the guidance supports every expectation of the eleven in `features/reflection.md` and the two changed ones in `features/maintain-stage.md`, and the neighboring flows still hold. Observation, not a finding: the guide always asks for one thing to improve, while "Discussion yields no lesson" starts from a suggestion with none; its expectations still hold. Unverified: the exercises on change 015, which the verifier did not repeat; whether an agent reliably names a missing stage; a real discussion, lessons, and `Accept reflection` commit; and the delivery and release of 1.3.

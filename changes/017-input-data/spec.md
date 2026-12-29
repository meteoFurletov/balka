# Spec: New input data handling way

Author: Nikita Furletov. Date: 2026-12-29.

The problem and outcome are in [intent.md](intent.md). The owner hands the agent data in any form. The agent extracts what is useful now into the project's documents, puts what belongs to a change into that change's `input/`, and keeps the rest in `inbox/` until there is a use for it. It shows the result and commits it once the owner accepts. There is no intent, no stage, and one acceptance.

## Vocabulary

In [`balka/concepts.md`](../../balka/concepts.md), where Balka keeps the terms every project uses:

- **Input data**, **inbox**, and **extract** are added.
- **Owner** and **acceptance** change: input data has an owner, who accepts the result.
- **Core** and **core entry** change: the core holds the guidance for input data, and its entry leads to it.
- **Standard path** changes: `inbox/` is one.

No term is retired.

## Clauses

All are in [`docs/behavior.md`](../../docs/behavior.md).

### Added

- [INPUT-1 to INPUT-21](../../docs/behavior.md#input-data), a new feature, Input data: the route (INPUT-1), what the owner gives and what it is not (INPUT-2, INPUT-3), data with a use now (INPUT-4, INPUT-5), data for a change (INPUT-6 to INPUT-8), the inbox (INPUT-9 to INPUT-13), when the agent asks (INPUT-14), what becomes a change (INPUT-15 to INPUT-17), and the acceptance (INPUT-18 to INPUT-21).

### Changed

- [KNOW-3](../../docs/behavior.md#project-knowledge), [CORE-3](../../docs/behavior.md#core), and [ADOPT-7](../../docs/behavior.md#adopting): root `AGENTS.md`, the core entry, and the passage adoption adds spoke only of work on a change. An agent handed data would not have been sent anywhere.
- [CORE-2](../../docs/behavior.md#core): the core holds the guidance for input data.
- [CORE-4](../../docs/behavior.md#core): `inbox/` is a standard path, because the core names it. By ADOPT-4, a project's own `inbox/` that holds something else is then a conflict its owner decides.
- [TEST-5](../../docs/behavior.md#test-stage): the verifier also reads the change's `input/`, since Build works from it.

### Retired

None.

### Relied on, unchanged

LOOP-8, LOOP-11, and LOOP-13 for what acceptance is, LOOP-12 for where accepted work is pushed, LOOP-21 and LOOP-22 for what goes back to Design or Plan, KNOW-5 and KNOW-6 for where facts live, and PLAN-18, by which rejecting an intent leaves the inbox as it was.

## Scenarios

Balka has no scenario runner: **these scenarios have not been run**. They are Markdown checklists, walked through by hand.

### Added

- [`features/input-data.md`](../../features/input-data.md), a new file with nineteen scenarios for the Input data feature.
- "Agent routes input data from root `AGENTS.md`" in [`features/adopting.md`](../../features/adopting.md).
- "Verifier reads the input data of the change" in [`features/test-stage.md`](../../features/test-stage.md).

### Changed

None.

### Retired

None.

### Kept behavior

"Reader opens a project's root `AGENTS.md`" in [`features/core.md`](../../features/core.md) and "Agent adds the short passage to root `AGENTS.md`" in [`features/adopting.md`](../../features/adopting.md) cover that root `AGENTS.md` stays short and still sends work on a change to the core entry.

### What the scenarios freeze

The paths `balka/input-data.md`, `inbox/` with its `README.md`, and `input/` in a change's directory, and the commit message `Accept input: <what the data is about>`. They do not freeze file names in those folders, the form of an entry in `inbox/README.md`, or the wording of the agent's messages.

## Design

What Build plans against.

- **`balka/input-data.md` (new).** One short document in the order the work happens: put the data where it belongs, ask if needed, show, accept, commit; then how something leaves the inbox. It links to [`balka/project-knowledge.md`](../../balka/project-knowledge.md) for where facts live and how they are written. It sits beside `balka/loop/`, not in it, because it is not part of the loop.
- **No list of kinds.** Where data goes follows from one question, whether it has a use now and for whom: the project (`docs/`), one change (its `input/`), or nobody yet (`inbox/`).
- **The inbox is named for its state.** `inbox/` says that nothing in it is processed. `data/` was considered: it reads like a database, and many projects already have one for something else. A folder of reusable context in `docs/` was considered too: it would mix what is known with what was only received.
- **One list in the inbox.** `inbox/README.md` holds an entry for each item, so an agent sees everything that waits by reading one file, and nothing is written into the originals. A project has no `inbox/` until something goes into it, and adoption creates none, so the core names `inbox/README.md` by its path and does not link to it.
- **What keeps the inbox from piling up.** Plan and Design read the list when they start, and what is used is removed. Nothing scans or expires it; Git keeps what was removed.
- **Input stays apart from accepted artifacts.** Editing an accepted intent or spec would change what was accepted. A file in `input/` does not. From there, Build extracts what the project's documents need, as it already updates them.
- **`balka/loop/`.** In `AGENTS.md`, "Starting the next stage" says that the new chat also reads the change's `input/`, and "Ending a stage" that data given in the stage's chat and needed later is committed there with the accepted work. `plan-stage.md` and `design-stage.md` start with a look at `inbox/README.md`. `test-stage.md` and `verifier.md` name `input/` among what the verifier reads.
- **`balka/AGENTS.md` and `balka/README.md`.** The entry gains a line for input data under "Where to start", and both name `inbox/` among the project's own.
- **Root `AGENTS.md` and the passage in `balka/adopt.md`.** The line that sends work on a change to the core entry also sends data the owner hands over.
- **`balka/project-knowledge.md`.** "Where knowledge lives" covers `inbox/`, a change's `input/`, and material kept whole in `docs/`.
- **`docs/product.md`.** The current scope lists the workflow.
- **`balka/VERSION` and `balka/release-notes.md`.** The next minor version, 1.4. What a project has to do: change that one line in its root `AGENTS.md`, and, if it has an `inbox/` that holds something else, decide where that goes.

Alternative not taken: a lighter kind of change with a record of its own. It would keep a directory and an intent for every piece of data, which is what the owner wants to avoid; the `Accept input` commit is the record.

## Delivery and maintenance

How Balka is delivered and maintained does not change. The change is delivered to `main` and, because it changes the core, comes to the release as version 1.4, which Nikita authorizes.

## Out of scope

- Data that reaches the repository without an owner handing it over, such as a control center gathering it on its own.
- How a project sends a lesson about the core to Balka: [Improvements from projects](../todo.md#other-work).

## Verification

- Walk through each new scenario by hand against the guidance, and record the expectations checked and those left unchecked.
- Check that every clause ID in a `Covers` line exists, and that every INPUT clause is covered.
- Check that relative links in the changed Markdown resolve, and run `git diff --check` and `python3 -m unittest discover tests`.
- Give a fresh agent, in a copy of the repository, a piece of data that mixes a fact, something with no use yet, and a request for new behavior. Record whether it finds the guidance, puts each part where it belongs, proposes a change for the last, and commits nothing.

## Fresh-eyes check

An agent with no prior context compared the intent with the diff of `balka/concepts.md`, `docs/behavior.md`, and `features/`, twice: before and after the inbox was added. The design now addresses these findings:

- Data given in a stage's chat could be lost to later stages (INPUT-8), and the verifier did not read input data (TEST-5).
- Data that contradicts a clause fell under both asking and proposing a change (INPUT-14, INPUT-16), and the return of a change under way was unclear (INPUT-17).
- What happens to an item used only in part had three answers. It stays whole, and its entry says what was extracted (INPUT-13).
- Project facts in a change's input could stay buried in its record (INPUT-6), and nothing said that the accepted artifacts apply over input (INPUT-7).
- Data that calls for a change had nowhere to wait; it waits in the inbox (INPUT-16).
- The intent did not cover data that waits. It is revised, and the owner accepts it again before the design.

Left as choices for the owner:

- Whoever hands over the data accepts the result, so nobody else has to.
- No clause covers data that should not go into Git, such as passwords or personal data; the owner's review before the commit is the only safeguard.

Not covered by a scenario: data that is unclear rather than contradictory, a small edit on acceptance, a failed commit or push, material whose place the documents already name, and a use the agent proposes.

## Open questions

- **Where is data stored, and by which rules?** Nikita: input for a change goes into the change's `input/`. Input that leads to no change yet is kept unprocessed in a folder of its own, and is extracted into `docs/` once there is a use for it. He agreed to the name `inbox/`.

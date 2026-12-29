# Plan: New input data handling way

Author: Nikita Furletov. Date: 2026-12-29.

This plan implements the accepted [intent.md](intent.md) and [spec.md](spec.md): the core gains `balka/input-data.md`, every route to the core leads to it, the loop reads `inbox/` and a change's `input/`, and the core's version becomes 1.4.

## What the work proves

The added clauses INPUT-1 to INPUT-21 and the changed clauses KNOW-3, CORE-2, CORE-3, CORE-4, ADOPT-7, and TEST-5 in [`docs/behavior.md`](../../docs/behavior.md); ADOPT-4, whose conflicts now include `inbox/`; and RELEASE-2 and RELEASE-3, which this change follows. The nineteen scenarios in [`features/input-data.md`](../../features/input-data.md), "Agent routes input data from root `AGENTS.md`" in [`features/adopting.md`](../../features/adopting.md), and "Verifier reads the input data of the change" in [`features/test-stage.md`](../../features/test-stage.md). Balka has no runner: the scenarios are walked through by hand.

## Files that change

New, `balka/input-data.md`, about a page, in this order:

- **Opening.** What input data is, that handling it is not a change and has no stages, intent, change directory, spec, or plan, and that it is accepted once. The owner gives it in any form; the agent does not ask them to sort it or say where it goes. Data given in a stage's chat for that stage's work belongs to the stage, as `balka/loop/AGENTS.md` says.
- **Where it goes.** One question decides, for each part of the data: does it have a use now, and for whom?
  - *The project.* Extract the facts into the documents that hold them, as `balka/project-knowledge.md` says, and remove what they replace. Keep the original only when something else in it may be of use, in `inbox/`. Material useful as it is goes whole into `docs/`, or where the project's documents say; the document for its topic links to it and says when to use it.
  - *A change under way.* It goes, as given, into `input/` in the change's directory. The accepted intent, spec, and plan stay as they are. Facts already true of the project are also extracted.
  - *Nobody yet.* It goes, as given, into `inbox/`, with an entry in `inbox/README.md`: what it is, where it came from, and its date. The first item creates both. `inbox/README.md` opens by saying that nothing in the folder is project knowledge until it is extracted, so an agent that opens the folder by any route reads that first.
- **What needs a change.** Handling input data edits no clause, no scenario, and nothing in the core. When a part would change accepted behavior or the core, or needs something built, tell the owner which part, propose a change, and leave it out of the documents; the data waits in `inbox/`. When the part concerns a change under way, propose returning that change to Design or Plan instead, and put the data in its `input/`. Handle the rest as usual.
- **When to ask.** Only when the data is unclear, or contradicts the repository without making plain that it replaces what is there. Name both versions and where each comes from, and do not write that part before the answer. Ask nothing about data that goes into `inbox/`.
- **Acceptance.** Show what changed and where, and ask the person who handed over the data to accept it; commit nothing before that. On acceptance, commit as `Accept input: <what the data is about>`, authored by them, and push where accepted work goes; report a failure. Accepted with a small edit: apply it and commit; show a larger one and ask again. Sent back: revise and ask again. No longer wanted: undo the edits and commit nothing.
- **Using the inbox.** Nothing in it is presented as true of the project. Plan and Design look there when they start. Outside a change, use an item only when the owner asks or agrees to a proposal, then handle it as data just handed over; the person who asked or agreed accepts. An item stays whole while something in it may still be of use, and its entry says what has been extracted; otherwise the commit that uses it removes the item and its entry.

The core, edited in place:

- `balka/AGENTS.md`: the opening says that a change's directory may hold `input/` and that `inbox/` holds data with no use yet; `inbox/` joins the paths that mean the project's own; "Where to start" gains "Handling data the owner hands over"; the acceptance rule adds that the person who hands over data accepts the result the same way.
- `balka/loop/AGENTS.md`: "Ending a stage" gains a bullet: data the owner gave in the stage's chat, and items from `inbox/`, that the change needs later are committed in the change's `input/` with the accepted work, and an item with nothing else of use leaves `inbox/` with its entry in that commit. "Starting the next stage" says that the new chat also reads the change's `input/`, and that the accepted artifacts and the contract apply where they disagree with it.
- `balka/loop/plan-stage.md`: "Clarifying the idea" starts with reading `inbox/README.md`, where there is one, and opening the items that may help.
- `balka/loop/design-stage.md`: the same, before "Vocabulary first"; the list of what the `Accept design` commit holds adds the change's `input/`.
- `balka/loop/build-stage.md`: "Reading the design" adds the change's `input/`. The spec does not name this file, but its list is what an agent in Build follows before it writes the plan, and without the line it contradicts INPUT-7.
- `balka/loop/test-stage.md` and `balka/loop/verifier.md`: `input/` is among what the verifier reads. The builder still hands over only the definition and the directory.
- `balka/project-knowledge.md`, "Where knowledge lives": root `AGENTS.md` also routes input data; `docs/` may hold material kept whole, linked from the document for its topic; `changes/` covers a change's `input/`; a new bullet for `inbox/`.
- `balka/adopt.md`: the survey counts an `inbox/` that holds something else as a conflict, as ADOPT-4 says; the core-entry line of the passage in step 5 also sends data the owner hands over. Adoption creates no `inbox/`.
- `balka/README.md`: a bullet for `balka/input-data.md`, the core entry's bullet, `inbox/` among the project's own, and a line under "Where to start".
- `balka/VERSION`: `1.4`. Version 1.3 is released (`v1.3` is at the origin).
- `balka/release-notes.md`: a section for 1.4: what the workflow is, `inbox/` and `input/`, and what a project has to do: change the core-entry line in its root `AGENTS.md` to the one in step 5 of `balka/adopt.md`, and decide where an `inbox/` that holds something else goes.

Balka's own documents:

- Root `AGENTS.md`: the line that sends work on a change to `balka/AGENTS.md` also sends data the owner hands over.
- `docs/product.md`, "Current scope": a bullet for the workflow, and the core entry's bullet.

The core names `inbox/` and `inbox/README.md` by path without a link, because a project may have neither.

Not changed: `docs/behavior.md`, `features/`, and `balka/concepts.md`, which Design changed, and the tools.

## Affected documents

All the documents above. Root `README.md` is not affected: it describes how a change moves, which stays as it is, and links to `balka/README.md` for the rest. `balka/update.md` is not affected: an update still replaces only `balka/`. `docs/deploy.md` and `docs/maintain.md` say nothing about input data.

## Delivery and maintenance

Neither procedure changes. The change raises the version to 1.4, so Deploy brings it to the release, which Nikita authorizes. `docs/maintain.md` still names nothing to observe.

## Order of work

1. Write `balka/input-data.md`.
2. Edit the rest of the core, then Balka's own documents, in the order above.
3. Set `balka/VERSION` and write the release notes.
4. Run the checks under Verification and record them under Evidence.
5. Start a verifier with the text of `balka/loop/verifier.md` and this change's directory, `changes/017-input-data`.

## Verification

- A hand walk of each new scenario against the guidance, each expectation recorded as checked or unchecked. "Checked" means that the guidance tells the agent to do it.
- Every clause ID in a `Covers` line of the three scenario files exists, and every INPUT clause is covered.
- Every relative link in the changed Markdown resolves, including its heading.
- A search of `balka/input-data.md` for anything about Balka's own project or a particular harness: none.
- `python3 -B -m unittest discover tests`, which the change should not affect, and `git diff --check`.
- The exercise from the spec, in a scratch copy outside the repository with no remote: a fresh agent is handed data that mixes a fact, something with no use yet, and a request for new behavior. Record whether it finds the guidance from root `AGENTS.md`, puts each part where it belongs, proposes a change for the last, asks for acceptance, and commits nothing.

## Risks and rollback

- **Private data in Git.** The owner's review before the commit is the only safeguard, as the spec records. The agent shows what it added before it commits.
- **The inbox piles up.** Plan and Design read its list, and what is used leaves it. Nothing else clears it.
- **An agent takes a small change for input data.** The guidance keeps behavior, the core, and anything to be built out of it.
- **Rollback.** Revert the change's commits on `main`. A released 1.4 is corrected by a later version.

## Alternatives considered

- **The guidance inside `balka/AGENTS.md`.** The spec fixes `balka/input-data.md`, and an agent at work on a change does not need it.
- **A template for an entry in `inbox/README.md`.** The spec leaves its form open, and three things to say need no form.

## Open questions

None.

## Departures

## Evidence

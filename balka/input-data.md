# Input data

Input data is anything the owner hands you to put into the repository: a pasted email, a file, notes from a call, a price list. Handling it is not a change: it has no stages, no intent, no change directory, no spec, and no plan, and it is accepted once. The terms are in [`balka/concepts.md`](concepts.md).

The owner gives the data in any form. Do not ask them to sort it or to say where it goes; that is your work. Data that the owner gives in a stage's chat for that stage's work belongs to the stage, as [Ending a stage](loop/AGENTS.md#ending-a-stage) says, and gets no acceptance of its own.

## Where it goes

Ask of each part of the data whether it has a use now, and for whom:

- **The project.** Extract the facts into the documents that hold them, as [`balka/project-knowledge.md`](project-knowledge.md) says, and remove what they replace. Do not keep the original, unless something else in it may be of use; then it goes into `inbox/`.
- **The project, as it is.** Material that is useful whole, such as a price list, goes whole into `docs/`, or where the project's documents say it is kept. The document for its topic links to it and says when to use it.
- **A change under way.** The data goes, as given, into `input/` in that change's directory. Leave the change's accepted intent, spec, and plan as they are. Also extract the facts in it that are already true of the project.
- **Nobody yet.** The data goes, as given, into `inbox/`. Add an entry to `inbox/README.md` that says what it is, where it came from, and its date. The first item creates both; start `inbox/README.md` with a line saying that nothing in the folder is project knowledge until it is extracted.

## What needs a change

Handling input data edits no clause, no scenario, and nothing in the core. When part of the data would change accepted behavior or the core, or needs something built:

- Tell the owner which part, and leave it out of the documents.
- Propose a change for it, and put the data in `inbox/`, where it waits until that change takes it.
- When the part concerns a change under way, propose returning that change to Design or Plan instead, as [Where findings go](loop/AGENTS.md#where-findings-go) says, and put the data in that change's `input/`.

Handle the rest of the data as usual.

## When to ask

Ask about the data only when it is unclear, or when it contradicts what the repository says without making plain that it replaces it. Name both versions and where each comes from, and do not write that part before the owner answers. Data that contradicts a clause or a scenario needs a change instead, as above. Ask nothing about data that goes into `inbox/`.

## Acceptance

Show the owner what you changed and where, and ask them to accept it. The person who handed over the data accepts the result. Commit nothing before they do: silence or an answer to a question is not acceptance.

- **Accepted.** Commit as `Accept input: <what the data is about>`, authored by the person who accepted, and push it where the project's documents say accepted work goes. Report a commit or a push that fails. Apply a small edit that comes with the acceptance and commit; show a larger one and ask again.
- **Sent back.** Revise the result and ask again.
- **No longer wanted.** Undo your edits and commit nothing.

## Using the inbox

Nothing in `inbox/` is project knowledge. Do not present it as true of the project until it is extracted; if you mention it, say that it comes from unprocessed data. A project without an `inbox/` has nothing waiting.

- **In a change.** Plan and Design look in the inbox when they start, and take what the change needs into its `input/`, as [Ending a stage](loop/AGENTS.md#ending-a-stage) says.
- **Outside a change.** Use an item only when the owner asks for it or agrees to your proposal. Then handle it as data they have just handed over; the person who asked or agreed accepts the result.
- **What stays.** An item stays whole while something in it may still be of use, and its entry says what has been extracted. Otherwise the commit that uses it removes the item and its entry.

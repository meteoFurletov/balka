# Release notes

One section for each version of the core, newest first. Each says what the version changes for a project and what a project has to do when it takes it.

## 1.4

The owner can hand an agent any data, in any form, without an intent or a change. The agent extracts the facts into the project's documents, or keeps useful material whole in `docs/`; puts data for a change under way into `input/` in that change's directory; and keeps what has no use yet in `inbox/`, listed in `inbox/README.md`. It shows the result, and once the person who handed over the data accepts it, commits it as `Accept input: <what the data is about>`. Data that would change accepted behavior, or needs something built, becomes a proposed change. Plan and Design look in `inbox/` when they start, and every stage and the verifier read the change's `input/`. [`balka/input-data.md`](input-data.md) says how it runs.

**What a project has to do.** In root `AGENTS.md`, replace the line that sends work on a change to `balka/AGENTS.md` with the second item of the passage in step 5 of [`balka/adopt.md`](adopt.md), adapted to the project's wording. If the project has an `inbox/` that holds something else, decide where that goes. Nothing creates an `inbox/` until there is data to put in it.

## 1.3

Once a change is complete, the agent that finished its last stage reads the change's chats and sends the intent's owner a small suggestion, a few sentences on how the two could work together better, where the owner got no message before. The owner may leave it unanswered. The lessons the owner accepts go into the project's own documents in an `Accept reflection: <change title>` commit. Reflection is not a stage, and nothing waits for it. [`balka/loop/reflection.md`](loop/reflection.md) says how it runs.

**What a project has to do.** Nothing.

## 1.2

The core has two tools in `balka/tools/`, which need Python 3 and nothing else. `python3 balka/tools/tree.py <folder>` prints a folder as a compact tree, with the size of each Markdown file of 4 kB or more, followed by the tools an agent can run, each Python script with the first line of its docstring, which says how to call it. `python3 balka/tools/outline.py <file>` prints a Markdown file's headings with the lines each section spans, so an agent can read one section of a large document. A project keeps tools of its own in a top-level `tools/`, and the tree lists them next to the core's. The core's guidance no longer says how an agent starts: root `AGENTS.md` is the one place that does.

**What a project has to do.** In root `AGENTS.md`, replace the line that says how to see the project's documents with the first item of the passage in step 5 of [`balka/adopt.md`](adopt.md), adapted to the project's wording. Where the project already has scripts for agents, it may move them to `tools/`, so the tree lists them; nothing requires it.

## 1.1

The core is now the whole directory `balka/`. A project's change records, one numbered directory for each change, live in a top-level `changes/` directory, and its todo list is `changes/todo.md`. A new change gets its directory under `changes/`. Adopting takes `balka/` whole and moves existing change records out of it, and an update replaces `balka/` whole.

**What a project has to do.** A project that has 1.0 keeps its change records and `todo.md` in `balka/`, and the update procedure stops for it at the comparison. Do this by hand, once:

1. Create `changes/`, then move each numbered directory in `balka/` into it, and `balka/todo.md` to `changes/todo.md`, with `git mv`. Change no line in the records.
2. Update the links to them in the project's own documents and code.
3. Replace `balka/` with that of 1.1, as step 5 of [`balka/update.md`](update.md) says.

## 1.0

The first release. The core holds the loop guidance from Plan to Maintain, the verifier's definition, the concepts, the rules for project knowledge and for designing for present needs, and the procedures for adopting and updating.

**What a project has to do.** Nothing to update from: a project takes 1.0 by adopting Balka, as [`balka/adopt.md`](adopt.md) says.

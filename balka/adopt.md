# Adopting Balka

A project adopts Balka by this one procedure. An agent follows it in the project's repository, for the project's owner. It needs only Git and the files of the two repositories: no plugin, marketplace, or installation.

Adoption gives the project the core, which [`balka/README.md`](README.md) describes, and sets up the documents the project writes itself. The terms are in [`balka/concepts.md`](concepts.md).

- **Running it again is safe.** Every step first checks what is in place, leaves it as it is, and does only what is missing.
- **The project's own way of landing changes.** In a project that already lands its changes by a process, such as pull requests, carry the adoption as one of the project's changes, by that process.
- **Nothing of Balka's own project.** The project receives the core and nothing else from Balka's repository. Copy none of Balka's own `docs/`, `features/`, or `changes/`, and none of their content.

## 1. Get Balka

Use the address of Balka's repository that you were given. If you have none, ask the owner for it.

Adoption takes the newest released version: the highest tag of the form `v<major>.<minor>` at that address. Never take the core from a branch or from a revision without such a tag.

```sh
git ls-remote --tags --sort=-v:refname <address> 'v*'
git clone --depth 1 --branch v<version> <address> <temporary directory outside the project>
```

Check that `balka/VERSION` in the clone names that version.

## 2. Survey, and report before writing

Read the project; change nothing yet. Find:

- **The core.** Whether the project's `balka/` holds none of the core's files, the core, or something else. When it holds the core at the version its `balka/VERSION` names, the core is in place. When it holds an older version, taking the newer one is an update: follow [`balka/update.md`](update.md) for that.
- **Change records.** Whether the project keeps numbered change directories, or a todo list, under `balka/`, as a project that ran an earlier Balka does. Step 3 moves them to `changes/`.
- **The project's documents.** For each of `docs/product.md`, `docs/behavior.md`, `docs/deploy.md`, `docs/maintain.md`, and `changes/todo.md`: whether the project has nothing there, has what Balka keeps there, or has something else. Step 6 says what each holds.
- **Conflicts.** A conflict is a file or directory of the project at one of those paths, or at `features/`, that holds something other than what Balka keeps there, such as a `docs/behavior.md` that is not a behavior contract or a `features/` that holds something other than scenarios. So is an `inbox/` that holds something other than input data with its list in `inbox/README.md`, which [`balka/input-data.md`](input-data.md) describes. So is a `changes/` that holds something other than change records and a todo list, and anything in `balka/` that is neither the core nor a change record or todo list that step 3 moves. The project's root `AGENTS.md` and README, its existing scenarios, and its existing change records are not conflicts; steps 3, 5, and 6 cover them. Nor is an existing `tools/`, whatever it holds: it is where the project keeps its own tools, and adoption leaves it as it is.
- **Documents to reuse.** The documents the project already maintains that hold its product knowledge, how its changes are delivered, how it is watched after a delivery, or rules about how its changes move.
- **Scenarios.** Whether the project's existing scenarios are in a usable state: each is readable, they have one consistent shape, and each can be run or walked through as written.
- **Root `AGENTS.md`.** Whether it holds more than a short route: what the project is, how to find its documents, and the few rules every task needs.

Then report to the owner, before any file changes:

- what is already in place: the core and its version, and each of the project's documents at its standard path;
- what the project will receive: the core in `balka/`, at which version;
- which change records and todo list you will move from `balka/` to `changes/`;
- which existing documents you will reuse, and where each, or each part, will go;
- which documents the project has to write itself, and what you will have to ask;
- each conflict, with what the file holds, and the question of what to do with it;
- when the scenarios are not usable or there are none, that they are not, why, and the question whether to bring them into the scenario shape or to write the project's scenarios from scratch.

The owner decides each conflict. While one is undecided, write nothing: do not overwrite, move, or rename the conflicting file, and do not start the steps below.

## 3. Move the project's change records

`balka/` holds the core and nothing else. A project keeps its change records, one numbered directory for each change, in `changes/`, and its todo list in `changes/todo.md`.

Where the project has numbered change directories under `balka/`, create `changes/` if the project has none, then move each into it with `git mv`, and a `balka/todo.md` to `changes/todo.md`. They keep their numbers and their format. Change no line in them, not even a link that the move breaks. Where the project's records are already in `changes/`, there is nothing to move.

## 4. Take in the core

Copy the clone's `balka/` into the project as `balka/`, whole and unchanged. For example, from the clone's root:

```sh
cp -R balka <project>/
diff -r balka <project>/balka
```

The comparison shows no difference when the project's `balka/` is Balka's.

## 5. Root `AGENTS.md`

Root `AGENTS.md` stays the project's own, and short. Keep what the project wrote there, and add this passage, adapted to the project's wording:

```markdown
## Finding your way

- Run `python3 balka/tools/tree.py docs` before other work, to see the project's maintained documents and the tools you can run. When the tree shows a Markdown file with its size, run `python3 balka/tools/outline.py <file>` before reading it, and read only the sections your task needs, by their lines. [`docs/product.md`](docs/product.md) says what the project is and defines its terms. [`docs/behavior.md`](docs/behavior.md) and [`features/`](features/) are its contract: the behavior it promises.
- Any work on a change, and any data the owner hands you to put into the repository, starts at [`balka/AGENTS.md`](balka/AGENTS.md), which leads to the guidance for it.
- The contract changes only in Design. Any other work that finds a clause or a scenario wrong reports it and leaves it as it is.
- A question is not permission to change files. Answer the question; change files only when asked.
```

Where the project has no root `AGENTS.md`, write one: what the project is in a line or two, then the passage.

Root `AGENTS.md` does not describe the stages, who accepts them, or how a stage ends; the core does. Where it holds more than a short route, such as a long section on one topic, propose to the owner which parts move to the document in `docs/` for their topic. Move a part only on the owner's decision, with the wording it had, and leave no second copy behind.

## 6. The project's documents

For each document below:

- **In place.** Leave it as it is.
- **The project already maintains that knowledge elsewhere.** Move it to the standard path: with `git mv` when a whole file moves, or by moving that part, with the wording it had, when a file holds more than one topic. Remove what you moved from its old place, and remove the old file once it is empty. Do not write that knowledge a second time.
- **The project lacks it.** Write it from the project's files and the owner's answers. Ask the owner what neither says, and do not fill it in.

The documents:

- **`docs/product.md`.** The project's product knowledge: what it is, who uses it, its own terms, and its boundaries, as "Where knowledge lives" in [`balka/project-knowledge.md`](project-knowledge.md#where-knowledge-lives) says.
- **`docs/behavior.md` and `features/`.** The behavior contract and its scenarios, as [`balka/loop/design-stage.md`](loop/design-stage.md) defines them.
  - **Usable scenarios.** They stay in their files and their format, with whatever runs them, and remain the project's contract. Write `docs/behavior.md` with one heading for each existing feature, linking to its scenario file, and no clauses. A feature gets its clauses when a change next designs it.
  - **Scenarios that are not usable, or none.** Do not link them as the contract. On the owner's decision, bring them into the shape "Writing scenarios" in `balka/loop/design-stage.md` gives, or write the project's scenarios from scratch. The owner accepts the result as a design, as "Review and acceptance" there says.
- **`docs/deploy.md`.** The delivery procedure, as "The delivery procedure" in [`balka/loop/deploy-stage.md`](loop/deploy-stage.md#the-delivery-procedure) says. The project's documents also say where accepted work goes: a branch, a branch for each change, or pull requests. Where the project already says this, leave it where it is; otherwise ask the owner and write it here.
- **`docs/maintain.md`.** The maintenance procedure, as "The maintenance procedure" in [`balka/loop/maintain-stage.md`](loop/maintain-stage.md#the-maintenance-procedure) says.
- **`changes/todo.md`.** The work not yet ready for an intent.

Do not rewrite the project's existing change records or the links inside them, even links to documents you moved. The project's next change takes the next unused number, in `changes/`.

## 7. Rules that differ from the core

Where the project's existing documents say how its changes move, and that differs from the core, ask the owner about each difference: does the project keep the rule, or drop it? Decide neither yourself, and neither drop nor move the rule before the owner answers. A rule the project keeps stays in its own documents: root `AGENTS.md` if every task needs it, or the document in `docs/` for its topic. It then applies in the project in place of the core's.

## 8. Links

Update the links to each document you moved, and to the change records and the todo list if step 3 moved them, in the project's maintained documents and its code. Leave the change records as they are.

## 9. Report

Tell the owner:

- the version of the core the project received, or that it was in place;
- each of the project's documents you found in place and left as it was;
- what you moved, and where;
- what you wrote;
- what is left for the project to write, including each question the owner has not yet answered.

The temporary clone can then be deleted.

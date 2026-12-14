# Adopting Balka

A project adopts Balka by this one procedure. An agent follows it in the project's repository, for the project's owner. It needs only Git and the files of the two repositories: no plugin, marketplace, or installation.

Adoption gives the project the core, which [`balka/README.md`](README.md) describes, and sets up the documents the project writes itself. The terms are in [`balka/concepts.md`](concepts.md).

- **Running it again is safe.** Every step first checks what is in place, leaves it as it is, and does only what is missing.
- **The project's own way of landing changes.** In a project that already lands its changes by a process, such as pull requests, carry the adoption as one of the project's changes, by that process.
- **Nothing of Balka's own project.** The project receives the core and nothing else from Balka's repository. Copy none of Balka's own `docs/`, `features/`, change directories, or `balka/todo.md`, and none of their content.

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
- **The project's documents.** For each of `docs/product.md`, `docs/behavior.md`, `docs/deploy.md`, `docs/maintain.md`, and `balka/todo.md`: whether the project has nothing there, has what Balka keeps there, or has something else. Step 5 says what each holds.
- **Conflicts.** A conflict is a file or directory of the project at one of those paths, or at `features/`, that holds something other than what Balka keeps there, such as a `docs/behavior.md` that is not a behavior contract or a `features/` that holds something other than scenarios, or anything in `balka/` that is neither a numbered change directory, `balka/todo.md`, nor a file of the core. The project's root `AGENTS.md` and README, its existing scenarios, and its existing change records are not conflicts; steps 4 and 5 cover them.
- **Documents to reuse.** The documents the project already maintains that hold its product knowledge, how its changes are delivered, how it is watched after a delivery, or rules about how its changes move.
- **Scenarios.** Whether the project's existing scenarios are in a usable state: each is readable, they have one consistent shape, and each can be run or walked through as written.
- **Root `AGENTS.md`.** Whether it holds more than a short route: what the project is, how to find its documents, and the few rules every task needs.

Then report to the owner, before any file changes:

- what is already in place: the core and its version, and each of the project's documents at its standard path;
- what the project will receive: the core in `balka/`, at which version;
- which existing documents you will reuse, and where each, or each part, will go;
- which documents the project has to write itself, and what you will have to ask;
- each conflict, with what the file holds, and the question of what to do with it;
- when the scenarios are not usable or there are none, that they are not, why, and the question whether to bring them into the scenario shape or to write the project's scenarios from scratch.

The owner decides each conflict. While one is undecided, write nothing: do not overwrite, move, or rename the conflicting file, and do not start the steps below.

## 3. Take in the core

Copy everything in the clone's `balka/` except its numbered directories and its `todo.md` into the project's `balka/`, unchanged. For example, from the clone's root:

```sh
mkdir -p <project>/balka
find balka -mindepth 1 -maxdepth 1 ! -name '[0-9][0-9][0-9]-*' ! -name todo.md -exec cp -R {} <project>/balka/ \;
diff -r -x '[0-9][0-9][0-9]-*' -x todo.md balka <project>/balka
```

The comparison shows no difference when the project's core is Balka's. The project's own numbered directories and `balka/todo.md` stay untouched.

## 4. Root `AGENTS.md`

Root `AGENTS.md` stays the project's own, and short. Keep what the project wrote there, and add this passage, adapted to the project's wording:

```markdown
## Finding your way

- Run `tree docs` to see the project's maintained documents. [`docs/product.md`](docs/product.md) says what the project is and defines its terms. [`docs/behavior.md`](docs/behavior.md) and [`features/`](features/) are its contract: the behavior it promises.
- Any work on a change starts at [`balka/AGENTS.md`](balka/AGENTS.md), which leads to the guidance for each stage.
- The contract changes only in Design. Any other work that finds a clause or a scenario wrong reports it and leaves it as it is.
- A question is not permission to change files. Answer the question; change files only when asked.
```

Where the project has no root `AGENTS.md`, write one: what the project is in a line or two, then the passage.

Root `AGENTS.md` does not describe the stages, who accepts them, or how a stage ends; the core does. Where it holds more than a short route, such as a long section on one topic, propose to the owner which parts move to the document in `docs/` for their topic. Move a part only on the owner's decision, with the wording it had, and leave no second copy behind.

## 5. The project's documents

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
- **`balka/todo.md`.** The work not yet ready for an intent.

The project's existing change records stay where they are, with their numbers and their format. Do not rewrite them or the links inside them, even links to documents you moved. The project's next change takes the next unused number.

## 6. Rules that differ from the core

Where the project's existing documents say how its changes move, and that differs from the core, ask the owner about each difference: does the project keep the rule, or drop it? Decide neither yourself, and neither drop nor move the rule before the owner answers. A rule the project keeps stays in its own documents: root `AGENTS.md` if every task needs it, or the document in `docs/` for its topic. It then applies in the project in place of the core's.

## 7. Links

Update the links to each document you moved, in the project's maintained documents and its code. Leave the change records as they are.

## 8. Report

Tell the owner:

- the version of the core the project received, or that it was in place;
- each of the project's documents you found in place and left as it was;
- what you moved, and where;
- what you wrote;
- what is left for the project to write, including each question the owner has not yet answered.

The temporary clone can then be deleted.

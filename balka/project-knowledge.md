# Project knowledge

These rules cover how a Balka project keeps the knowledge its contributors and agents need: where it lives, how to write it, and how to keep it current through a change. They apply to any Balka project, and stage guidance links here instead of repeating them.

## Where knowledge lives

- [`README.md`](../README.md) is the front page. It says what the project is in a few lines and how to run and develop it, and it links into `docs/`. It keeps no second copy of what `docs/` says.
- Root [`AGENTS.md`](../AGENTS.md) is the route, and it is short. It says what the project is, how to find its documents, and where work on a change and the handling of data the owner hands over start, which is the core entry, [`balka/AGENTS.md`](AGENTS.md). It holds the few rules every task needs. Everything else is in the document for its topic, and root `AGENTS.md` copies none of it.
- `docs/` holds the project's maintained knowledge: its purpose, users, vocabulary, and boundaries, and the architecture, conventions, and procedures needed to work on it. Each fact has one home there. Material that is useful as it is, such as a price list, may be kept there whole; the document for its topic links to it and says when to use it. [`docs/product.md`](../docs/product.md) says what the project is and defines its terms, and [`docs/deploy.md`](../docs/deploy.md) and [`docs/maintain.md`](../docs/maintain.md) are its delivery and maintenance procedures.
- [`docs/behavior.md`](../docs/behavior.md) is the behavior contract: the project's accepted requirements as clauses, grouped by feature.
- [`features/`](../features/) holds the scenarios that cover those clauses, one file per feature. The clauses and the scenarios are the precise behavior the project promises.
- `tests/` holds unit tests and other automated tests, where the project has them.
- `tools/` holds the project's own tools: scripts that agents run, listed with Balka's tools from `balka/tools/` when the tree is printed.
- `changes/` holds one numbered directory per change with its intent, spec, and plan, and [`changes/todo.md`](../changes/todo.md), the list of work not yet ready for an intent. A change's directory is its record: it is not kept in sync as the project changes. Open it when working on that change or when asked. Its `input/` holds the data the owner gave for the change, as given.
- `inbox/` holds data the owner handed over that has no use yet, as given, with a list of it in `inbox/README.md`. It is not project knowledge. A project has one only once something goes into it, as [`balka/input-data.md`](input-data.md) says.
- `balka/` is the core: Balka's guidance, the same in every project, which [`balka/README.md`](README.md) describes. It comes from Balka and is replaced by an update; it is not edited in a project.

Root [`AGENTS.md`](../AGENTS.md) says how to start: which tools show the documents, and how to read a large one in part.

Shared operating rules have one authoritative home, the core, organized so an agent can load the rules for its task directly. A project's own choices and rules stay in its own documents: the few every task needs in root `AGENTS.md`, and the rest in the document in `docs/` for their topic. Where they differ from the core, they apply in that project.

## Writing it

- Give each fact one home and refer to it from elsewhere. Avoid duplicated facts, counts, and status summaries that need routine upkeep.
- Record what would surprise an experienced engineer new to the project: conventions, working commands, and lessons from past mistakes, in the document for the topic they inform. Leave out what the code, a build target, or common practice already says.
- When a build target or script defines the steps, name it and say when to use it, for example "run `make lint` before committing". Do not copy the commands it runs.
- Turn a procedure that agents repeat into a script or command in the repository, such as a tool in `tools/`, and name it in the guidance, so the next agent runs it instead of working it out again. Give it clear inputs and outputs so other tools and code can call it.
- When asked to update documentation, bring it in line with the project. Remove stale content and what has become obvious.
- Write what is true now. Describe built behavior as current. Keep old versions, commit hashes, extraction notes, and conversation history out unless they explain a current decision; Git and the records hold history.
- Never present an intent, spec, plan, or other record as working behavior, or cite one as evidence that something works.
- Refer to repository files by path: a Markdown link whose text is the path from the repository root and whose target is relative to the current file. Keep only links that help the reader understand or act, and omit provenance lines.
- Describe standard paths by what belongs in them, so the layout can grow.
- Use descriptive filenames: lowercase words separated by hyphens. Keep conventional names such as `README.md` and `AGENTS.md`, and the formats tools define.
- Assume the reader can search and follow links.
- Don't hard-wrap lines. Use no tables unless asked.

## Keeping it current

### Planning the change

In `plan.md`, list the documents whose facts the change affects. If none are affected, say why, for example that no document describes the behavior being changed.

### Building

Update each affected document in the same commit as the implementation. Before writing a changed claim, check it against its source: the code, the build target, the clause, or the scenario. Record departures from the plan in `plan.md`.

### Verifying

Reach the affected guidance by the route a future contributor would follow from root [`AGENTS.md`](../AGENTS.md), and check that each claim matches its source. A link that resolves is not a verified claim. Report a claim that contradicts its source as a finding. List each check you could not run as unverified, and do not state what it would have shown.

### When evidence contradicts a promise

If the implementation or an observation contradicts an accepted clause or scenario, report the discrepancy to the owner. Do not rewrite the clause or the scenario, and do not describe the contradicting behavior as intended in the documentation. A change to either returns to Design.

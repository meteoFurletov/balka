# Project knowledge

These rules cover how a Balka project keeps the knowledge its contributors and agents need: where it lives, how to write it, and how to keep it current through a change. They apply to any Balka project, and stage guidance links here instead of repeating them. The exact behavior is in the [Project knowledge](behavior.md#project-knowledge) and [Knowledge through a change](behavior.md#knowledge-through-a-change) clauses, and in [`features/project-knowledge.md`](../features/project-knowledge.md) and [`features/knowledge-through-a-change.md`](../features/knowledge-through-a-change.md).

## Where knowledge lives

- [`README.md`](../README.md) is the front page. It says what the project is in a few lines and how to run and develop it, and it links into `docs/`. It keeps no second copy of what `docs/` says.
- Root [`AGENTS.md`](../AGENTS.md) is the route. It says what the project is, which source to start from for each kind of work, and the rules for every task. It holds enough to start, points to its sources instead of copying them, and lets the agent load the guidance for its task once it understands the request.
- [`docs/`](.) holds the project's maintained knowledge: its purpose, users, vocabulary, and boundaries, and the architecture, conventions, and procedures needed to work on it. Each fact has one home there. [`docs/loop/`](loop/) holds the loop guidance: how a change moves through the stages.
- [`docs/behavior.md`](behavior.md) is the behavior contract: the project's accepted requirements as clauses, grouped by feature.
- [`features/`](../features/) holds the scenarios that cover those clauses, one file per feature. The clauses and the scenarios are the precise behavior the project promises.
- `tests/` holds unit tests and other automated tests, where the project has them.
- [`balka/`](../balka/) holds one directory per change with its intent, spec, and plan, and the list of work not yet ready for an intent. A change's directory is its record: it is not kept in sync as the project changes. Open it when working on that change or when asked.

Start by running `tree docs` to see the maintained documents, read the headings before choosing sections, and follow the links from [`AGENTS.md`](../AGENTS.md).

Shared operating rules have one authoritative home in Balka, organized so an agent can load the rules for its task directly. Project-specific choices stay in the project that adopts Balka. Propose broadly useful improvements to Balka.

## Writing it

- Give each fact one home and refer to it from elsewhere. Avoid duplicated facts, counts, and status summaries that need routine upkeep.
- Record what would surprise an experienced engineer new to the project: conventions, working commands, and lessons from past mistakes, in the document for the topic they inform. Leave out what the code, a build target, or common practice already says.
- When a build target or script defines the steps, name it and say when to use it, for example "run `make lint` before committing". Do not copy the commands it runs.
- Turn a procedure that agents repeat into a script or command in the repository, and name it in the guidance, so the next agent runs it instead of working it out again. Give it clear inputs and outputs so other tools and code can call it.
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

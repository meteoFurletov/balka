# Spec: Make project knowledge discoverable and keep it current

Author: Nikita Furletov. Date: 2026-12-04.

Problem and outcome are in [intent.md](intent.md). This spec adds the requirements, the scenarios that check them, and the design Build plans against.

## Requirements

- R1 — A reader starting at the repository root reaches the knowledge a task needs without reading every document. The README is the front page: what the project is in a few lines, how to run and develop it, and links into `docs/`. Root `AGENTS.md` maps each kind of work to the source to start from and does not copy those sources.
- R2 — `docs/` holds the project's maintained knowledge: purpose, users, vocabulary, boundaries, architecture, conventions, and procedures. Each fact has one home there; the README links to it and keeps no second copy.
- R3 — Conventions, working commands, and lessons from past mistakes are recorded in the document for the topic they inform. Guidance names an existing build target or script and says when to use it; it does not copy the steps. Procedures agents repeat become reusable scripts or commands in the repository.
- R4 — The change directories under `balka/` are records: they are not kept in sync as the project changes. An agent opens a change's records when working on that change or when asked to. Documentation describes built behavior as current; an intent, spec, plan, or other record is never presented as working behavior or cited as evidence that it works.
- R5 — Documentation explains the product and links to the accepted scenarios in `features/` for precise behavior. It does not restate them as a second contract.
- R6 — While planning a change, the agent lists in `plan.md` the documents whose facts the change affects, or states why none are affected.
- R7 — Build updates the affected documents in the same commit as the implementation, after checking each changed claim against its source.
- R8 — The verifier reaches affected guidance by the route a future contributor would follow from root `AGENTS.md`, and checks that each claim matches its source. A link that resolves is not a verified claim. Checks the verifier cannot run are reported as unverified.
- R9 — When evidence contradicts an accepted scenario, the agent reports the discrepancy to the owner. It does not rewrite the scenario or the guidance to match the code.
- R10 — Balka's own repository follows R1–R5.

## Scenarios

- [`features/project-knowledge.feature`](../../features/project-knowledge.feature) covers R1–R5 and R10: finding knowledge and telling current knowledge from records.
- [`features/knowledge-through-a-change.feature`](../../features/knowledge-through-a-change.feature) covers R6–R9: keeping knowledge current as a change moves through the loop.

Each scenario is tagged with the requirements it checks. Balka has no scenario runner, so there are no bindings: these files are a manual acceptance checklist, and they have not been run.

## Design

### Balka's documentation

Create `docs/` with two documents:

- `docs/product.md` — what Balka is for, who uses it, its boundaries, and its vocabulary: owner, change, intent, spec, scenario, binding, plan, stage, acceptance, record, and evidence (verified, delivered, observed). It describes only what Balka provides now. Work that is accepted but not built is pointed to as records under `balka/`, without a per-intent status list to keep up.
- `docs/project-knowledge.md` — the one authoritative statement of these rules for any Balka project. Stage guidance written later links to it instead of repeating it. It has three parts:
  - **Where knowledge lives:** the README as front page, root `AGENTS.md` as the route, `docs/` with descriptive filenames, accepted scenarios in `features/`, and records under `balka/` (R1, R2, R4).
  - **Writing it:** one home per fact, with references instead of copies. Record what an experienced engineer new to the project would not expect, and leave out what the code or a build target already says. Refer to repository documents by path. Write what is true now; history stays in Git and the records. Don't hard-wrap lines.
  - **Keeping it current:** what Plan, Build, and Test each do (R6–R9), including how to report unverified checks and contradictions.

An agent starts by running `tree docs` to see the maintained documents, reads headings before choosing sections, and follows links from the route.

### Entry points

Rewrite the README as Balka's front page: Balka in a few lines, how to start working with it (read `AGENTS.md`), and links to `docs/product.md` and `docs/project-knowledge.md`. Remove the per-intent paragraphs: they describe accepted intents as if they were built.

Rewrite root `AGENTS.md` as a short entry:

- What Balka is, in a sentence, with a link to `docs/product.md`.
- A "where to start" list that maps the kinds of work in this repository to their source: drafting or revising an intent, writing a spec, editing documentation, and checking what exists versus what is only planned.
- Rules that apply to every task: git is the history; questions are not permission to change files; the owner accepts only in chat and the acceptance is recorded in Git; scenarios and bindings are the contract; change directories under `balka/` are records, opened only when working on that change or when asked.

Rules about one topic move to that topic's document. The documentation-writing rules move into `docs/project-knowledge.md`. The intent-writing rules stay in `AGENTS.md` until Plan guidance exists, then move there.

`balka/capability-review.md` and `balka/todo.md` stay where they are. The review is a record. The todo list is current planning, linked from `AGENTS.md` for intent work.

## Out of scope

- Stage guidance for Plan through Maintain, packaging guidance for other projects, and adopting existing repositories. These are the process guidance, reusable guidance, and project adoption items in [todo.md](../todo.md).
- A layout or link checker, or any control that enforces these rules.
- Verification setup and change state.

## Verification

- Walk through every scenario against the changed files and record the result for each.
- Run agent exercises in the Balka repository with a fresh agent that has no prior conversation. Give it three tasks: "What does Balka's Deploy stage do today?", "What does owner mean in Balka?", and "Where do the rules for writing documentation live?". Check its route against R1, R2, R4, and R5, and record what it read and answered. Passing a manual walk-through does not stand in for these exercises.
- Run `git diff --check`.

## Open questions

None.

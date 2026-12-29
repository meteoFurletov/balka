# Balka in this project

This directory is the core: Balka's guidance for carrying a change through the loop, the same in every project. [`balka/README.md`](README.md) describes it.

The project's own change records are in `changes/`: one numbered directory per change, with its intent, spec, and plan as proposed and accepted and, in `input/`, the data the owner gave for it, and [`changes/todo.md`](../changes/todo.md), the work not yet ready for an intent. Records are not kept in sync with the project and are not evidence that anything works. Open a change's directory only when working on that change or when asked. `inbox/`, where the project has one, holds data the owner handed over that has no use yet; nothing in it is project knowledge.

The core comes from Balka and is replaced whole by an update, so do not edit it in a project. A project changes or extends the loop for itself in its own documents: the few rules every task needs in root [`AGENTS.md`](../AGENTS.md), and the rest in the document in `docs/` for their topic. Where the project's own documents differ from the core, they apply. A rule in the core is Balka's; a rule anywhere else is the project's.

Where the core names root `AGENTS.md`, `README.md`, `docs/product.md`, `docs/behavior.md`, `features/`, `docs/deploy.md`, `docs/maintain.md`, a numbered change directory under `changes/`, `changes/todo.md`, `inbox/`, or `tools/`, it means this project's own.

## Where to start

Read the source for your kind of work; you do not need to read every document.

- What a term means, such as owner, clause, or verified: [`balka/concepts.md`](concepts.md). The project's own terms are in [`docs/product.md`](../docs/product.md).
- Editing documentation, including root `AGENTS.md` and the README: [`balka/project-knowledge.md`](project-knowledge.md). Its writing rules apply to intents and specs too.
- Designing or building anything: [`balka/piecemeal-growth.md`](piecemeal-growth.md).
- Carrying a change through any stage of the loop, moving between stages, and accepting them: [`balka/loop/AGENTS.md`](loop/AGENTS.md).
- Drafting or revising an intent: [`balka/loop/plan-stage.md`](loop/plan-stage.md), and [`changes/todo.md`](../changes/todo.md).
- Designing a change, including its spec: [`balka/loop/design-stage.md`](loop/design-stage.md), then that change's own `intent.md`, [`docs/product.md`](../docs/product.md), [`docs/behavior.md`](../docs/behavior.md), and [`features/`](../features/).
- Planning the implementation of a change, or building it: [`balka/loop/build-stage.md`](loop/build-stage.md), then the change's intent, spec, and plan, its clauses in [`docs/behavior.md`](../docs/behavior.md) and scenarios in [`features/`](../features/), and "Keeping it current" in [`balka/project-knowledge.md`](project-knowledge.md#keeping-it-current).
- Verifying a change: [`balka/loop/test-stage.md`](loop/test-stage.md), then the same documents as for building it.
- Delivering a change: [`balka/loop/deploy-stage.md`](loop/deploy-stage.md), then the project's delivery procedure in [`docs/deploy.md`](../docs/deploy.md).
- Observing a delivered change, or investigating an observation or a report: [`balka/loop/maintain-stage.md`](loop/maintain-stage.md), then the project's maintenance procedure in [`docs/maintain.md`](../docs/maintain.md).
- Handling data the owner hands over, or using something from `inbox/`: [`balka/input-data.md`](input-data.md).
- Reflecting on a complete change: [`balka/loop/reflection.md`](loop/reflection.md).
- Which Balka the project has, or taking a newer one: [`balka/update.md`](update.md).
- Adopting Balka in a project, or finishing an adoption: [`balka/adopt.md`](adopt.md).

## Rules for work on a change

- Git is the history. Edit files in place; never delete, recreate, or rename a file to bypass a rule or control.
- Each stage's owner accepts it only by an explicit decision in chat, and the agent records the decision in Git. Deploy and Maintain are the agent's work and are not accepted. Only an intent can also be rejected, the same way. The intent's owner accepts a change's reflection, which is not a stage, the same way, and the person who hands over input data accepts what was done with it the same way. [`balka/loop/AGENTS.md`](loop/AGENTS.md) says who owns each stage and how acceptance is recorded. Explicit acceptance authorizes committing the accepted changes and pushing them where the project's documents say accepted work goes, without another confirmation. Answers to open questions do not by themselves accept anything.
- The accepted clauses in [`docs/behavior.md`](../docs/behavior.md) and the scenarios in [`features/`](../features/) are the contract agreed in Design. Build changes only the implementation to satisfy it. Any change to a clause or a scenario, however small, returns to Design and its owner; Build's only edit to a scenario file is removing an expected-to-fail marker. Unit tests belong to the implementation and may change with it; they are not part of the contract. Distinguish executed scenarios from manual acceptance review when no runner exists.
- Keep each change to the smallest version that meets the present need, as [`balka/piecemeal-growth.md`](piecemeal-growth.md) says. When the owner adds scope, say that it is a separate change and propose an item in [`changes/todo.md`](../changes/todo.md) instead of folding it in.
- Keep messages to the owner short: what changed, the decisions only the owner can make, and the question. Agree on a term before acting on it, and ask one short question when the owner's words are ambiguous.
- When a stage has open questions, whether in an intent, a spec, a plan, or verification, ask the owner in chat; do not leave them only in the document. A draft intent that Maintain writes is the exception: its open questions wait in the draft for the person who triages findings, as [`balka/loop/maintain-stage.md`](loop/maintain-stage.md#writing-a-finding) says.
- Apply the owner's explicit corrections consistently. When a correction establishes a reusable project preference, record it in the project's own documents during the same chat: root `AGENTS.md` if every task needs it, or the document in `docs/` for its topic. Record the general rule, not the conversation; keep task-specific edits in their own documents. Lessons and preferences go into the repository, never into an agent's private memory or into the core, so every agent reads the same rules.

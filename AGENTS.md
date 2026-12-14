# Balka

Balka defines a development process, project knowledge, change state, and operations for AI agents, independent of their app, model, or harness. What it provides today, its concepts, and its boundaries are in [`docs/product.md`](docs/product.md).

At the start, run `tree docs` to see the maintained documents; if `tree` is not installed, list [`docs/`](docs/) recursively another way. Once you understand the request, read the source for that kind of work; you do not need to read every document.

## Where to start

- Any work on the loop or one of its stages: first read that stage in [`docs/ai-native-sdlc-playbook.md`](docs/ai-native-sdlc-playbook.md), Anthropic's playbook that Balka's loop follows.
- What Balka provides now, what a term means, or whether something is built or only planned: [`docs/product.md`](docs/product.md).
- Editing documentation, including this file and the README: [`docs/project-knowledge.md`](docs/project-knowledge.md). Its writing rules apply to intents and specs too.
- Designing or building anything: [`docs/piecemeal-growth.md`](docs/piecemeal-growth.md).
- Drafting or revising an intent: [`docs/loop/plan-stage.md`](docs/loop/plan-stage.md), and [`balka/todo.md`](balka/todo.md).
- Designing a change, including its spec: [`docs/loop/design-stage.md`](docs/loop/design-stage.md), and that change's own `intent.md`.
- Carrying a change through any stage of the loop, moving between stages, and accepting them: [`docs/loop/AGENTS.md`](docs/loop/AGENTS.md).
- Planning the implementation of a change, or building it: [`docs/loop/build-stage.md`](docs/loop/build-stage.md), then the change's intent, spec, and plan, its clauses in [`docs/behavior.md`](docs/behavior.md) and scenarios in [`features/`](features/), and "Keeping it current" in [`docs/project-knowledge.md`](docs/project-knowledge.md#keeping-it-current).
- Verifying a change: [`docs/loop/test-stage.md`](docs/loop/test-stage.md), then the change's intent, spec, and plan, its clauses in [`docs/behavior.md`](docs/behavior.md) and scenarios in [`features/`](features/), and "Keeping it current" in [`docs/project-knowledge.md`](docs/project-knowledge.md#keeping-it-current).
- Delivering a change: [`docs/loop/deploy-stage.md`](docs/loop/deploy-stage.md), then Balka's delivery procedure in [`docs/deploy.md`](docs/deploy.md).
- Observing a delivered change, or investigating an observation or a report that Balka's guidance failed in use: [`docs/loop/maintain-stage.md`](docs/loop/maintain-stage.md), then Balka's maintenance procedure in [`docs/maintain.md`](docs/maintain.md).

## Every task

- Define what Balka provides and what agents need to do. Keep the process, knowledge, operations, and controls independent of the app, model, or harness; do not introduce client-specific support lists or rules.
- Repository files must be enough for agents to understand and follow Balka. Work that agents repeat belongs in reusable scripts and commands in the repository, as [`docs/project-knowledge.md`](docs/project-knowledge.md#writing-it) describes.
- Questions are not permission to change files. Answer the question; change files only when asked.
- The change directories under [`balka/`](balka/) are records. They are not kept in sync as the project changes; open one only when working on that change or when asked. Current knowledge is in [`docs/`](docs/), and a record is never evidence that something works.
- Git is the history. Edit files in place; never delete, recreate, or rename a file to bypass a rule or control.
- Each stage's owner accepts it only by an explicit decision in chat, and the agent records the decision in Git. Deploy and Maintain are the agent's work and are not accepted. Only an intent can also be rejected, the same way. [`docs/loop/AGENTS.md`](docs/loop/AGENTS.md) says who owns each stage and how acceptance is recorded. Explicit acceptance authorizes committing and pushing the accepted changes to the current working branch without another confirmation. Answers to open questions do not by themselves accept anything.
- The accepted clauses in [`docs/behavior.md`](docs/behavior.md) and the scenarios in [`features/`](features/) are the contract agreed in Design. Build changes only the implementation to satisfy it. Any change to a clause or a scenario, however small, returns to Design and its owner; Build's only edit to a scenario file is removing an expected-to-fail marker. Unit tests belong to the implementation and may change with it; they are not part of the contract. Distinguish executed scenarios from manual acceptance review when no runner exists.
- Keep each change to the smallest version that meets the present need, as [`docs/piecemeal-growth.md`](docs/piecemeal-growth.md) says. When the owner adds scope, say that it is a separate change and propose an item in [`balka/todo.md`](balka/todo.md) instead of folding it in.
- Keep messages to the owner short: what changed, the decisions only the owner can make, and the question. Agree on a term before acting on it, and ask one short question when the owner's words are ambiguous.
- When a stage has open questions, whether in an intent, a spec, a plan, or verification, ask the owner in chat; do not leave them only in the document. A draft intent that Maintain writes is the exception: its open questions wait in the draft for the person who triages findings, as [`docs/loop/maintain-stage.md`](docs/loop/maintain-stage.md#writing-a-finding) says.
- Apply the owner's explicit corrections consistently. When a correction establishes a reusable project preference, update the rule's home in place during the same chat: this file, or the document in [`docs/`](docs/) for its topic. Record the general rule, not the conversation; keep task-specific edits in their own documents. Lessons and preferences go into the repository, never into an agent's private memory, so every agent reads the same rules.

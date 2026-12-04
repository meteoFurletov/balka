# Balka

Balka defines a development process, project knowledge, change state, and operations for AI agents, independent of their app, model, or harness. What it provides today, its concepts, and its boundaries are in [`docs/product.md`](docs/product.md).

At the start, list the files in [`docs/`](docs/) with whatever your harness provides. Once you understand the request, read the source for that kind of work; you do not need to read every document.

## Where to start

- What Balka provides now, what a term means, or whether something is built or only planned: [`docs/product.md`](docs/product.md).
- Editing documentation, including this file and the README: [`docs/project-knowledge.md`](docs/project-knowledge.md). Its writing rules apply to intents and specs too.
- Designing or building anything: [`docs/piecemeal-growth.md`](docs/piecemeal-growth.md).
- Drafting or revising an intent: "Intent work" below, and [`balka/todo.md`](balka/todo.md).
- Writing or revising a spec: that change's own `intent.md`, and the contract rule below.
- Planning, building, or verifying a change: the change's intent, spec, and plan, its scenarios in [`features/`](features/), and "Keeping it current" in [`docs/project-knowledge.md`](docs/project-knowledge.md#keeping-it-current).

## Every task

- Define what Balka provides and what agents need to do. Keep the process, knowledge, operations, and controls independent of the app, model, or harness; do not introduce client-specific support lists or rules.
- Repository files must be enough for agents to understand and follow Balka. Tools in the repository may simplify context access and execution.
- Questions are not permission to change files. Answer the question; change files only when asked.
- The change directories under [`balka/`](balka/) are records. They are not kept in sync as the project changes; open one only when working on that change or when asked. Current knowledge is in [`docs/`](docs/), and a record is never evidence that something works.
- Git is the history. Edit files in place; never delete, recreate, or rename a file to bypass a rule or control.
- The owner accepts or rejects only by an explicit decision in chat, and the agent records the decision in Git. Explicit acceptance authorizes committing and pushing the accepted changes to the current working branch without another confirmation. Answers to open questions do not by themselves accept anything.
- BDD acceptance scenarios, their expected-result assertions, and their bindings form the contract agreed in Design. Build changes only the implementation to satisfy that contract. Any change to scenarios or bindings, including glue fixes that keep every expected result, returns to the owner and Design. Unit tests belong to the implementation and may change with it; they are not part of the contract. Whoever proposes a scenario says what behavior it would freeze and how it would couple to the implementation. Distinguish executed scenarios from manual acceptance review when no runner exists.
- Until Balka's stage guidance is built, the next stage may continue in the same chat, and accepted intents may be revised in place when later work shows they need it; the owner accepts each revision explicitly. Once the stage guidance exists, each stage runs in its own chat as [`balka/011-ai-sdlc-stage-handoff/intent.md`](balka/011-ai-sdlc-stage-handoff/intent.md) defines.
- Apply the owner's explicit corrections consistently. When a correction establishes a reusable project preference, update the rule's home in place during the same chat: this file, or the document in [`docs/`](docs/) for its topic. Record the general rule, not the conversation; keep task-specific edits in their own documents.

## Intent work

Until Plan guidance exists, these rules govern intents.

- Keep each change's intent in its own directory under [`balka/`](balka/). Include `ai-sdlc-<stage>` in the names of AI SDLC stage directories so their place in the loop is clear.
- When defining the AI SDLC loop and its stages, follow the [AI-native SDLC playbook](https://claude.com/resources/articles/the-ai-native-sdlc-playbook), adapting its guidance to Balka's harness independence. Preserve the responsibilities of every play in a stage; do not narrow a stage to a single play or substitute a project-specific example for its scope. Keep additional methods and integrations for separate work the owner requests; do not introduce them into these intents or their open questions.
- Follow the playbook's intent example: Problem, Proposed outcome, Affected users and systems, Constraints, and Open questions. Name the developer as the author, not the drafting agent, and include the date. Do not require a Core idea section or add other sections or metadata unless requested.
- An intent that defines how intents are written must itself follow those requirements.
- Keep work that is not ready for an intent in [`balka/todo.md`](balka/todo.md). Check the list when drafting intents, and link deferred work from the relevant intent to make its scope clear. Remove a todo item once its work has an intent; do not keep a second tracking entry for that work.
- Prioritize the core loop stages first, then project knowledge, reusable guidance, controls, and parallel work, in that order, followed by other supporting work.
- Ask the owner the open questions recorded in an intent; do not leave them only in the document.

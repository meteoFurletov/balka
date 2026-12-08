# Balka

Balka is a development process for AI agents that works the same whatever app, model, or harness runs them. It gives a project one route into its knowledge, rules for carrying a change from an idea to accepted and verified work, and records of what was proposed and decided. Its loop follows Anthropic's [AI-native SDLC playbook](https://claude.com/resources/articles/the-ai-native-sdlc-playbook).

Project owners use Balka to decide what to build and to accept each step. Contributors and agents use it to carry changes through the loop and to keep the project's knowledge current. Balka's first project is its own repository.

## Concepts

- An **owner** is the person who accepts or rejects a stage of a change. The intent names its owner, the person who requested the change; its author writes it. The intent's owner accepts the intent and the change as a whole. Each stage has one owner: the intent's owner, unless they name someone else.
- A **change** is one piece of work moving through the loop. It has its own numbered directory under [`balka/`](../balka/).
- An **intent** (`intent.md`) states the problem, the proposed outcome, the affected users and systems, the constraints, and the open questions, in the owner's terms.
- A **spec** (`spec.md`) states the requirements, the scenarios that check them, and the design that Build plans against.
- A **scenario** is a Gherkin example in [`features/`](../features/) that states one behavior with concrete values. Accepted scenarios are the precise behavior the project promises.
- A **binding** is the step code that runs a scenario against the implementation. Balka has no scenario runner, so it has no bindings, and its scenarios are a manual acceptance checklist.
- A **plan** (`plan.md`) states how Build implements an accepted spec: the files that change, the order of work, risks, verification, and later the departures from the plan.
- A **stage** is one step of the loop: Plan, Design, Build, Test, Deploy, or Maintain. [`docs/loop/AGENTS.md`](loop/AGENTS.md) describes how a change moves between them.
- **Acceptance** is the stage owner's explicit decision in chat, recorded in Git as a commit authored by that owner. Drafts, silence, and answers to individual questions are not acceptance.
- A **record** is a document that shows what was proposed or decided at the time, such as a change's intent, spec, or plan. Records are not kept in sync with the project.
- **Evidence** shows that a claim holds. A change is **verified** when an independent check of its revision passes, **delivered** when that revision reaches its target, and **observed** when it is seen working in use. Each establishes only itself. An accepted intent or any other record is a proposal, not evidence.

## Current scope

Balka provides:

- an entry route: [`AGENTS.md`](../AGENTS.md) at the repository root, which maps each kind of work to its source;
- the rules every task follows, in [`AGENTS.md`](../AGENTS.md);
- how a change moves through the loop and who accepts each stage, in [`docs/loop/AGENTS.md`](loop/AGENTS.md);
- how Plan captures a change's intent and its owner accepts it, including the intent template, in [`docs/loop/plan-stage.md`](loop/plan-stage.md);
- how project knowledge is found, written, and kept current, in [`docs/project-knowledge.md`](project-knowledge.md);
- how to design for present needs, in [`docs/piecemeal-growth.md`](piecemeal-growth.md);
- change records under [`balka/`](../balka/), and the work not yet ready for an intent in [`balka/todo.md`](../balka/todo.md).

Plan's guidance is in [`docs/loop/plan-stage.md`](loop/plan-stage.md); the other stages' own guidance is not built yet. The accepted intents in the `balka/` directories named `ai-sdlc-<stage>` record what each stage is meant to do; they do not describe what Balka does today. Until a stage has its own document, agents follow [`docs/loop/AGENTS.md`](loop/AGENTS.md) and root [`AGENTS.md`](../AGENTS.md).

Balka is not an app, model, or harness, and it keeps no client-specific support lists or rules. Project facts belong to the project that adopts Balka. Balka has no scenario runner and no checks or controls that enforce its rules; an instruction in a document is not an enforced control.

## Contract and documentation

The accepted scenarios in [`features/`](../features/) are the contract. Documentation explains the product and links to the scenarios for exact behavior; it is not a second contract. Differences between the scenarios, the documentation, and the implementation go to the owner for a decision. Nobody silently changes one to match another. [`docs/project-knowledge.md`](project-knowledge.md) says how to report them.

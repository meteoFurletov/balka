# Balka

Balka is a development process for AI agents that works the same whatever app, model, or harness runs them. It gives a project one route into its knowledge, rules for carrying a change from an idea to accepted and verified work, and records of what was proposed and decided. Its loop follows Anthropic's [AI-native SDLC playbook](https://claude.com/resources/articles/the-ai-native-sdlc-playbook).

Project owners use Balka to decide what to build and to accept each step. Contributors and agents use it to carry changes through the loop and to keep the project's knowledge current. Balka's first project is its own repository.

## Concepts

Balka's terms, such as owner, change, clause, scenario, and core, are defined in [`balka/concepts.md`](../balka/concepts.md), which every project receives. A term every project uses goes there, not here: when a change to Balka in Design adds or renames one, define it in `balka/concepts.md` before a clause uses it.

## Current scope

Balka provides the core, the directory [`balka/`](../balka/), which [`balka/README.md`](../balka/README.md) describes. In it:

- the core entry, [`balka/AGENTS.md`](../balka/AGENTS.md), which maps each kind of work on a change, and the handling of data the owner hands over, to its guidance and holds the rules for work on a change;
- the concepts, in [`balka/concepts.md`](../balka/concepts.md);
- how a change moves through the loop and who accepts each stage, in [`balka/loop/AGENTS.md`](../balka/loop/AGENTS.md);
- how Plan captures a change's intent and its owner accepts it, including the intent template, in [`balka/loop/plan-stage.md`](../balka/loop/plan-stage.md);
- how Design agrees on the vocabulary, the clauses, and the scenarios, including the spec template, in [`balka/loop/design-stage.md`](../balka/loop/design-stage.md);
- how Build agrees on a plan and makes the change against the accepted contract, including the plan template, in [`balka/loop/build-stage.md`](../balka/loop/build-stage.md);
- how Test runs inside Build, with Build checking its work as it goes and a verifier checking it in a fresh context before the owner sees it, in [`balka/loop/test-stage.md`](../balka/loop/test-stage.md);
- the verifier's definition, which Build gives to every verifier it starts, in [`balka/loop/verifier.md`](../balka/loop/verifier.md);
- how Deploy delivers the verified change, checks and records the delivery, and stops where a person must authorize the release, in [`balka/loop/deploy-stage.md`](../balka/loop/deploy-stage.md);
- how Maintain observes a delivered change, investigates what is not as expected, and returns each finding to Plan as a draft intent, in [`balka/loop/maintain-stage.md`](../balka/loop/maintain-stage.md);
- how the owner and the agent reflect, once a change is complete, on how they worked together, and where the lessons go, in [`balka/loop/reflection.md`](../balka/loop/reflection.md);
- how an agent handles data the owner hands over, outside the loop and with one acceptance, in [`balka/input-data.md`](../balka/input-data.md);
- how project knowledge is found, written, and kept current, in [`balka/project-knowledge.md`](../balka/project-knowledge.md);
- how to design for present needs, in [`balka/piecemeal-growth.md`](../balka/piecemeal-growth.md);
- how a project adopts Balka, in [`balka/adopt.md`](../balka/adopt.md);
- how a project tells which version of the core it has and takes a newer one, in [`balka/update.md`](../balka/update.md);
- the tools every project has, in [`balka/tools/`](../balka/tools/): `tree.py`, which prints a folder as a tree with the size of each large Markdown file and the tools to run, and `outline.py`, which prints a Markdown file's headings with their line ranges;
- the core's version, in [`balka/VERSION`](../balka/VERSION), and what each version changes for a project, in [`balka/release-notes.md`](../balka/release-notes.md).

Balka's repository is also Balka's first project and uses the core as any project does. Its own documents are:

- the entry route, root [`AGENTS.md`](../AGENTS.md);
- its behavior contract in [`docs/behavior.md`](behavior.md), with its scenarios in [`features/`](../features/);
- its delivery procedure, in [`docs/deploy.md`](deploy.md), which also says how a version of the core is released to projects;
- its maintenance procedure, in [`docs/maintain.md`](maintain.md);
- a copy of the playbook the loop follows, in [`docs/ai-native-sdlc-playbook.md`](ai-native-sdlc-playbook.md);
- change records in the numbered directories under [`changes/`](../changes/), and the work not yet ready for an intent in [`changes/todo.md`](../changes/todo.md).

Balka is not an app, model, or harness, and it keeps no client-specific support lists or rules. Project facts belong to the project that adopts Balka. Balka has no scenario runner, so its own scenarios are Markdown checklists, walked through by hand. It has no checks or controls that enforce its rules: an instruction in a document is not an enforced control, and what adoption and update promise is instruction too.

## Contract and documentation

The accepted clauses in [`docs/behavior.md`](behavior.md) and the scenarios in [`features/`](../features/) are the contract. Documentation explains the product and links to the clauses and the scenarios for exact behavior; it is not a second contract. Differences between the clauses, the scenarios, the documentation, and the implementation go to the owner for a decision. Nobody silently changes one to match another. [`balka/project-knowledge.md`](../balka/project-knowledge.md) says how to report them.

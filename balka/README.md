# Balka

Balka is a development process for AI agents that works the same whatever app, model, or harness runs them. It gives a project one route into its knowledge, rules for carrying a change from an idea to accepted and verified work, and records of what was proposed and decided. Its loop follows Anthropic's AI-native SDLC playbook: Plan, Design, Build, Test, Deploy, and Maintain.

This directory is the core: what every project receives from Balka. Everything in it is Balka's.

## The core

The core is the same in every project. It comes from Balka's repository, is replaced whole by an update, and is not edited in a project.

- [`balka/README.md`](README.md): this document.
- [`balka/AGENTS.md`](AGENTS.md): the core entry. It maps each kind of work on a change, and the handling of data the owner hands over, to its guidance and holds the rules for work on a change.
- [`balka/concepts.md`](concepts.md): the terms Balka uses in every project.
- [`balka/loop/`](loop/): the loop guidance. `AGENTS.md` says how a change moves between the stages and who accepts each; one document for each stage says how it runs; `reflection.md` says how the owner and the agent look back on a complete change; and `verifier.md` is the task Build gives to every verifier.
- [`balka/input-data.md`](input-data.md): what an agent does with data the owner hands over, outside the loop.
- [`balka/project-knowledge.md`](project-knowledge.md): where a project's knowledge lives, how to write it, and how to keep it current through a change.
- [`balka/piecemeal-growth.md`](piecemeal-growth.md): designing for present needs.
- [`balka/adopt.md`](adopt.md): how a project adopts Balka.
- [`balka/update.md`](update.md): how a project tells which version of the core it has and takes a newer one.
- [`balka/tools/`](tools/): the tools every project has. `tree.py` prints a folder as a tree, with the size of each large Markdown file and the tools to run, and `outline.py` prints a Markdown file's headings with their line ranges. They need Python 3 and nothing else.
- [`balka/VERSION`](VERSION): the version of the core.
- [`balka/release-notes.md`](release-notes.md): what each version changes for a project, and what a project has to do when it takes it.

A project needs nothing else from Balka's repository.

## What is the project's own

Nothing of the project's own is in this directory.

- Its change records, in `changes/`: one numbered directory per change, such as `013-import-orders/`, with its intent, spec, and plan, and the data the owner gave for it in `input/`.
- [`changes/todo.md`](../changes/todo.md): the work not yet ready for an intent.
- Root [`AGENTS.md`](../AGENTS.md) and [`README.md`](../README.md); the project's product knowledge in [`docs/product.md`](../docs/product.md); its behavior contract in [`docs/behavior.md`](../docs/behavior.md), with its scenarios in [`features/`](../features/); and its delivery and maintenance procedures in [`docs/deploy.md`](../docs/deploy.md) and [`docs/maintain.md`](../docs/maintain.md).
- Data the owner handed over that has no use yet, in `inbox/`, once there is any.
- Its own tools, in `tools/`, which the tree lists next to the core's.

A project's own rules, including ones that change the loop for it, are in those documents and never in the core. An update leaves them alone.

## Where to start

- Work on a change, or data the owner hands over: [`balka/AGENTS.md`](AGENTS.md).
- Adopting Balka in a project: [`balka/adopt.md`](adopt.md).
- Which Balka a project has, or taking a newer one: [`balka/update.md`](update.md).

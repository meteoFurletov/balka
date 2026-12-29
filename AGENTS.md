# Balka

Balka defines a development process, project knowledge, change state, and operations for AI agents, independent of their app, model, or harness. This repository is where Balka is developed, and it is also Balka's first project: it uses Balka the way any project does.

## Finding your way

- Run `python3 balka/tools/tree.py docs` before other work, to see the maintained documents and the tools you can run. When the tree shows a Markdown file with its size, run `python3 balka/tools/outline.py <file>` before reading it, and read only the sections your task needs, by their lines. [`docs/product.md`](docs/product.md) says what Balka provides now and whether something is built or only planned. [`docs/behavior.md`](docs/behavior.md) and [`features/`](features/) are the contract: the behavior Balka promises.
- Any work on a change, and any data the owner hands you to put into the repository, starts at [`balka/AGENTS.md`](balka/AGENTS.md), which leads to the guidance for it and holds the rules for work on a change.
- [`balka/`](balka/) is the core, the part of Balka every project receives, and this repository is its source. A change to the core is a change to Balka like any other, and [`docs/deploy.md`](docs/deploy.md) says what it does to the version.
- Balka's own change records are in [`changes/`](changes/).
- Before any work on the loop or one of its stages, read that stage in [`docs/ai-native-sdlc-playbook.md`](docs/ai-native-sdlc-playbook.md), Anthropic's playbook that Balka's loop follows.

## Every task

- The contract changes only in Design. Any other work that finds a clause or a scenario wrong reports it and leaves it as it is.
- A question is not permission to change files. Answer the question; change files only when asked.
- Keep Balka independent of the app, model, or harness: define what Balka provides and what agents need to do, and introduce no client-specific support lists or rules. The repository's files must be enough for agents to understand and follow Balka.

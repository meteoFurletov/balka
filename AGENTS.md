# Balka

Balka defines a development process, project knowledge, change state, and operations for AI agents, independent of their app, model, or harness. This repository is where Balka is developed, and it is also Balka's first project: it uses Balka the way any project does.

## Finding your way

- Run `tree docs` to see the maintained documents; if `tree` is not installed, list [`docs/`](docs/) recursively another way. [`docs/product.md`](docs/product.md) says what Balka provides now and whether something is built or only planned. [`docs/behavior.md`](docs/behavior.md) and [`features/`](features/) are the contract: the behavior Balka promises.
- Any work on a change starts at [`balka/AGENTS.md`](balka/AGENTS.md), which leads to the guidance for each stage and holds the rules for that work.
- [`balka/`](balka/) is the core, the part of Balka every project receives, and this repository is its source. A change to the core is a change to Balka like any other, and [`docs/deploy.md`](docs/deploy.md) says what it does to the version.
- Balka's own change records are in [`changes/`](changes/).
- Before any work on the loop or one of its stages, read that stage in [`docs/ai-native-sdlc-playbook.md`](docs/ai-native-sdlc-playbook.md), Anthropic's playbook that Balka's loop follows.

## Every task

- The contract changes only in Design. Any other work that finds a clause or a scenario wrong reports it and leaves it as it is.
- A question is not permission to change files. Answer the question; change files only when asked.
- Keep Balka independent of the app, model, or harness: define what Balka provides and what agents need to do, and introduce no client-specific support lists or rules. The repository's files must be enough for agents to understand and follow Balka.

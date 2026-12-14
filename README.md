# Balka

Balka is a harness-independent development process for AI agents, based on Anthropic's [AI-native SDLC playbook](https://claude.com/resources/articles/the-ai-native-sdlc-playbook). A project takes in Balka's core, a directory of guidance that is the same in every project, and writes its own knowledge, contract, and procedures next to it.

- [`balka/README.md`](balka/README.md): the core, which every project receives, and what stays the project's own.
- [`balka/adopt.md`](balka/adopt.md): how a project adopts Balka.
- [`docs/product.md`](docs/product.md): what Balka provides today and its boundaries.
- [`docs/behavior.md`](docs/behavior.md): the behavior contract, Balka's accepted requirements as clauses.
- [`docs/deploy.md`](docs/deploy.md): how Balka's changes are delivered and its versions released.
- [`docs/maintain.md`](docs/maintain.md): how Balka is maintained.

## Development

Balka is Markdown; there is nothing to install or run. Start from [`AGENTS.md`](AGENTS.md). Run `git diff --check` before committing.

Balka is licensed under the terms in [`LICENSE`](LICENSE).

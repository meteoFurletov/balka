# Balka

Balka is a harness-independent development process for AI agents, based on Anthropic's [AI-native SDLC playbook](https://claude.com/resources/articles/the-ai-native-sdlc-playbook). A copy is in [`docs/ai-native-sdlc-playbook.md`](docs/ai-native-sdlc-playbook.md), so it sits next to the process built on it.

- [`docs/product.md`](docs/product.md): what Balka provides today, its concepts, and its boundaries.
- [`docs/project-knowledge.md`](docs/project-knowledge.md): how project knowledge is found, written, and kept current.
- [`docs/piecemeal-growth.md`](docs/piecemeal-growth.md): designing for present needs.
- [`docs/behavior.md`](docs/behavior.md): the behavior contract, Balka's accepted requirements as clauses.
- [`docs/loop/AGENTS.md`](docs/loop/AGENTS.md): how a change moves through the loop and who accepts each stage.
- [`docs/deploy.md`](docs/deploy.md): how Balka's changes are delivered.
- [`docs/maintain.md`](docs/maintain.md): how Balka is maintained.

## Development

Balka is Markdown; there is nothing to install or run. Start from [`AGENTS.md`](AGENTS.md), which routes each kind of work to its source. Run `git diff --check` before committing.

Balka is licensed under the terms in [`LICENSE`](LICENSE).

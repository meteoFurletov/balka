# Balka

Balka is a development process for AI agents, written as Markdown that any agent can follow, whatever app, model, or harness runs it. It follows Anthropic's [AI-native SDLC playbook](https://claude.com/resources/articles/the-ai-native-sdlc-playbook): a change moves from an idea to delivered work through six stages, several agents share the work, and a person accepts each step that needs a decision.

## Why

Agents write code quickly, but a chat ends and takes its context with it. The next agent does not know what was asked, what was decided, or what was checked, and the agent that built something is a poor judge of whether it works. Balka keeps that state in the repository instead of in a conversation:

- each change has a written intent, spec, and plan, so any agent can pick it up;
- the project's promises are written down as a behavior contract with scenarios, so "done" means something checkable;
- a person accepts each step in chat, and the acceptance is a commit, so Git shows who decided what.

## How a change moves

![The traditional line of Plan, Design, Build, Test, Deploy, and Maintain, beside the AI-native loop where the same six stages circle around the agent, with humans above the loop instigating, directing, and governing.](docs/images/ai-native-sdlc-loop.webp)

*The line and the loop, from Anthropic's [AI-native SDLC playbook](https://claude.com/resources/articles/the-ai-native-sdlc-playbook). Balka is a way to run the loop on the right.*

In Balka:

- **A new agent for each stage.** After a stage is accepted, the next one starts in a new chat or agent run. It reads the accepted files from the repository, not the previous conversation, so the repository is the handoff.
- **People decide, agents do the work.** The owner accepts Plan, Design, and Build, which is accepted twice: the plan before any code, and the built change after it. Deploy and Maintain are the agents' own work, and a release waits for a person's authorization.
- **Independent checking.** When Build thinks it is done, it starts a verifier in a fresh context that gets only its task and the change's directory. The verifier reports what does not match the plan and fixes nothing; Build fixes it and starts a new verifier, until nothing is open.
- **The loop closes.** What Maintain finds wrong after a delivery goes back to Plan as a draft intent.

The full rules are in [`balka/loop/AGENTS.md`](balka/loop/AGENTS.md), and the terms in [`balka/concepts.md`](balka/concepts.md). Balka is instructions, not enforcement: nothing yet checks that an agent follows them, as [`docs/product.md`](docs/product.md) says.

## What is in this repository

This repository develops Balka, and it is also Balka's first project: every change to Balka goes through the loop, and its `Accept intent`, `Accept design`, `Accept plan`, `Accept build`, and `Deliver` commits are in the Git history.

- [`balka/`](balka/): the core, the guidance every project receives. [`balka/README.md`](balka/README.md) describes it.
- [`docs/product.md`](docs/product.md): what Balka provides today and its boundaries.
- [`docs/behavior.md`](docs/behavior.md) and [`features/`](features/): the behavior contract, Balka's accepted requirements as clauses, with the scenarios that check them.
- [`docs/deploy.md`](docs/deploy.md) and [`docs/maintain.md`](docs/maintain.md): how Balka's changes are delivered and its versions released, and how it is maintained.
- [`tests/`](tests/): the unit tests of the core's tools.
- [`changes/`](changes/): the record of each change, and [`changes/todo.md`](changes/todo.md), the work still ahead.

## Using Balka in a project

A project copies in the core, the [`balka/`](balka/) directory, and writes its own knowledge, contract, and procedures next to it. Adoption needs only Git: [`balka/adopt.md`](balka/adopt.md) is the procedure, and [`balka/update.md`](balka/update.md) says how to take a newer version.

## Development

Balka is Markdown, with two tools in [`balka/tools/`](balka/tools/) that need only Python 3; there is nothing to install. Start from [`AGENTS.md`](AGENTS.md). Run `git diff --check` before committing, and `python3 -m unittest discover tests` after changing a tool.

Balka is licensed under the terms in [`LICENSE`](LICENSE).

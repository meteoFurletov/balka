# Intent: Doc tree and outline tools — discover documents first, then read only what the task needs

Author: Nikita Furletov. Owner: Nikita Furletov. Date: 2026-12-15.

## Problem

An agent finds its way into a Balka project in three steps: it reads root `AGENTS.md`, runs `tree docs` to see the maintained documents, then opens the files it needs. The tree is cheap, but it tells the agent little.

- **No hint of size.** `tree docs` shows a 2 kB note and a 60 kB contract the same way. To learn what is in a large file, the agent loads it whole, such as [`docs/behavior.md`](../../docs/behavior.md) or the playbook copy, or it guesses at sections.
- **No tools.** A project's scripts don't appear in the tree, so an agent doesn't know they exist or how to call them, and it works out by hand what a script already does.
- **Guidance is hard to pick.** The todo item for reusable guidance asks that agents load the guidance a task needs and no more. Without sizes, tools, and outlines, an agent either reads too much or misses what applies.
- **The instruction is copied.** "Run `tree docs`" is written in root [`AGENTS.md`](../../AGENTS.md), in [`balka/project-knowledge.md`](../../balka/project-knowledge.md), and in the passage [`balka/adopt.md`](../../balka/adopt.md) gives projects for their root `AGENTS.md`. A change to how agents start has to be made in each.

## Proposed outcome

Every Balka project gets two tools with the core, in `balka/tools/`, and agents use them to discover first and read selectively. A project keeps tools of its own in a top-level `tools/` directory, since they can serve more than its documents.

- **Tree.** `balka/tools/tree.py <folder>` works on any folder, such as `docs` or `features`. It prints the folder as a compact tree, shows the size of large Markdown files, and lists the tools in `balka/tools/` and `tools/` with a one-line usage taken from each script's docstring. The output stays about as short as `tree docs`. Adding a document or a tool needs no change to the script.
- **Outline.** `balka/tools/outline.py <file>` prints a Markdown file's headings as a tree, each with its inclusive line range, so the agent can read one section by its lines.
- **One instruction.** Root `AGENTS.md` is the only place that tells agents to run the tree at the start and to outline a large file before reading it. The core's guidance no longer names `tree docs` or the tree; the only exception is the passage that adoption writes into a project's root `AGENTS.md`, which carries the same instruction as Balka's own.
- **Release.** The tools are part of the core, so they reach projects in the next version, with release notes that say what a project has to change in its root `AGENTS.md`.

## Affected users and systems

Agents and contributors in every Balka project, and agents adopting or updating Balka. In Balka's repository: root `AGENTS.md`, the core where it names `tree docs` (project knowledge and adoption), the core's description of its contents and of where a project keeps its documents, which gains `tools/`, the behavior contract and scenarios that cover how agents find documents, and the release notes.

## Constraints

The tools are Python 3 scripts that use only the standard library, with nothing to install. They are the same in every project and are replaced with the core on update; they work with any app, model, or harness that can run a command. Following [`balka/piecemeal-growth.md`](../../balka/piecemeal-growth.md), the change adds these two tools only. An API for calling Balka's operations from code is [Callable operations](../todo.md). This change covers the todo item for reusable guidance.

## Open questions

None.

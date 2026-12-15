# Spec: Doc tree and outline tools — discover documents first, then read only what the task needs

Author: Nikita Furletov. Date: 2026-12-15.

The problem and outcome are in [intent.md](intent.md). The core gains two Python tools in `balka/tools/`. `tree.py` prints a folder as a compact tree, with the size of each large Markdown file and the tools an agent can run. `outline.py` prints a Markdown file's headings with their line ranges. A project keeps its own tools in `tools/`. Root `AGENTS.md` is where agents are told to start with them, and the core says so only in the passage adoption gives for it. The change is released as version 1.2.

## Vocabulary

In [`balka/concepts.md`](../../balka/concepts.md), where Balka keeps the terms every project uses:

- **Tool** is added: a script in the repository that an agent runs instead of working the steps out itself, in `balka/tools/` for Balka's and `tools/` for the project's.
- **Tree** and **outline** are added: what the two tools print.
- **Standard path** changes: it covers a directory as well as a document, and adds `tools/`.
- **Core** changes: it holds the tools.

No term is retired.

## Clauses

All are in [`docs/behavior.md`](../../docs/behavior.md).

### Added

- [TOOL-1 to TOOL-17](../../docs/behavior.md#tools), a new feature, Tools: the two tools in the core and their dependency on Python 3 alone (TOOL-1 to TOOL-3), the project's `tools/` (TOOL-4), what the tree prints and how it fails (TOOL-5 to TOOL-9, TOOL-16), what the outline prints and how it fails (TOOL-10 to TOOL-13, TOOL-17), and where agents are told to use them (TOOL-14 and TOOL-15). TOOL-16 and TOOL-17 follow TOOL-5 and TOOL-13 in the list because they were split from them before acceptance.

### Changed

- [CORE-2](../../docs/behavior.md#core): the core also holds the tools in `balka/tools/`.
- CORE-4: the standard paths include `tools/`, and a standard path may name a directory of the project as well as a document.
- [ADOPT-7](../../docs/behavior.md#adopting): the passage adoption adds to root `AGENTS.md` says how to find the project's documents and tools and read a large document, as TOOL-14 says.
- ADOPT-4: a project's existing `tools/`, whatever it holds, is not a conflict. Added after the verifier found that, with `tools/` a standard path, ADOPT-4 read literally would make an existing `tools/` a conflict, which this spec had assumed it was not.

- TOOL-12, after the third verifier: a fence's opening line may carry an info string, with no backtick in it after backticks, and a closing line holds nothing but the mark. As accepted, the clause did not say whether ```` ```markdown ```` opens a fence.
- [MAINTAIN-8](../../docs/behavior.md#maintain-stage), after the third verifier: its reason, that nothing of Balka's runs, stopped being true once the core has tools. Balka still observes nothing after a delivery, because its tools run only in projects; a report may now be about a tool, and the agent may reproduce it on a scratch copy.

The first four change because the intent adds the tools to the core, a place for a project's own, and the start instruction to root `AGENTS.md`.

### Retired

None.

### Relied on, unchanged

CORE-7, by which adding a tool to a project's `tools/` changes nothing in the core. RELEASE-3, by which the 1.2 release notes say what a project changes in its root `AGENTS.md`; the scenarios in `features/release.md` cover it. KNOW-1 and KNOW-3, which TOOL-14 serves: the reader reaches what a task needs without reading every document, and root `AGENTS.md` says how to find the documents. KNOW-8, which says that repeated procedures become scripts; TOOL-4 says where a project keeps them, without making `tools/` the only place for a script. CORE-5, which lets the core link to `tools/` now that it is a standard path. UPDATE-5, by which an update brings `balka/tools/` with the rest of the core and leaves `tools/` alone. RELEASE-1 to RELEASE-7, by which this change raises the version to 1.2 and is released on Nikita's authorization.

## Scenarios

Balka has no scenario runner: **these scenarios have not been run**. They are Markdown checklists, walked through by hand.

### Added

- [`features/tools.md`](../../features/tools.md), a new file for the Tools feature, with 20 scenarios: the tools in the core; running each with only Python 3; the tree of the documents; the project's own tools; the tree from another directory and of the core; hidden files; the tree without a folder and of a missing one; the outline; a heading in a code block; the outline of a missing file, of a folder, and of a file without headings; a fresh agent reading one section of a large document; where the start instruction is; and the passage adoption adds to root `AGENTS.md`, for the new part of ADOPT-7. "Agent adopting Balka keeps the project's existing `tools/`" covers the change to ADOPT-4, and "Agent's outline reads a fence with an info string" the revised TOOL-12. The adoption scenarios are here and not in `features/adopting.md`, whose scenarios describe adopting 1.1.

### Changed

None; behavior added by the revisions got new scenarios: "Agent's outline reads a fence with an info string" in `features/tools.md` for TOOL-12, and "Person reports that one of Balka's tools failed in use" in [`features/maintain-stage.md`](../../features/maintain-stage.md) for MAINTAIN-8. "Agent adds the short passage to root `AGENTS.md`" in `features/adopting.md` keeps its promise: it already checks that root `AGENTS.md` says how to find the project's documents.

### Retired

None.

### Kept behavior

"Reader finds what the core holds" in [`features/core.md`](../../features/core.md) still describes version 1.1, and it holds at 1.2, which only adds to the core; "Reader finds the tools in the core" covers what 1.2 adds. "Fresh agent looks up a term from `AGENTS.md`" in [`features/project-knowledge.md`](../../features/project-knowledge.md) covers the route from root `AGENTS.md`, which the tree adds a step to.

### What the scenarios freeze

- The paths `balka/tools/tree.py`, `balka/tools/outline.py`, and `tools/`, and the command `python3 balka/tools/tree.py docs` in root `AGENTS.md`.
- The tree's shape: two-space indents, `/` after a folder, ` - <n> kB` for large Markdown files, the docstring's first line after a Python script, and the core's and the project's tools after the folder's tree.
- The threshold of 4 kB, 1,024 bytes to the kB, and rounding half up to a whole kB.
- The outline's shape: each heading as written, indented by level, with `(<first>-<last>)`.
- That errors go to standard error with a non-zero status and nothing on standard output.

They do not freeze the tools' usage text beyond its arguments, the wording of the error messages, the code, or the wording of the guidance and the release notes. The scenarios check the tools' output exactly, so they couple to the format but not to how it is produced.

## Design

What Build plans against.

- **`balka/tools/tree.py`.** Takes one argument, a folder, relative to the current directory. Prints the folder's path as given, with one `/` at the end, then its entries as TOOL-5 to TOOL-7 and TOOL-16 say: folders and files sorted together by name. The tools' directories are found from the script's own location, the core being the script's directory and the project's `tools/` a sibling of the core's directory, so the output is the same whatever the current directory is. Their trees are headed by their paths from the project's root, `balka/tools/` and `tools/`. The folder's tree shows a tools directory when that directory is inside it. The docstring's first line is read with `ast`, without running the script.
- **`balka/tools/outline.py`.** Takes one argument, a Markdown file. Reads it as UTF-8, tracks fenced code blocks as TOOL-12 says, and treats a line that matches `^#{1,6} ` outside a fence as a heading. Indentation is two spaces for each level below the highest level in the file. Trailing spaces and closing `#` marks are kept as written, apart from the line ending.
- **Usage lines.** `tree.py FOLDER - show a folder as a tree, with large Markdown files sized and the tools to run` and `outline.py FILE - show a Markdown file's headings with their line ranges (use for large files)`, or wording to the same effect.
- **Unit tests.** Python `unittest` tests in `tests/` check both tools against the scenarios' examples and their edge cases. They belong to the implementation, use only the standard library, and run with `python3 -m unittest discover tests`.
- **Root `AGENTS.md`.** "Run `tree docs`…" becomes: run `python3 balka/tools/tree.py docs` before other work; for a Markdown file the tree shows with a size, run `python3 balka/tools/outline.py <file>` first and read only the sections the task needs.
- **The core.** `balka/project-knowledge.md` no longer says to run `tree docs` or how to start; its list of where knowledge lives gains `tools/`, the project's own tools. `balka/adopt.md` gives the same instruction as Balka's root `AGENTS.md` in its passage for root `AGENTS.md`, and names `tools/` where it lists the standard paths. `balka/AGENTS.md` names `tools/` among the standard paths. `balka/README.md` says what `balka/tools/` holds.
- **`balka/VERSION` and `balka/release-notes.md`.** `1.2`, with a section that says the core now has the tree and outline tools and a place for a project's own tools in `tools/`, and that a project replaces `tree docs` in its root `AGENTS.md` with the instruction from `balka/adopt.md`.
- **Balka's own documents.** `README.md` says that Balka is Markdown and two Python tools, needing nothing beyond Python 3, and how to run the tools' unit tests. `docs/product.md` lists the tools in the current scope.

## Delivery and maintenance

The delivery procedure does not change. The maintenance procedure, `docs/maintain.md`, changes as MAINTAIN-8 now says: a report may be about a tool, and the agent may run the core's tools and their unit tests on a scratch copy. The change is delivered to `main` and, because it changes the core, comes to the release as version 1.2, which Nikita authorizes.

## Out of scope

- An API for calling Balka's operations from code: [Callable operations](../todo.md).
- More tools, a scenario runner for Balka, or running the tools' unit tests in CI: [Scenario runner](../todo.md) and [Verification tools](../todo.md).
- Descriptions of each document in the tree. The intent covers the reusable guidance item with the tree and the outline as they are.
- A fallback for a machine without Python 3.
- Shortening the tree for a project whose `tools/` is large. The tree lists all of it; a later change can limit it if a project needs that.

## Verification

- Run the tools' unit tests, and run the tools on Balka's own `docs/`, `features/`, `balka/`, and `docs/behavior.md`.
- Walk through each new scenario by hand, building the orders project and the example files in a scratch directory with a copy of `balka/tools/`, and record the expectations checked and those left unchecked; none have been run by a runner.
- Check that every clause ID in a `Covers` line exists in `docs/behavior.md`, and that every TOOL clause is covered.
- Check by search that no file in `balka/` names `tree docs`, and that only `balka/adopt.md` tells an agent to run the tree or the outline.
- Exercise the start with a fresh agent in Balka's repository, asked what Balka promises about release tags, and record whether it ran the tree and the outline and read only the Release section.
- Check that relative links in the changed Markdown resolve, and run `git diff --check`.

## Fresh-eyes check

An agent with no prior context compared the intent with the diff of `balka/concepts.md`, `docs/behavior.md`, and `features/`. The design now addresses these findings:

- **Compound clauses.** TOOL-5's exclusions became TOOL-16, and TOOL-13's case of a file without headings became TOOL-17. TOOL-4 no longer repeats CORE-7.
- **Ambiguities.** TOOL-6 says 1,024 bytes to the kB and rounds half up. TOOL-5 and TOOL-8 say how the folder's tree and the tools' trees are headed. TOOL-11 counts `#` instead of "higher level". TOOL-12 says which fences count.
- **Uncovered cases.** Scenarios now cover the tree without a folder, the outline of a folder, a file without headings, and a script without a docstring.
- **Scenario shape.** Running with only Python 3 is two scenarios, each with one When. Expectations beyond their Then are gone: the import inspection, the README, `git status`, and the content of the fresh agent's answer. The adoption scenario moved to `features/tools.md`, because `features/adopting.md` describes adopting 1.1.

Not changed:

- **Beyond the intent's words.** The tree's exact layout, the 4 kB threshold, docstrings for every Python script in a tree, running from any directory, leaving out a tools directory already shown, error handling, and the fence rule. They make the format checkable; the owner accepted the design ahead of review.
- **Output length.** No clause bounds it; TOOL-5 to TOOL-8 keep it close to `tree docs`.
- **Balka's own contract in a scenario.** "Fresh agent reads one section of a large document" uses Balka's `docs/behavior.md`, as the scenarios in `features/project-knowledge.md` use Balka's documents.

## Open questions

None.

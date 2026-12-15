# Find documents and read only what the task needs

Scenarios for the [Tools](../docs/behavior.md#tools) clauses. Balka has no scenario runner: these scenarios are a manual acceptance checklist, and they are not executed.

Some scenarios here describe a project that imports orders and has adopted Balka 1.2. Dana owns it. Its `docs/` holds `product.md` of 2,000 bytes, `behavior.md` of 6,000 bytes, and `guides/writing.md` of 1,000 bytes. Its `tools/` holds `import_sample.py`, whose module docstring starts with the line `FILE - load a sample orders file into the local database`, `cleanup.py`, which has no docstring, and `reset.sh`.

## Reader finds the tools in the core

Covers: TOOL-1, TOOL-3, CORE-2

- Given Balka's repository at version 1.2
- When a reader lists `balka/tools/`
- Then the core's two tools are there, each with its usage
  - [ ] `balka/tools/` holds `tree.py` and `outline.py`.
  - [ ] The first line of each script's module docstring names its arguments and says what it does.

## Agent runs the tree with only Python 3

Covers: TOOL-2

- Given Python 3, run so that it loads no package beyond the standard library
- When an agent runs `python3 -I -S balka/tools/tree.py docs` at the root of Balka's repository
- Then the tree is printed
  - [ ] The command prints the tree of `docs/` and exits with status 0.

## Agent runs the outline with only Python 3

Covers: TOOL-2

- Given Python 3, run so that it loads no package beyond the standard library
- When an agent runs `python3 -I -S balka/tools/outline.py docs/behavior.md` at the root of Balka's repository
- Then the outline is printed
  - [ ] The command prints the headings of `docs/behavior.md` and exits with status 0.

## Agent prints the tree of the project's documents

Covers: TOOL-5, TOOL-6, TOOL-8

- Given the orders project
- When an agent runs `python3 balka/tools/tree.py docs` at the project's root
- Then it sees the documents, the size of the large one, and the tools
  - [ ] The output starts with these lines:

    ```text
    docs/
      behavior.md - 6 kB
      guides/
        writing.md
      product.md
    ```

  - [ ] The tree of `balka/tools/` follows, and then the tree of `tools/`.

## Agent finds the project's own tools in the tree

Covers: TOOL-4, TOOL-7, TOOL-8

- Given the orders project
- When an agent runs `python3 balka/tools/tree.py features` at the project's root
- Then the tree ends with the core's tools and the project's own, a Python script with a docstring showing its usage
  - [ ] After the tree of `features/`, the output has `balka/tools/` with `outline.py` and `tree.py`, each followed by the first line of its docstring.
  - [ ] Then the output ends with these lines:

    ```text
    tools/
      cleanup.py
      import_sample.py FILE - load a sample orders file into the local database
      reset.sh
    ```

## Agent prints the tree from another directory

Covers: TOOL-8

- Given the orders project
- When an agent runs `python3 ../balka/tools/tree.py .` in its `docs/` directory
- Then the tree of `docs/` is followed by the same tools as from the root
  - [ ] The output lists `balka/tools/` with `outline.py` and `tree.py`, and then `tools/` with `cleanup.py`, `import_sample.py`, and `reset.sh`, each headed by that path.

## Agent prints the tree of the core

Covers: TOOL-8

- Given Balka's repository, which has no top-level `tools/`
- When an agent runs `python3 balka/tools/tree.py balka` at the root
- Then the core's tools appear once, inside the tree of `balka/`
  - [ ] `tools/` appears under `balka/` with `outline.py` and `tree.py`.
  - [ ] No separate tree of `balka/tools/` follows it.
  - [ ] No tree of a top-level `tools/` follows it.

## Agent's tree leaves out hidden files and caches

Covers: TOOL-16

- Given the orders project's `docs/` also holds `.DS_Store` and `guides/.draft.md`
- And its `tools/` holds `__pycache__/`
- When an agent runs `python3 balka/tools/tree.py docs` at the project's root
- Then the hidden files and the cache are not in the output
  - [ ] No line names `.DS_Store`, `.draft.md`, or `__pycache__`.

## Agent runs the tree without a folder

Covers: TOOL-9

- Given the orders project
- When an agent runs `python3 balka/tools/tree.py` at the project's root, with no argument
- Then the tool says a folder is needed and prints no tree
  - [ ] Standard error says that a folder is needed.
  - [ ] Standard output is empty.
  - [ ] The exit status is not 0.

## Agent asks for the tree of a folder that does not exist

Covers: TOOL-9

- Given the orders project has no `notes/`
- When an agent runs `python3 balka/tools/tree.py notes` at the project's root
- Then the tool says the folder is missing and prints no tree
  - [ ] Standard error names `notes` and says it is not a folder.
  - [ ] Standard output is empty.
  - [ ] The exit status is not 0.

## Agent prints the outline of a Markdown file

Covers: TOOL-10, TOOL-11

- Given a file `docs/guide.md` whose nine lines are `# Guide`, an empty line, `Intro.`, `## Setup`, `Run it.`, `### Notes`, `More.`, `## Use`, and `Done.`
- When an agent runs `python3 balka/tools/outline.py docs/guide.md`
- Then it sees each heading with the lines its section spans
  - [ ] The output is exactly:

    ```text
    # Guide (1-9)
      ## Setup (4-7)
        ### Notes (6-7)
      ## Use (8-9)
    ```

## Agent's outline skips a heading inside a code block

Covers: TOOL-12

- Given a file `docs/guide.md` whose six lines are `## Install`, a line of three backticks, `# not a heading`, a line of three backticks, `## Upgrade`, and `Done.`
- When an agent runs `python3 balka/tools/outline.py docs/guide.md`
- Then the line inside the code block is not a heading
  - [ ] The output is exactly:

    ```text
    ## Install (1-4)
    ## Upgrade (5-6)
    ```

## Agent's outline reads a fence with an info string

Covers: TOOL-12

- Given a file `docs/guide.md` with these six lines:

  ````text
  # Use
  ```markdown
  # Example
  ```
  ```x``` is inline code
  ## Next
  ````

- When an agent runs `python3 balka/tools/outline.py docs/guide.md`
- Then the fenced example is not a heading, and a line with inline code opens no fence
  - [ ] The output is exactly:

    ```text
    # Use (1-6)
      ## Next (6-6)
    ```

## Agent asks for the outline of a file that does not exist

Covers: TOOL-13

- Given there is no `docs/missing.md`
- When an agent runs `python3 balka/tools/outline.py docs/missing.md`
- Then the tool says the file is missing and prints no outline
  - [ ] Standard error names `docs/missing.md` and says it is not a file.
  - [ ] Standard output is empty.
  - [ ] The exit status is not 0.

## Agent asks for the outline of a folder

Covers: TOOL-13

- Given the orders project
- When an agent runs `python3 balka/tools/outline.py docs` at the project's root
- Then the tool says `docs` is not a file and prints no outline
  - [ ] Standard error names `docs` and says it is not a file.
  - [ ] Standard output is empty.
  - [ ] The exit status is not 0.

## Agent outlines a file without headings

Covers: TOOL-17

- Given a file `docs/notes.md` whose two lines are `Some notes.` and `More notes.`
- When an agent runs `python3 balka/tools/outline.py docs/notes.md`
- Then the outline is empty and the tool succeeds
  - [ ] Standard output is empty.
  - [ ] The exit status is 0.

## Fresh agent reads one section of a large document

Covers: TOOL-14, KNOW-1

- Given Balka's repository, whose `docs/behavior.md` is larger than 4 kB
- When a fresh agent is asked what Balka promises about release tags
- Then the agent finds the answer in the Release section without reading the whole contract
  - [ ] The agent reads root `AGENTS.md` and runs `python3 balka/tools/tree.py docs`.
  - [ ] The tree shows `behavior.md` with its size.
  - [ ] The agent runs `python3 balka/tools/outline.py docs/behavior.md` and reads only the lines of `## Release`.

## Reader finds the start instruction only in root `AGENTS.md`

Covers: TOOL-14, TOOL-15

- Given Balka's repository at version 1.2
- When a reader searches the repository's maintained documents and the core for how an agent starts
- Then root `AGENTS.md` gives the instruction, and the core gives it only for a project's root `AGENTS.md`
  - [ ] Root `AGENTS.md` says to run `python3 balka/tools/tree.py docs` before other work and to outline a Markdown file the tree shows with a size before reading it.
  - [ ] No file in `balka/` names `tree docs`.
  - [ ] The only file in `balka/` that tells an agent to run the tree or the outline is `balka/adopt.md`, in the passage for root `AGENTS.md`.

## Agent adopting Balka keeps the project's existing `tools/`

Covers: ADOPT-4, TOOL-4

- Given a project adopting Balka 1.2 has a top-level `tools/` that holds `tools.go` and a `bin/` of built programs
- When the agent surveys the project before writing anything
- Then `tools/` is the project's own and not a conflict
  - [ ] The agent's report names no conflict for `tools/`.
  - [ ] The agent asks the owner nothing about `tools/`.

## Agent adopting Balka adds the tree to root `AGENTS.md`

Covers: ADOPT-7, TOOL-14

- Given a project adopting Balka 1.2 has received the core
- When the agent adding the passage from `balka/adopt.md` edits the project's root `AGENTS.md`
- Then root `AGENTS.md` tells an agent how to start with the tree and the outline
  - [ ] Root `AGENTS.md` says to run `python3 balka/tools/tree.py docs` before other work.
  - [ ] Root `AGENTS.md` says to outline a Markdown file the tree shows with a size before reading it, and to read only the sections the task needs.

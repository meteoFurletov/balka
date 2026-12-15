# Plan: Doc tree and outline tools — discover documents first, then read only what the task needs

Author: Nikita Furletov. Date: 2026-12-15.

This plan implements the accepted [intent.md](intent.md) and [spec.md](spec.md): the core gains `balka/tools/tree.py` and `balka/tools/outline.py`, a project keeps its own tools in `tools/`, root `AGENTS.md` is where agents are told to start with them, and the core's version becomes 1.2.

## What the work proves

The added clauses TOOL-1 to TOOL-17 and the changed clauses CORE-2, CORE-4, and ADOPT-7 in [`docs/behavior.md`](../../docs/behavior.md), and RELEASE-2 and RELEASE-3, which this change follows. The 18 scenarios in [`features/tools.md`](../../features/tools.md). Balka has no runner: the scenarios are walked through by hand, against fixtures built in a scratch directory. Unit tests check the tools' parts but are not scenario evidence.

## Files that change

New:

- `balka/tools/tree.py`: the tree, as the spec's Design says. `argparse` is not used, so that a missing argument prints the clause's message and not argparse's usage; `sys.argv` is read directly. Module docstring's first line is its usage.
- `balka/tools/outline.py`: the outline, as the spec's Design says.
- `tests/test_tree.py` and `tests/test_outline.py`: `unittest` tests that build fixtures in temporary directories, with a copy of `balka/tools/`, and run the scripts with `subprocess` using `sys.executable`.

The core, edited in place:

- `balka/README.md`: a bullet for [`balka/tools/`](../../balka/tools/), and `tools/` in "What is the project's own".
- `balka/AGENTS.md`: `tools/` in the sentence listing the standard paths.
- `balka/project-knowledge.md`: "Start by running `tree docs`…" is removed; "Where knowledge lives" gains a bullet for `tools/`, the project's own tools, which the tree lists. The rule to turn a repeated procedure into a script names `tools/` as the place for it.
- `balka/adopt.md`: the passage for root `AGENTS.md` replaces "Run `tree docs`…" with the instruction TOOL-14 gives.
- `balka/VERSION`: `1.2`.
- `balka/release-notes.md`: a section for 1.2 above 1.1.

Balka's own documents:

- Root `AGENTS.md`: "Run `tree docs`…; if `tree` is not installed…" becomes the TOOL-14 instruction.
- `README.md`: "Development" says Balka is Markdown and two Python tools that need only Python 3, and names `python3 -m unittest discover tests` before committing a change to the tools; "What is in this repository" names `tests/`.
- `docs/product.md`: "Current scope" lists the tools in the core.

Not changed: `docs/behavior.md`, `features/`, and `balka/concepts.md`, which Design changed.

## Affected documents

All the documents above. Each changed claim is checked against the tools' actual output and against the clause it describes. `docs/deploy.md` and `docs/maintain.md` are not affected: delivery and maintenance do not change, and `docs/deploy.md` already says the core is everything in `balka/`.

## Delivery and maintenance

Neither procedure changes. The change raises the version to 1.2, so Deploy brings it to the release, which Nikita authorizes.

## Order of work

1. Write `outline.py` and its tests; run them.
2. Write `tree.py` and its tests; run them.
3. Edit the core, then Balka's own documents, in the order above.
4. Set `balka/VERSION` and write the release notes.
5. Run the checks under Verification and record them under Evidence.
6. Start a verifier with the definition in `balka/loop/verifier.md` and this change's directory, `changes/015-doc-tree-and-outline-tools`.

## Verification

- `python3 -m unittest discover tests`: all pass.
- `python3 -I -S balka/tools/tree.py docs`, `… tree.py features`, `… tree.py balka`, and `python3 -I -S balka/tools/outline.py docs/behavior.md`, at the root, each exit 0 with the expected shape.
- A hand walk of each scenario in `features/tools.md` against a scratch orders project built as the scenarios' introduction says, each expectation recorded as checked or unchecked.
- `grep -rn "tree docs" balka/` returns nothing; `grep -rnE "tree\.py|outline\.py" balka/` shows an instruction to run them only in `balka/adopt.md`'s passage.
- Every clause ID in a `Covers` line of `features/tools.md` exists, and every TOOL clause is covered.
- A link check over the changed Markdown: every relative link resolves.
- `git diff --check`.
- The fresh-agent exercise from the spec: an agent with no context, in Balka's repository, asked what Balka promises about release tags; record whether it ran the tree and the outline and read only the Release section.

## Risks and rollback

- **Output drift from the clauses.** The scenarios fix the format exactly; the unit tests use the scenarios' examples verbatim.
- **Python version.** The scripts use no syntax newer than Python 3.8, so older systems run them.
- **Non-UTF-8 Markdown.** `outline.py` reads with `errors="replace"` so a stray byte does not crash it.
- **Rollback.** Revert the change's commits on `main`. A released 1.2 is corrected by a later version, as RELEASE-7 says.

## Alternatives considered

- **`argparse`.** Gives `-h` for free, but its error for a missing argument is its own usage text; the small hand-written check keeps TOOL-9 and TOOL-13 exact with less code.
- **Project tools in `docs/tools/`.** The owner chose a top-level `tools/` in Plan, since tools serve more than documents.
- **A shell script.** Not portable to Windows; Python 3 is, as the intent says.

## Open questions

None.

## Departures

## Evidence

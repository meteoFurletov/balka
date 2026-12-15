# Plan: Doc tree and outline tools — discover documents first, then read only what the task needs

Author: Nikita Furletov. Date: 2026-12-15.

This plan implements the accepted [intent.md](intent.md) and [spec.md](spec.md): the core gains `balka/tools/tree.py` and `balka/tools/outline.py`, a project keeps its own tools in `tools/`, root `AGENTS.md` is where agents are told to start with them, and the core's version becomes 1.2.

## What the work proves

The added clauses TOOL-1 to TOOL-17 and the changed clauses CORE-2, CORE-4, and ADOPT-7 in [`docs/behavior.md`](../../docs/behavior.md), and RELEASE-2 and RELEASE-3, which this change follows. The 20 scenarios in [`features/tools.md`](../../features/tools.md), and "Person reports that one of Balka's tools failed in use" in [`features/maintain-stage.md`](../../features/maintain-stage.md), which the second design revision added with TOOL-12's and MAINTAIN-8's new text. Balka has no runner: the scenarios are walked through by hand, against fixtures built in a scratch directory. Unit tests check the tools' parts but are not scenario evidence.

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

- **One test file.** The unit tests are in `tests/test_tools.py`, not `tests/test_tree.py` and `tests/test_outline.py`: they share the scratch project they build, and one file keeps that in one place.
- **`balka/adopt.md` lists no standard paths.** The spec's Design says it names `tools/` where it lists them. It has no such list: its survey names the documents adoption sets up and the paths that can conflict, and a project's `tools/` is neither, as ADOPT-4 leaves it. Only the passage for root `AGENTS.md` changed.
- **Release notes avoid the old command's name.** They say "the line that says how to see the project's documents" in place of naming `tree docs`, so that no file in `balka/` names it, as "Reader finds the start instruction only in root `AGENTS.md`" checks.
- **`.gitignore`.** A root `.gitignore` with `__pycache__/` keeps the bytecode that running the unit tests leaves in `tests/` out of commits. It is Balka's own file, not the core's.
- **Byte order mark.** `outline.py` reads files as `utf-8-sig`, so a file that starts with a byte order mark still has its first heading.
- **ADOPT-4 and `balka/adopt.md`.** The first verifier found that ADOPT-4, read literally, made a project's existing `tools/` a conflict. The design was revised in Design (`Accept design`, `1ba7181`), and `balka/adopt.md`'s survey now says an existing `tools/` is not a conflict. The departure above about `balka/adopt.md` listing no standard paths stands.
- **`docs/maintain.md`.** The plan said it was not affected. After MAINTAIN-8 was revised in Design (`a742c86`), it says that Balka's tools run only in projects, that a report may be about a tool, and that the agent may run the tools and their unit tests on a scratch copy to reproduce one.
- **Output encoding.** Both tools set their standard output and error to replace a character they cannot encode, so a heading or a file name outside the encoding of a Windows pipe prints as `?` instead of stopping the tool.
- **Syntax warnings.** The tree reads a script's docstring with Python's warnings silenced, so a project script with, for example, an invalid escape adds nothing to standard error.
- **Line counting.** `outline.py` splits lines on newlines only, not on the form feed and other separators `str.splitlines` also splits on, so its ranges match an editor's line numbers.

## Evidence

Build's checks, on the working tree after the `Accept plan` commit:

- `python3 -m unittest discover tests`: `Ran 22 tests … OK`.
- `python3 -I -S balka/tools/tree.py docs` and `python3 -I -S balka/tools/outline.py docs/behavior.md` at the root: exit 0 each. `tree.py features` and `tree.py balka` print the expected shape; in `tree.py balka`, `tools/` appears once, under `balka/`, and no tools tree follows.
- `grep -rn "tree docs" balka/`: nothing. `grep -rnE "tree\.py|outline\.py" balka/ --include=*.md`: an instruction to run them only in `balka/adopt.md`'s passage; `balka/README.md`, `balka/concepts.md`, and `balka/release-notes.md` describe them without telling an agent to run them.
- Every ID in a `Covers` line of `features/tools.md` is a clause in `docs/behavior.md`, and TOOL-1 to TOOL-17 are each covered.
- Link check over the changed Markdown and this change's records: every relative link resolves, except the four in `balka/adopt.md`'s passage for root `AGENTS.md`, which are written relative to a project's root on purpose and were so before this change.
- `git diff --check`: clean.

After the verifiers' reports (below, under "Verifier rounds"): `python3 -m unittest discover tests` gives `Ran 29 tests … OK`, with tests added for a fence line that carries an info string, for a byte order mark, for a dangling link to a Markdown file, for a fence with an info string and a line of inline code, for output that standard output cannot encode, and for a project script whose parsing raises syntax warnings. `grep -rnE "tree\.py|outline\.py" balka/`, without limiting it to Markdown, shows an instruction to run the tools only in `balka/adopt.md`'s passage; the tools' docstrings describe their output, and their error messages name their own usage.

Scenarios in `features/tools.md`, walked through by hand; none ran in a runner. The orders project was built in a scratch directory as the file's introduction says, with a copy of `balka/tools/`:

- Reader finds the tools in the core: checked; `balka/tools/` holds `outline.py` and `tree.py`, and each docstring's first line names its argument and what it does.
- Agent runs the tree with only Python 3; Agent runs the outline with only Python 3: checked, exit 0 each with `-I -S` in Balka's repository.
- Agent prints the tree of the project's documents: checked; the first five lines are exactly as given, then `balka/tools/`, then `tools/`.
- Agent finds the project's own tools in the tree: checked; the output ends with `tools/`, `  cleanup.py`, `  import_sample.py FILE - load a sample orders file into the local database`, `  reset.sh`.
- Agent prints the tree from another directory: checked; from `docs/`, `../balka/tools/tree.py .` lists the same two tools trees, headed `balka/tools/` and `tools/`.
- Agent prints the tree of the core: checked in Balka's repository.
- Agent's tree leaves out hidden files and caches: checked; no line names `.DS_Store`, `.draft.md`, or `__pycache__`.
- Agent runs the tree without a folder: checked; `tree.py: give one folder, as: tree.py FOLDER` on standard error, empty standard output, exit 2.
- Agent asks for the tree of a folder that does not exist: checked; `tree.py: notes is not a folder`, empty standard output, exit 1.
- Agent prints the outline of a Markdown file; Agent's outline skips a heading inside a code block: checked; output exactly as given.
- Agent asks for the outline of a file that does not exist; Agent asks for the outline of a folder: checked; `… is not a file` on standard error, empty standard output, exit 1.
- Agent outlines a file without headings: checked; empty output, exit 0.
- Reader finds the start instruction only in root `AGENTS.md`: checked by reading root `AGENTS.md` and by the searches above.
- Agent adopting Balka adds the tree to root `AGENTS.md`: checked against the passage in `balka/adopt.md` step 5, which holds both instructions; no adoption was run.
- Fresh agent reads one section of a large document: **unverified**. A subagent started from this session was asked about release tags. It ran `tree docs` and read `docs/behavior.md` lines 310-321 after finding the section with `grep`. It did not read root `AGENTS.md` from disk: it came with this session's copy, loaded before the edit, so it could not follow the new instruction. A session started fresh in a new checkout is needed for this check, and none was available.
- Agent's outline reads a fence with an info string: failed before the fix (`## Next` missing) and checked after it; output exactly as given.
- Person reports that one of Balka's tools failed in use: checked against `docs/maintain.md` only; no investigation was run.
- Agent adopting Balka keeps the project's existing `tools/`: checked against `balka/adopt.md`'s survey, which says an existing `tools/` is not a conflict; no adoption was run.

### Verifier rounds

- **Round 1.** Open: the tree's docstring told an agent to run the outline, against TOOL-15; the 1.2 release notes said every tool shows its usage, against TOOL-7; a fence line with an info string closed a fence, against TOOL-12; bytecode in `tests/` with no `.gitignore`; and, for Design, ADOPT-4 against an existing `tools/`. All are addressed above. Unverified: the fresh-agent scenario, a real adoption run, and Windows or a real Python 3.8.
- **Round 2.** Open: `git diff --check` failed on a blank line at the end of this plan; the tree crashed on a dangling link to a Markdown file; this plan said 18 scenarios where there are 19. All three are fixed. Checked in this round and no longer unverified: the tools and their tests on Python 3.8.20. Still unverified: the fresh-agent scenario, a real adoption run, and Windows.
- **Round 3.** Open: both tools stopped with a traceback when standard output could not encode a character; the tree let Python's syntax warnings from a project script through to standard error; and, for Design, TOOL-12 did not say whether a fence's opening line may carry an info string, and MAINTAIN-8's reason that nothing of Balka's runs was no longer true. Design was revised (`a742c86`) and the implementation fixed. Still unverified: the fresh-agent scenario, a real adoption run, and real Windows.
- **Round 4, the last.** Nothing open. Unit tests: `Ran 29 tests … OK` on Python 3.12.3 and 3.8.20. Every scenario in `features/tools.md` walked by hand against a scratch orders project and matching exactly; edge probes on encodings, line endings, fences, rounding, dangling and looping links, and broken scripts matched the clauses; `git diff --check` clean; no broken relative link; every changed document checked against the tools' output and its clause by the route from root `AGENTS.md`. Minor notes, not findings: the tree sorts names without regard to case, which TOOL-5 leaves open, and the 1.2 release notes describe a tool's usage line without saying that a script without a docstring shows its name alone. Unverified: the fresh-agent scenario, since an agent started from this session carries the old root `AGENTS.md`; a real adoption run; a real Maintain investigation; and real Windows, simulated only through a cp1252 and an ASCII standard output.

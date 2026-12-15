# Plan: Separate change records from the core — `balka/` holds only what projects receive

Author: Nikita Furletov. Date: 2026-12-15.

This plan implements the accepted [intent.md](intent.md) and [spec.md](spec.md): Balka's change records and todo list move to a top-level `changes/`, `balka/` becomes the core and nothing else, and the core's guidance, the adoption and update procedures, and Balka's own documents say so. The core's version becomes 1.1.

## What the work proves

The changed clauses PLAN-6, PLAN-15, PLAN-16, KNOW-9, CORE-1, CORE-4, ADOPT-4, ADOPT-6, ADOPT-12, and UPDATE-5 in [`docs/behavior.md`](../../docs/behavior.md), and RELEASE-2 and RELEASE-3, which this change follows. The scenarios the spec lists as changed, in `features/core.md`, `features/adopting.md`, `features/updating.md`, `features/plan-stage.md`, `features/maintain-stage.md`, `features/project-knowledge.md`, and `features/release.md`. The change adds no scenario. Balka has no runner: the scenarios are walked through by hand.

## Files that change

Moved with `git mv`, with no line changed:

- `balka/000-capability-review/` to `balka/014-separate-change-records/`, fifteen directories, into `changes/`. This plan moves with them.

Moved with `git mv` and then edited:

- `balka/todo.md` to `changes/todo.md`. Its links to the core become `../balka/…`; its links to the numbered directories stay as they are, since they move together.

The core, edited in place:

- `balka/README.md`: "the core" is the whole directory; the section on what is the project's own names `changes/` and `changes/todo.md`, linked by the standard path.
- `balka/AGENTS.md`: the opening no longer tells two things apart inside the directory. It says the directory is the core, and that the project's records are in `changes/`, keeping the note that records are not kept in sync and are opened only for their own change. The standard-path sentence, the route for drafting an intent, and the rule that proposes a todo item name `changes/todo.md`.
- `balka/project-knowledge.md`: "Where knowledge lives" gives `balka/` as the core and `changes/` as the records and the todo list.
- `balka/loop/plan-stage.md`: the new directory is under `changes/`; the todo list is `changes/todo.md`, in three places.
- `balka/loop/design-stage.md`: the Git example and "Out of scope" name `changes/todo.md`. `balka/loop/maintain-stage.md` and the other loop documents: any path to a change directory or the todo list, found by search.
- `balka/adopt.md`: the core is taken in by copying the clone's `balka/` whole, with a plain `cp -R` and `diff -r`; the survey reports change records and a todo list found under `balka/` and says they will move; a step before taking in the core moves them to `changes/` with `git mv`, changing no line; the conflicts follow ADOPT-4; the project's documents list `changes/todo.md`; the running-again notes say a project whose records are already in `changes/` has nothing to move.
- `balka/update.md`: the comparison and the replacement take `balka/` whole, with no exclusions. A short note says a project that has 1.0 gets a difference at the comparison and is sent to the release notes.
- `balka/VERSION`: `1.1`.
- `balka/release-notes.md`: a section for 1.1 above 1.0, as the spec's Design says.

Balka's own documents:

- Root `AGENTS.md`: the core is `balka/`; records are in `changes/`.
- `README.md`: links to records or the todo list, if any, follow.
- `docs/product.md`: "Current scope" describes the core as the directory `balka/`, and the records and todo list under `changes/`.
- `docs/deploy.md`: "A change to the core" says the core is everything in `balka/`.
- `docs/maintain.md`: only if a path in it moved.

Not changed: `docs/behavior.md` and `features/`, which Design changed; `balka/concepts.md`, which Design changed; and every line inside the numbered directories.

## Affected documents

All of the files above are documents; the list is the same. Each changed claim is checked against the tree after the move, and against the clause it restates.

## Delivery and maintenance

Neither procedure changes how it works. `docs/deploy.md` changes one sentence, its description of the core. The change raises the version to 1.1, so Deploy brings it to the release, which Nikita authorizes.

## Order of work

1. Move the fifteen directories and `todo.md` to `changes/` with `git mv`. Confirm with `git status` that Git records every file under the numbered directories as a rename with no change.
2. Edit `changes/todo.md`, then the core, then Balka's own documents, in the order above.
3. Set `balka/VERSION` and write the release notes.
4. Run the checks under Verification and record them under Evidence.
5. Start a verifier with the definition in `balka/loop/verifier.md` and this change's directory, `changes/014-separate-change-records`.

## Verification

- `ls balka` shows no numbered directory and no `todo.md`; `ls changes` shows `000` to `014` and `todo.md`.
- `git diff -M --stat HEAD -- changes/` shows every file under the numbered directories, other than this plan, as a rename with no changed line; `git log --follow --oneline changes/002-ai-sdlc-loop/intent.md` shows its history from before the move.
- `grep -rnE 'balka/todo\.md|balka/[0-9]{3}' --include='*.md' . --exclude-dir=changes --exclude-dir=.git` returns only lines that describe a project before adoption or one that has 1.0.
- A link check over the Markdown outside the numbered directories: every relative link resolves.
- A search of the core for links that leave `balka/` other than to a standard path, and for clause IDs: none.
- `git diff --check`.
- A hand walk of the changed scenarios, each expectation recorded as checked or unchecked.
- The adoption exercise from the spec: a fresh agent adopts on a scratch copy of Steppe's repository from the built revision; record that `balka/001` to `balka/020` are in `changes/` unchanged and that `diff -r` of the two `balka/` directories is empty. A second run changes nothing. Nothing is pushed to Steppe.
- The update exercise from the spec: on a scratch project laid out as 1.0 lays it out, the agent reports the difference and replaces nothing.

## Risks and rollback

- **Broken links inside records.** Records that link to the core as `../loop/…`, `../concepts.md`, or `../README.md` stop resolving. The intent accepts this.
- **A stray mention.** A path to the old location left in the guidance would send an agent to a directory that is not there. The search under Verification is the guard.
- **The release.** Once `v1.1` is pushed it is not withdrawn. Before the release, roll back by reverting the change's commits on `main` with `git revert`, which moves the directories back.

## Alternatives considered

- **Keep the records in `balka/` and move the core.** Rejected by the owner in change 013: `balka/` is the name that explains the folder that travels.
- **A script for the move at adoption.** `git mv` of a handful of directories is one command; a script is not needed for Steppe alone.
- **Rewrite the links inside the records.** Records are not rewritten.

## Open questions

None.

## Departures

## Evidence

Build's own checks, on 2026-12-15, before the verifier. Balka has no scenario runner: no scenario was run.

- **Listing.** `ls balka` shows `AGENTS.md README.md VERSION adopt.md concepts.md loop piecemeal-growth.md project-knowledge.md release-notes.md update.md`, with no numbered directory and no `todo.md`. `ls changes` shows `000-capability-review` to `014-separate-change-records` and `todo.md`.
- **Renames.** `git diff --cached -M --name-status HEAD` shows 35 files as `R100` when this plan was still unchanged, which is every file under the numbered directories, and `balka/todo.md` to `changes/todo.md` as `R096`, for its one changed link. Twelve other files are modified: root `AGENTS.md`, `docs/product.md`, `docs/deploy.md`, and nine files in `balka/`. This plan has changed since, in this section only.
- **History.** Not checked: `git log --follow` on a moved file shows nothing new until the move is committed. `R100` is what Git will follow.
- **Stray mentions.** `grep -rnE 'balka/todo\.md|balka/[0-9]{3}' --include='*.md' . --exclude-dir=changes --exclude-dir=.git` returns four lines: two in `features/adopting.md` that describe the project before adoption, and one each in `balka/release-notes.md` and `balka/adopt.md` that describe a project with records still in `balka/`.
- **Links.** A script resolved every relative link in the 37 Markdown files outside the numbered directories: none broken. In the core, no link leaves `balka/` except to a standard path, and no clause ID appears.
- **`git diff --check`.** Clean.
- **Update on a 1.0 layout.** On a scratch project holding the core of `v1.0`, two change records in `balka/`, and its own `balka/todo.md`, step 4 of the built `balka/update.md`, `diff -r` against Balka at `v1.0`, exits 1 and lists Balka's fourteen directories, the project's two, and `todo.md` as differences. The procedure stops there, so nothing is replaced and no record is lost. Run by Build by hand, not by a fresh agent.
- **Adoption on a scratch copy of Steppe.** A fresh agent followed `balka/adopt.md` from Balka's README, with the built revision tagged `v1.1` in a local copy, and stand-in answers for the owner. Nothing was pushed or committed. Its survey reported, before writing, that `balka/001` to `balka/020` would move to `changes/`, and `balka/PROPOSALS.md` as a conflict. After it: `ls balka` shows only the core; `changes/` holds all twenty directories and `todo.md`; `diff -r` of Balka's `balka/` and the project's is empty; all 55 renamed files are `R100`: the 54 files of the change records, and `balka/PROPOSALS.md`, which the stand-in answer moved to `docs/proposals.md`.
- **Running the adoption again.** Not run by an agent. Checked by hand only that the state the second run would find has nothing to move: no numbered directory in the project's `balka/`, and the core identical to Balka's.

Scenarios walked through by hand against the built files:

- `features/core.md`, "Reader finds what the core holds": all three expectations checked against `balka/README.md` and the listing.
- `features/adopting.md`: "Agent reports before it writes", "Project receives the core", and "Project keeps its change records, in `changes/`" checked against the adoption exercise, except that the number of the next change was not exercised. "Agent meets a conflict", "Agent runs the adoption again", and the others were checked against the text of `balka/adopt.md` only.
- `features/updating.md`, "Agent takes the newest released version": checked against the text of `balka/update.md` only; an update between two released versions with the new layout cannot be exercised until there is a release after 1.1. Unverified.
- `features/plan-stage.md`, `features/maintain-stage.md`, `features/project-knowledge.md`, and `features/release.md`: the changed lines checked against `balka/loop/plan-stage.md`, `balka/AGENTS.md`, `balka/project-knowledge.md`, `balka/VERSION`, and `balka/release-notes.md`.

What the adoption exercise found that this change does not cover, for the owner: the procedure does not say whether "carry the adoption as one of the project's changes" means a numbered record; moving delivery knowledge while leaving "where accepted work goes" in place left a one-line `docs/estate.md`; scenario files that cite records by path keep the old path, since only Design changes them; and kept rules about an earlier process sit in root `AGENTS.md` next to the new passage.

The first verifier, on 2026-12-15, reported four findings, all fixed in Build before a second verifier:

1. In root `AGENTS.md`, "A change to it" read as a change to `changes/`. The sentence now says "A change to the core", and the records have their own line.
2. `balka/adopt.md` step 3 and the 1.1 release notes did not say to create `changes/` before `git mv`, and without it `git mv` renames the first record to `changes`. Both now say to create it.
3. The counts of renames in this section did not say what they counted. They now do.
4. The core linked to the directory `changes/`, which CORE-4 does not list as a standard path. The core now names `changes/` in text and links only to `changes/todo.md`, so no clause changes.

The second verifier, in a fresh context on 2026-12-15, reported nothing open. Its report, shortened:

- **Ran.** `git diff --cached -M --name-status` against the `Accept plan` commit: 34 `R100`, this plan and `todo.md` as renames with changes, 12 modified, nothing unstaged. The listings, `git diff --check`, the search for stray paths, its own link script over the 37 Markdown files outside the numbered directories, and a search of the core for links that leave it and for clause IDs: all as this section says. It found two unresolved anchors in `docs/ai-native-sdlc-playbook.md`, which this change does not touch.
- **Claims against sources.** The core, root `AGENTS.md`, `docs/product.md`, and `docs/deploy.md` agree with CORE-1, CORE-4, PLAN-6, PLAN-15, PLAN-16, KNOW-9, ADOPT-4, ADOPT-6, ADOPT-12, UPDATE-5, and UPDATE-6. `balka/VERSION` is `1.1` with a section in the release notes.
- **Adoption, by hand, on a scratch copy of Steppe.** Steps 1, 3, and 4 of `balka/adopt.md`: all twenty records in `changes/`, every record file with the same checksum, `diff -r` of the two `balka/` empty. A second pass had nothing to move.
- **Update, by hand.** On a 1.0 layout, step 4 exits 1 and nothing is replaced; the release notes' steps by hand then give an empty `diff -r`, version 1.1, and the records intact in `changes/`. Between two versions with the new layout, simulated with an invented 1.2: the comparison is clean, the replacement matches, and everything outside `balka/` is unchanged.
- **History.** `git log --follow` on a moved file, in a scratch commit of the built tree, shows the history from before the move.
- **Unverified.** No scenario was run. Steps 2 and 5 to 9 of the adoption were not exercised by this verifier. The number of the next change after adoption was not exercised. `git log --follow` in this repository, since the move is uncommitted. An update between two released versions with the new layout.

Nothing open.

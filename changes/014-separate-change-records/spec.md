# Spec: Separate change records from the core — `balka/` holds only what projects receive

Author: Nikita Furletov. Date: 2026-12-15.

The problem and outcome are in [intent.md](intent.md). The directory `balka/` becomes the core and nothing else. Every project keeps its numbered change directories and its todo list in a top-level `changes/` directory. Balka's own records move there, adoption moves a project's existing records there, and an update can replace `balka/` whole. The change is released as version 1.1.

## Vocabulary

In [`balka/concepts.md`](../concepts.md), where Balka keeps the terms every project uses:

- **Change** changes: its numbered directory is under `changes/`.
- **Core** changes: it is the directory `balka/` and everything in it. It said everything in `balka/` except the project's numbered change directories and `balka/todo.md`.
- **Standard path** changes: the numbered change directories under `changes/`, and `changes/todo.md`.

No term is added or retired.

## Clauses

All are in [`docs/behavior.md`](../../docs/behavior.md).

### Added

None.

### Changed

- [PLAN-6](../../docs/behavior.md#plan-stage): a new change gets its directory under `changes/`. It said `balka/`.
- PLAN-15 and PLAN-16: the todo list is `changes/todo.md`. They said `balka/todo.md`.
- [KNOW-9](../../docs/behavior.md#project-knowledge): the change directories under `changes/` are records.
- [CORE-1](../../docs/behavior.md#core): the core is the directory `balka/` and everything in it. It said everything in `balka/` except the project's numbered change directories and `balka/todo.md`.
- CORE-4: the standard paths for the records are under `changes/`.
- [ADOPT-4](../../docs/behavior.md#adopting): a conflict is also a `changes/` that holds something other than change records, and anything in `balka/` that is neither the core nor a change record that ADOPT-12 moves.
- ADOPT-6: the project's todo list is `changes/todo.md`.
- ADOPT-12: existing change records under `balka/` move to `changes/`, with their numbers and their format, and a todo list there moves to `changes/todo.md`. It said they stay where they are. They are still not rewritten.
- [UPDATE-5](../../docs/behavior.md#updating): an update replaces the directory `balka/` whole and changes nothing outside it. It listed what it left alone inside `balka/`.

All of these change because the intent moves the records out of `balka/`.

### Retired

None.

### Relied on, unchanged

PLAN-20 and MAINTAIN-25, which speak of a change directory without naming where it is; KNOW-10; ADOPT-3, which already reports what adoption will move; ADOPT-14; UPDATE-6 and UPDATE-7; and RELEASE-1 to RELEASE-7, by which this change raises the version to 1.1 and is released on Nikita's authorization.

## Scenarios

Balka has no scenario runner: **these scenarios have not been run**. They are Markdown checklists, walked through by hand.

### Added

None.

### Changed

- In every scenario file, a change directory named as `balka/<number>-…` is named `changes/<number>-…`, and `balka/todo.md` is `changes/todo.md`. The promises are unchanged.
- In [`features/core.md`](../../features/core.md), the orders project's `balka/` holds the core and nothing else, and "Reader finds what the core holds" also checks that `balka/` holds no change directory and no todo list.
- In [`features/adopting.md`](../../features/adopting.md):
  - The project before adoption keeps its records in `balka/001-first-import` to `balka/020-returns` and has no `changes/`, as Steppe does. The version adopted is 1.1, since 1.0 has the old layout.
  - "Agent reports before it writes" also tells Dana that the records move to `changes/`.
  - "Project receives the core" has a Given that the records have already moved out of `balka/`, and compares the whole `balka/` with Balka's, with nothing left out.
  - "Project keeps its change records" becomes "Project keeps its change records, in `changes/`": the records move with their numbers and with no line changed, where it promised that no file under them changed place.
- In [`features/updating.md`](../../features/updating.md), the orders project adopted at 1.1 and updates to 1.3, each version in the examples being one higher than before, so that the examples do not describe 1.0, which has the old layout. "Agent takes the newest released version" checks that everything in `changes/` is unchanged.
- In [`features/plan-stage.md`](../../features/plan-stage.md), [`features/maintain-stage.md`](../../features/maintain-stage.md), and [`features/project-knowledge.md`](../../features/project-knowledge.md), "the change directories under `balka/`" and "the highest change number under `balka/`" name `changes/`.

- In [`features/release.md`](../../features/release.md), "Build leaves the version for a change outside the core" starts from version 1.1, because its example edits `changes/todo.md`, which 1.0 does not have.
### Retired

None.

### Kept behavior

Everything else in `features/` describes behavior the change keeps: the loop does not change, only where its records live. "Agent runs the adoption again" in `features/adopting.md` covers that a second run moves nothing twice.

### What the scenarios freeze

- The name `changes/` for the directory of change records, and `changes/todo.md`.
- That `balka/` holds nothing of the project's own, in Balka's repository as in any project.
- That adoption moves existing records from `balka/` and changes no line in them, so links between records that used the old path stay broken.

They do not freeze the commands used to move or compare, or the wording of the guidance and the release notes.

## Design

What Build plans against. All of it is Markdown and Git.

- **Balka's records.** `git mv` each of `balka/000-capability-review` to `balka/014-separate-change-records`, and `balka/todo.md`, into a new top-level `changes/`. Nothing inside the numbered directories is edited, this spec and its intent included, so their relative links to `../../docs/…`, `../todo.md`, and each other keep resolving where the target moved with them, and the links to the core by `../loop/…` or `../concepts.md` stop resolving. `changes/todo.md` is current planning, not a record: its links are updated.
- **The core, `balka/`.** `README.md` and `AGENTS.md` lose the passages that tell the core from the records inside `balka/`, and name `changes/` as the project's own. Every other mention of a change directory or the todo list in `loop/`, `project-knowledge.md`, `concepts.md`, `adopt.md`, and `update.md` names `changes/`, with links by the standard path.
- **`balka/adopt.md`.** The core is taken in by copying the clone's `balka/` whole. The survey reports change records found under `balka/`, and a step moves them and a todo list to `changes/` with `git mv`. A `changes/` that holds something else is a conflict.
- **`balka/update.md`.** The comparison and the replacement take `balka/` whole. It has no special path for a project that has 1.0: there, the comparison with `v1.0` differs, because Balka's own records were in `balka/` at that tag, so the agent reports and replaces nothing, as UPDATE-6 says.
- **`balka/VERSION` and `balka/release-notes.md`.** `1.1`, with a section that says the core is now the whole of `balka/` and change records live in `changes/`, and that a project that has 1.0 moves its numbered directories and `todo.md` from `balka/` to `changes/`, updates the links to them in its own documents, and then takes the core by replacing `balka/` with that of 1.1 by hand, since the update procedure refuses a 1.0 layout.
- **Balka's own documents.** Root `AGENTS.md`, `README.md`, `docs/product.md`, and `docs/deploy.md` describe the core as `balka/` and the records as `changes/`. `docs/maintain.md` follows if it names a path that moved.

Against Steppe, which has not adopted yet: its `balka/001` to `balka/020` move to `changes/` at adoption, and `balka/PROPOSALS.md` is still reported as a conflict, since it is in `balka/` and is neither the core nor a change record.

## Delivery and maintenance

Neither procedure changes. The change is delivered to `main` and, because it changes the core, comes to the release as version 1.1, which Nikita authorizes.

## Out of scope

- Fixing the links inside existing records that pointed to other paths under `balka/`. Records are not rewritten, as the intent says.
- Steppe's move, which is Steppe's own change.
- Another name or place for the records in a project. The name is fixed as `changes/`.

## Verification

- Walk through the added scenario and each changed one by hand, and record the expectations checked and those left unchecked; none have been run.
- Check that every clause ID in a `Covers` line exists in `docs/behavior.md`.
- Check by listing that `balka/` holds no numbered directory and no `todo.md`, and that `changes/` holds `000` to `014` and `todo.md`. Check with `git log --follow` on one moved file that its history is kept, and with `git diff -M --stat` that the moved records have no changed line.
- Check by search that nothing outside the numbered change directories still names `balka/todo.md` or a `balka/<number>-…` directory, except where the guidance describes a project that has 1.0 or has not adopted. Check that relative links in the changed Markdown outside the records resolve.
- Exercise the adoption with a fresh agent on a scratch copy of Steppe's repository, taking the core from the built revision, and record that the records moved to `changes/` unchanged and that `balka/` matches Balka's. Nothing is pushed to Steppe.
- Exercise the update on a scratch project laid out as 1.0 lays it out, with two change records in `balka/`: record that the agent reports the difference and replaces nothing, so no record is lost.
- Run `git diff --check`.

## Fresh-eyes check

An agent with no prior context compared the intent with the diff of `balka/concepts.md`, `docs/behavior.md`, and `features/`. The design now addresses these findings:

- **Special update behavior for 1.0.** A clause and a scenario had the update move a 1.0 project's records itself. The intent asks only for release notes, and no project has 1.0, so both are gone; the update refuses a 1.0 layout as UPDATE-6 already says, and the release notes say what to do by hand.
- **ADOPT-4 against ADOPT-12.** A todo list in `balka/` that ADOPT-12 moves, and `changes/todo.md`, are no longer conflicts by ADOPT-4's wording.
- **Scenario shape.** "Reader finds what the core holds" names version 1.1 and no longer asserts where Balka's records are; "Project receives the core" states that the records have moved first.

Not changed, for the owner to judge:

- **Records kept somewhere other than `balka/`.** ADOPT-12 says what happens to records under `balka/` and nothing about records elsewhere. Steppe's are under `balka/`.
- **Not in a clause.** That Balka's own records move, that Git keeps the history of moved files, and what the 1.1 release notes say are in this spec's Design and Verification, not in clauses.
- **Beyond the intent's words.** ADOPT-4 names a `changes/` that holds something else as a conflict, and ADOPT-12 moves a todo list along with the records.
- **A carried-over expectation.** "Project keeps its change records, in `changes/`" still checks the number of the next change, which happens after its When.

## Open questions

None.

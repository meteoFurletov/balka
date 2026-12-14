# Spec: Balka in projects — separate the core, adopt it, keep it current, and release 1.0

Author: Nikita Furletov. Date: 2026-12-14.

The problem and outcome are in [intent.md](intent.md). The guidance every project needs moves into one directory, the core, which reads correctly in whatever project holds it. A project takes the core in by an adoption procedure, takes a newer one by an update procedure, and changes the loop for itself in a file that updates leave alone. The core gets versions, and a version reaches projects only when Nikita authorizes its release. Balka's own repository becomes a project that uses the core like any other. The design is made against Steppe; Steppe's own move is a change in Steppe's repository.

## Vocabulary

In [`docs/product.md`](../../docs/product.md), all new: **core**, **core entry**, **standard path**, **loop rules**, **adopt**, **version** and **release notes**, **released version**, and **update**.

Build moves the concepts every project uses, these included, into the core's `docs/balka/concepts.md`. They are in `docs/product.md` now because Design writes terms there.

## Clauses

All are in [`docs/behavior.md`](../../docs/behavior.md).

### Added

- [Core](../../docs/behavior.md#core), a new feature. CORE-1 and CORE-2: what the core is and holds. CORE-3: the core entry. CORE-4 and CORE-5: standard paths, and nothing of Balka's own project in the core. CORE-6: Balka's repository uses the core as any project does. CORE-7: only Balka's repository changes the core. CORE-8 to CORE-10: a project's loop rules. CORE-11 and CORE-12: Balka's own loop rules.
- [Adopting](../../docs/behavior.md#adopting), a new feature. ADOPT-1 and ADOPT-2: one procedure, from a released version. ADOPT-3 and ADOPT-4: the report before writing, and conflicts. ADOPT-5: what the project receives. ADOPT-6 and ADOPT-7: what the project writes itself, and its root `AGENTS.md`. ADOPT-8 to ADOPT-10: reusing existing documents, their links, and existing rules that differ from the core. ADOPT-11 and ADOPT-12: existing scenarios and change records. ADOPT-13: documents the project lacks. ADOPT-14: running it again. ADOPT-15: the closing report.
- [Updating](../../docs/behavior.md#updating), a new feature. UPDATE-1 to UPDATE-3: which version a project has and what newer ones change. UPDATE-4 and UPDATE-5: what an update takes and replaces. UPDATE-6: an update that cannot be applied cleanly. UPDATE-7: what the release notes ask of a project. UPDATE-8: loop rules. UPDATE-9: the closing report.
- [Release](../../docs/behavior.md#release), a new feature. RELEASE-1 to RELEASE-3: the version and the release notes. RELEASE-4: what a released version is. RELEASE-5 to RELEASE-7: the release as a target of Balka's delivery procedure, its check, and its rollback.
- [DEPLOY-19 and DEPLOY-20](../../docs/behavior.md#deploy-stage): what happens when a release is not authorized, and how Deploy ends then. No clause said, and Balka's release meets the case as soon as Nikita says "later".

No `CORE`, `ADOPT`, `UPDATE`, or `RELEASE` ID was used before.

### Changed

- LOOP-1, LOOP-2, PLAN-1, PLAN-2, DESIGN-1, BUILD-1, TEST-1, TEST-42, DEPLOY-1, and MAINTAIN-1: the path `docs/loop/` becomes `docs/balka/loop/`, because the loop guidance moves into the core. Nothing else in them changes.
- DEPLOY-2 and MAINTAIN-2: the procedures are at `docs/deploy.md` and `docs/maintain.md`, where they said "in its `docs/`", because the core has to name them by a path that is the same in every project (CORE-4). An agent "reaches" them from root `AGENTS.md`, where they said root `AGENTS.md` routes to them, because the route now passes through the core entry.
- DEPLOY-5: Balka's delivery procedure names two targets, the branch `1.0` and the release. It said `1.0` was the one target.
- KNOW-3: root `AGENTS.md` sends every task to the core entry, which maps the work on a change, and maps the project's other work itself. It said root `AGENTS.md` maps each kind of work.

### Retired

None.

### Relied on, unchanged

DEPLOY-3, DEPLOY-4, and DEPLOY-8 to DEPLOY-18 for the release; MAINTAIN-8 and MAINTAIN-9, because Balka's maintenance procedure still names nothing to observe; PLAN-6 for the numbers of change records; DESIGN-2, DESIGN-4, DESIGN-10, and DESIGN-11, which ADOPT-11 and CORE-11 qualify for a project's existing scenarios and for Balka's terms; LOOP-12 and LOOP-24; KNOW-1, KNOW-2, KNOW-4, and KNOW-13.

## Scenarios

Balka has no scenario runner: **these scenarios have not been run**. They are Markdown checklists, walked through by hand.

### Added

- [`features/core.md`](../../features/core.md), 9 scenarios covering every Core clause.
- [`features/adopting.md`](../../features/adopting.md), 12 scenarios covering every Adopting clause.
- [`features/updating.md`](../../features/updating.md), 7 scenarios covering every Updating clause.
- [`features/release.md`](../../features/release.md), 7 scenarios covering every Release clause.
- In [`features/deploy-stage.md`](../../features/deploy-stage.md), "Release manager does not authorize the release", for DEPLOY-19 and DEPLOY-20.

### Changed

- In every scenario file, the expectations that name `docs/loop/...` name `docs/balka/loop/...`, because the guidance moves. Their promises are unchanged.
- In [`features/project-knowledge.md`](../../features/project-knowledge.md):
  - "Fresh agent looks up a term from `AGENTS.md`" finds "owner" in `docs/balka/concepts.md`, reached through the core entry, because the concepts move into the core.
  - "Reader finds a link in `AGENTS.md` instead of a copy" follows `AGENTS.md` to the core entry, which links to `docs/balka/project-knowledge.md`, because of the new KNOW-3.
  - "Reader opens the README as the front page" has a Given that `docs/product.md` says what Balka provides, because the vocabulary is no longer there. Its expectations are unchanged.
  - "Reader looks up exact behavior from the guidance" checks that `docs/product.md` points to the contract, where it checked `docs/project-knowledge.md`, because the core no longer links to Balka's clauses and scenarios (CORE-5).
- In `features/deploy-stage.md`, "Agent delivers a change to Balka" gains two Givens, that the change leaves `docs/balka/` as it is and that the version is released, because only then does the agent still ask nobody for a release authorization (RELEASE-5).

### Retired

None.

### Kept behavior

Every scenario in `features/` other than those named above describes behavior the change keeps: the loop itself does not change, only where its guidance lives. The scenarios for the release gate in `features/deploy-stage.md`, "Agent stops at the release gate", "Release manager authorizes the release", and "Agent brings a new revision to the release gate", cover what RELEASE-5 relies on. "Agent finishes a change to Balka at its delivery" in `features/maintain-stage.md` covers that Maintain still has nothing to do for a change to Balka.

LOOP-2 and PLAN-2 change and have no scenario; they had none before this change.

### What the scenarios freeze

- The core's directory, `docs/balka/`, and in it the paths `AGENTS.md`, `concepts.md`, `project-knowledge.md`, `loop/`, `adopt.md`, `update.md`, `VERSION`, and `release-notes.md`.
- The standard paths, and `docs/loop.md` for a project's loop rules.
- That root `AGENTS.md` holds no copy of the core's rules, so every task takes one more step, to the core entry.
- That the core cites no clause ID and no scenario of Balka's.
- That adoption and update take only a released version, and that the tag `v<version>` is what makes one.
- That adoption reports before it writes, leaves existing scenarios and change records untouched, and writes no clauses for existing scenarios.
- That an update refuses to replace a core that was edited in the project.
- That the version rises by a minor step in the commit that changes the core, and not while the version is unreleased.
- That a release tag is never moved or deleted.

They do not freeze the wording of the guidance or the procedures, the commands an agent uses to fetch Balka or compare directories, the layout of a report to the owner, the layout of `docs/loop.md` beyond naming the core document a rule replaces, or the layout of the release notes beyond a section for each version.

## Design

What Build plans against. All of it is Markdown and Git; there is no script.

### The core

`docs/balka/` in Balka's repository is the core, and its source. It holds:

- **`AGENTS.md`, the core entry.** "Where to start" for work on a change, taken from today's root `AGENTS.md`, with each route naming the core document and the project's document by its standard path; the route to adopting and updating; and the rules for every task that apply in any project. It tells the agent to read `docs/loop.md` before any work on a change, when the project has one, and that it applies where it differs from the core. It says that `docs/balka/` comes from Balka, is replaced by an update, and is not edited in a project.
- **`concepts.md`.** The Concepts section of today's `docs/product.md`, without what is true only of Balka's own project, such as that Balka has no scenario runner.
- **`loop/`.** Today's `docs/loop/`, moved with `git mv`: `AGENTS.md`, the six stage documents, and `verifier.md`.
- **`project-knowledge.md` and `piecemeal-growth.md`.** Moved from `docs/`.
- **`adopt.md`, `update.md`, `VERSION`, and `release-notes.md`.** New; below.

For the core to read correctly in any project (CORE-4, CORE-5):

- The citations of clause IDs, such as "(DESIGN-2)", and the sentences "The exact behavior is in the … clauses" come out of the guidance. They point to Balka's contract, which a project does not receive, and a project may use the same prefixes for its own clauses. Balka's clauses still name the guidance by path.
- "Balka's is `docs/deploy.md`" and "Balka's is `docs/maintain.md`" become the standard paths. "As Balka's own `features/` files do" in the Design guidance goes, since the block to copy shows the shape.
- "Balka does not check this" stays: it is about what Balka provides to every project.
- The link to the copy of the playbook in `docs/loop/AGENTS.md` becomes the link to the published article. The copy, `docs/ai-native-sdlc-playbook.md`, stays in Balka's `docs/` as Balka's own knowledge for work on the loop, and is not part of the core.

### Balka's own project

- **Root `AGENTS.md`.** What Balka is; a sentence sending every task to `docs/balka/AGENTS.md`; Balka's own routes, which are the playbook for work on the loop and `docs/product.md` for what Balka provides; Balka's own rules, which are the rule to keep Balka independent of the app, model, or harness, and that in this repository `docs/balka/` is the core's source and is changed through Balka's changes.
- **`docs/product.md`.** What Balka is and its current scope, with the core, adoption, update, and release in it. The vocabulary is a link to `docs/balka/concepts.md`.
- **`docs/loop.md` (new), Balka's loop rules (CORE-11).** A term every project uses goes into `docs/balka/concepts.md`, in place of `docs/product.md` in the Design guidance. A change that changes `docs/balka/` raises the version and writes its release notes in Build, as RELEASE-2 and RELEASE-3 say, and its plan names both.
- **`docs/behavior.md`, `features/`, `docs/deploy.md`, `docs/maintain.md`, `balka/`.** Stay where they are; they are at the standard paths already. `balka/AGENTS.md` stays as Balka's own note on its records.
- **`README.md`.** Links to `docs/balka/adopt.md` for a project that wants to adopt Balka, and its other links follow the moves.

Existing change records keep their links to the old paths, which will no longer resolve. They are records and are not rewritten.

### Adopting

`docs/balka/adopt.md` is one document an agent follows in the project's repository:

1. **Get Balka.** Clone Balka at its newest release tag into a temporary directory outside the project, with Git.
2. **Survey, read-only.** For `docs/balka/` and each standard path, find whether the project has nothing there, has what Balka keeps there, or has something else, which is a conflict. Find the documents the project already maintains that hold product knowledge, a delivery or maintenance procedure, or rules about how changes move. Report to the owner as ADOPT-3 says, and wait while a conflict is undecided.
3. **Take in the core.** Copy `docs/balka/` from the clone.
4. **Root `AGENTS.md`.** Add the sentence that sends every task to the core entry. The procedure gives the sentence to copy.
5. **The project's documents.** For each of `docs/product.md`, `docs/behavior.md`, `docs/deploy.md`, `docs/maintain.md`, and `balka/todo.md`: move what the project has, with `git mv` when a whole file moves, or write it from the project's files and the owner's answers. The procedure says what each holds by linking to the core document that defines it, and gives no template. For `docs/behavior.md` in a project with scenarios, it lists each existing feature with a link to its scenario file and no clauses (ADOPT-11).
6. **Rules that differ.** Ask the owner about each rule on how changes move that differs from the core, and write the ones kept into `docs/loop.md`.
7. **Links.** Update links to moved documents everywhere except the change records.
8. **Report** as ADOPT-15 says.

Each step first checks what is in place and skips it, which is what makes running it again safe (ADOPT-14). In a project that already lands its changes by a process, the adoption is carried as one of the project's changes, as Steppe's will be.

Against Steppe, this gives: `docs/estate.md` moves into `docs/product.md` (Names, Facts) and `docs/deploy.md` (How changes land); the fifteen `.feature` files and their step code stay and keep running, and `docs/behavior.md` lists them; `balka/001` to `balka/020` stay, with `R`-numbered requirements in their specs, and the next change is `021`; the rules in root `AGENTS.md` that changes land by pull request and that the agent merges its own pull request are the ones the owner is asked about; `docs/maintain.md` is written from Nikita's answers. What becomes of the plugin's block in `AGENTS.md`, `.claude/balka.json`, `REVIEW.md`, `balka/PROPOSALS.md`, and the hooks is for Steppe's migration intent, and the procedure says nothing about them.

### Updating

`docs/balka/update.md` is one document an agent follows in the project's repository:

1. **Get Balka** with its tags, into a temporary directory.
2. **Read the newer version's `update.md`** and follow it from here (UPDATE-4).
3. **Tell the owner** the project's version, the newer released versions, and what the release notes of each say (UPDATE-3). When asked only which Balka the project has, stop here.
4. **Compare** the project's `docs/balka/` with Balka's at the tag for the project's version, for example with `diff -r`. On any difference, report and stop (UPDATE-6).
5. **Replace** `docs/balka/` with the newer version's.
6. **Do what the release notes ask of a project**, version by version, reporting instead of overwriting (UPDATE-7), and name the loop rules to look at again (UPDATE-8).
7. **Report** as UPDATE-9 says.

### Versions and the release

- **`docs/balka/VERSION`** holds `1.0`. **`docs/balka/release-notes.md`** has a section for 1.0, which says that it is the first release and points to `adopt.md`.
- **`docs/deploy.md`** gains a second target, the release:
  - **Applies** when no tag `v<version>` exists at the origin for the version in the revision's `docs/balka/VERSION`.
  - **Release authorization.** Nikita Furletov. The agent asks him to authorize the release of that revision as that version, and shows the release notes for it. When he does not authorize it, Deploy ends for the change (DEPLOY-20), and the version waits: a later change to the core joins it (RELEASE-2), and the request is made again for that change's revision. Nikita can also ask for a release at any time, for the last `Accept build` revision on the working branch.
  - **Deliver.** `git tag -a v<version> <revision>`, then `git push origin v<version>`.
  - **Check.** `git ls-remote --tags origin v<version>` shows the tag on that revision.
  - **Roll back.** None: the tag stays, and a wrong version is corrected by a later one. When the push failed, nothing was released.
- **`docs/balka/loop/deploy-stage.md`** gains what DEPLOY-19 and DEPLOY-20 say.
- The working branch stays `1.0`. Tags are named `v<version>` so that `v1.0` and the branch `1.0` do not share a name.

This change is the first release: Build writes `VERSION` as `1.0`, and its Deploy asks Nikita to authorize `v1.0`.

## Delivery and maintenance

Delivery changes: `docs/deploy.md` gains the release as a second target, which needs Nikita's authorization. Maintenance does not change: `docs/maintain.md` still names nothing to observe, because nothing of Balka has run outside its repository, and a report from a project that Balka's guidance failed in use already starts an investigation.

## Out of scope

- Steppe's move to 1.0, which is Steppe's own change and starts with an intent in Steppe's repository.
- Sending a change made in a project back to Balka: [improvements from projects](../todo.md#other-work).
- [Controls](../todo.md#agent-development) that enforce what adoption and update promise, such as that nobody edits `docs/balka/` in a project. Until they exist these are instructions.
- [Verification tools](../todo.md#other-work), the [scenario runner](../todo.md#other-work), and [change state and continuation](../todo.md#other-work).
- A script for adopting or updating, a project whose records are not under `balka/`, taking any version but the newest, and major versions. Steppe needs none of them.
- Rewriting Balka's existing change records for the moved paths.

## Verification

- Walk through every scenario in the four new files, and the changed and added ones in `features/project-knowledge.md` and `features/deploy-stage.md`, by hand. Record the expectations checked and those left unchecked; none have been run.
- Check that every clause ID in a `Covers` line exists in `docs/behavior.md` and that each added clause is covered.
- Check the core by search: no clause ID, no link that leaves `docs/balka/` except to a standard path, and no fact about Balka's own project. Check that relative links in the changed Markdown resolve, and that nothing outside the change records still names `docs/loop/`, `docs/project-knowledge.md`, or `docs/piecemeal-growth.md`.
- Run `git diff --check`.
- Exercise the adoption with a fresh agent on a scratch copy of Steppe's repository, from Balka's README alone, taking the core from the built revision in place of a release tag, which does not exist until this change is released. Record what it reported, moved, wrote, and asked. Run the procedure a second time on the result and record that nothing changed. Nothing is pushed to Steppe.
- Exercise the update on that copy: check that it reports an edited core file and replaces nothing. An update between two released versions cannot be exercised until there is a second release, and is listed as unverified.
- Follow the route from Balka's root `AGENTS.md` through the core entry to a stage document, as an agent starting a stage would.

## Fresh-eyes check

An agent with no prior context compared the intent with the diff of `docs/product.md`, `docs/behavior.md`, and `features/`. The design now addresses these findings:

- **Existing scenarios against the Design clauses.** ADOPT-11 names the clauses it stands in place of, DESIGN-4, DESIGN-10, and DESIGN-11, and only for the scenarios a project had before adoption.
- **What a conflict is.** ADOPT-4 gives an example and says that the project's root `AGENTS.md`, README, existing scenarios, and existing records are not conflicts.
- **A release that is not authorized.** DEPLOY-19 was split: DEPLOY-19 separates an answer from silence, during which the agent still waits, and DEPLOY-20 ends Deploy and says Maintain follows as usual. "Does not ask again" is gone.
- **A target with nothing for a change.** RELEASE-5 says DEPLOY-15 then counts only the other target, and that the request shows the release notes.
- **`docs/balka/concepts.md`** is named in CORE-2 and CORE-11.
- **One rule in several clauses.** CORE-6 and ADOPT-7 refer to KNOW-3 for the root route, and KNOW-3 no longer has an unclear "itself".
- **An option nobody asked for.** ADOPT-2 and UPDATE-4 take the newest released version, with no other version on the owner's word.
- **Update's tools.** UPDATE-1 says updating needs only what adopting needs.
- **Scenario shape.** Covers lines now match what the expectations check, two scenarios lost a second action, and the definitions of the core, a released version, and an update in `docs/product.md` agree with their clauses.

Not changed, for the owner to judge:

- **An update that edits the project's files.** UPDATE-7 has the agent do what the release notes ask of a project, in the project's own documents. The intent says an update "replaces only what came from Balka". The clause reports instead of overwriting, but it is more than the intent's words.
- **Fixed file names.** DEPLOY-2 and MAINTAIN-2 now name `docs/deploy.md` and `docs/maintain.md` for every project, where they said "in its `docs/`".
- **DEPLOY-19 and DEPLOY-20 change Deploy for every project,** not only Balka's release.
- **`<major>.<minor>` with no rule for a major version** (RELEASE-1, RELEASE-2).
- **A waiting version.** While a version is unreleased, every later change to Balka comes to the release gate, including one that leaves the core as it is, because its revision holds the unreleased version.
- **LOOP-5 and LOOP-7** still say Deploy ends "as DEPLOY-15 says"; DEPLOY-20 qualifies DEPLOY-15 without changing them.
- **Compound clauses.** ADOPT-1, ADOPT-4, ADOPT-11, ADOPT-12, UPDATE-4, RELEASE-2, RELEASE-5, and CORE-7 each hold more than one sentence of requirement.
- **Not in a clause.** That Steppe's migration is Steppe's own change, that this change releases 1.0, that Balka's own records are not rewritten, and that the promises are instructions until controls exist are in this spec, not in clauses. MAINTAIN-8 keeps its wording, "nothing of Balka's runs".
- **Thin coverage.** No scenario shows the branch of UPDATE-6 where the project's version cannot be found, or an adoption whose conflict the owner has decided.

## Open questions

Asked in chat on 2026-12-14; the answers are recorded here when the owner gives them.

1. **Where the core lives.** `docs/balka/`, so that `tree docs` shows it and one directory is all an update replaces. The loop guidance moves from `docs/loop/` to `docs/balka/loop/`, which changes the path in ten clauses.
2. **Clause IDs in the guidance.** The core's guidance stops citing Balka's clause IDs and linking to Balka's contract, because a project does not receive them.
3. **A project's own loop rules.** One file, `docs/loop.md`, which applies in place of the core where they differ. Balka gets one too.
4. **Existing scenarios in an adopting project.** They stay as they are and stay the contract; `docs/behavior.md` lists the features without clauses until a change designs one.
5. **Versions and the release.** `docs/balka/VERSION` as `<major>.<minor>`, raised in Build by each change to the core; release notes in the core; a release is the tag `v<version>`. The working branch stays `1.0`, and `main` is left as it is.
6. **"Later" at the release gate.** Deploy ends for the change, and the version waits for the next request (DEPLOY-19, DEPLOY-20).
7. **What the release notes ask of a project.** The update does it in the project's files and reports instead of overwriting (UPDATE-7).

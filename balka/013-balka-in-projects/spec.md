# Spec: Balka in projects — separate the core, adopt it, keep it current, and release 1.0

Author: Nikita Furletov. Date: 2026-12-14.

The problem and outcome are in [intent.md](intent.md). The guidance every project needs moves into one directory, the core, which reads correctly in whatever project holds it. A project takes the core in by an adoption procedure, takes a newer one by an update procedure, and changes the loop for itself in a file that updates leave alone. The core gets versions, and a version reaches projects only when Nikita authorizes its release. Balka's own repository becomes a project that uses the core like any other. The design is made against Steppe; Steppe's own move is a change in Steppe's repository.

## Vocabulary

In [`docs/product.md`](../../docs/product.md), all new: **core**, **core entry**, **standard path**, **adopt**, **version** and **release notes**, **released version**, and **update**.

Build moves the concepts every project uses, these included, into the core's `balka/concepts.md`. They are in `docs/product.md` now because Design writes terms there.

## Clauses

All are in [`docs/behavior.md`](../../docs/behavior.md).

### Added

- [Core](../../docs/behavior.md#core), a new feature. CORE-1 and CORE-2: what the core is and holds. CORE-3: the core entry. CORE-4 and CORE-5: standard paths, and nothing of Balka's own project in the core. CORE-6: Balka's repository uses the core as any project does. CORE-7: only Balka's repository changes the core. CORE-8 to CORE-10: a project's own rules, in its own documents. CORE-11 and CORE-12: Balka's own rules.
- [Adopting](../../docs/behavior.md#adopting), a new feature. ADOPT-1 and ADOPT-2: one procedure, from a released version. ADOPT-3 and ADOPT-4: the report before writing, and conflicts. ADOPT-5: what the project receives. ADOPT-6, ADOPT-7, and ADOPT-17: what the project writes itself, and its short root `AGENTS.md`. ADOPT-8 to ADOPT-10: reusing existing documents, their links, and existing rules that differ from the core. ADOPT-11 and ADOPT-16: existing scenarios, usable or not. ADOPT-12: existing change records. ADOPT-13: documents the project lacks. ADOPT-14: running it again. ADOPT-15: the closing report.
- [Updating](../../docs/behavior.md#updating), a new feature. UPDATE-1 to UPDATE-3: which version a project has and what newer ones change. UPDATE-4 and UPDATE-5: what an update takes and replaces. UPDATE-6: an update that cannot be applied cleanly. UPDATE-7: what the release notes ask of a project. UPDATE-8: the closing report.
- [Release](../../docs/behavior.md#release), a new feature. RELEASE-1 to RELEASE-3: the version and the release notes. RELEASE-4: what a released version is. RELEASE-5 to RELEASE-7: the release as a target of Balka's delivery procedure, its check, and its rollback.

No `CORE`, `ADOPT`, `UPDATE`, or `RELEASE` ID was used before.

### Changed

- LOOP-1, LOOP-2, PLAN-1, PLAN-2, DESIGN-1, BUILD-1, TEST-1, TEST-42, DEPLOY-1, and MAINTAIN-1: the path `docs/loop/` becomes `balka/loop/`, because the loop guidance moves into the core. Nothing else in them changes.
- LOOP-12: accepted work is pushed where the project's documents say it goes, and the core names no branch and no way of landing work. It said "to the current working branch". The owner decided on 2026-12-14 that Balka should not tie a project to a working branch. DEPLOY-14, MAINTAIN-13, and MAINTAIN-27 refer to LOOP-12 where they repeated the phrase.
- DEPLOY-2 and MAINTAIN-2: the procedures are at `docs/deploy.md` and `docs/maintain.md`, where they said "in its `docs/`", because the core has to name them by a path that is the same in every project (CORE-4). An agent "reaches" them from root `AGENTS.md`, where they said root `AGENTS.md` routes to them, because the route now passes through the core entry.
- DEPLOY-5: Balka's delivery procedure names two targets, the branch `main` and the release. It said the branch `1.0` was the one target; the owner said on 2026-12-14 that `main` is the working branch.
- KNOW-3: root `AGENTS.md` is short. It says what the project is, how to find its documents, and where work on a change starts, and holds the few rules every task needs; everything else is in the document for its topic. It said root `AGENTS.md` maps each kind of work to its source. The owner asked on 2026-12-14 for a laconic `AGENTS.md` that keeps only Balka's core ideas and the way to find documents.

### Retired

None.

### Relied on, unchanged

DEPLOY-3, DEPLOY-4, and DEPLOY-8 to DEPLOY-18 for the release, with nothing added for a release that is not authorized, which the owner found self-explanatory; MAINTAIN-8 and MAINTAIN-9, because Balka's maintenance procedure still names nothing to observe; PLAN-6 for the numbers of change records; DESIGN-2, DESIGN-4, DESIGN-10, and DESIGN-11, which ADOPT-11 and CORE-11 qualify for a project's existing scenarios and for Balka's terms; LOOP-12 and LOOP-24; KNOW-1, KNOW-2, KNOW-4, and KNOW-13.

## Scenarios

Balka has no scenario runner: **these scenarios have not been run**. They are Markdown checklists, walked through by hand.

### Added

- [`features/core.md`](../../features/core.md), 9 scenarios covering every Core clause.
- [`features/adopting.md`](../../features/adopting.md), 14 scenarios covering every Adopting clause.
- [`features/updating.md`](../../features/updating.md), 5 scenarios covering every Updating clause.
- [`features/release.md`](../../features/release.md), 6 scenarios covering every Release clause.

### Changed

- In every scenario file, the expectations that name `docs/loop/...` name `balka/loop/...`, because the guidance moves. Their promises are unchanged.
- In [`features/project-knowledge.md`](../../features/project-knowledge.md):
  - "Fresh agent looks up a term from `AGENTS.md`" finds "owner" in `balka/concepts.md`, reached through the core entry, because the concepts move into the core.
  - "Reader finds a link in `AGENTS.md` instead of a copy" follows `AGENTS.md` to the core entry, which links to `balka/project-knowledge.md`, because of the new KNOW-3.
  - "Reader opens the README as the front page" has a Given that `docs/product.md` says what Balka provides, because the vocabulary is no longer there. Its expectations are unchanged.
  - "Reader looks up exact behavior from the guidance" checks that `docs/product.md` points to the contract, where it checked `docs/project-knowledge.md`, because the core no longer links to Balka's clauses and scenarios (CORE-5).
  - \"Agent treats a record as no evidence\" names the capability review at its new path, `balka/000-capability-review/capability-review.md`.
- In [`features/deploy-stage.md`](../../features/deploy-stage.md), "Agent delivers a change to Balka" gains two Givens, that the change leaves the core as it is and that the version is released, because only then does the agent still ask nobody for a release authorization (RELEASE-5). It names the branch `main` where it named `1.0`.
- In `features/deploy-stage.md` and [`features/maintain-stage.md`](../../features/maintain-stage.md), the three expectations that a commit is pushed \"to the current working branch\" say \"where the project's documents say accepted work goes\", following LOOP-12.

### Retired

None.

### Kept behavior

Every scenario in `features/` other than those named above describes behavior the change keeps: the loop itself does not change, only where its guidance lives. The scenarios for the release gate in `features/deploy-stage.md`, "Agent stops at the release gate", "Release manager authorizes the release", and "Agent brings a new revision to the release gate", cover what RELEASE-5 relies on. "Agent finishes a change to Balka at its delivery" in `features/maintain-stage.md` covers that Maintain still has nothing to do for a change to Balka.

LOOP-2 and PLAN-2 change and have no scenario; they had none before this change.

### What the scenarios freeze

- That the core is in `balka/`, next to the project's numbered change directories and `balka/todo.md`, and in it the paths `README.md`, `AGENTS.md`, `concepts.md`, `project-knowledge.md`, `loop/`, `adopt.md`, `update.md`, `VERSION`, and `release-notes.md`.
- The standard paths, and that a project's own rules need no special file.
- That root `AGENTS.md` is short and does not describe the stages, so work on a change takes one more step, to the core entry.
- That the core cites no clause ID and no scenario of Balka's.
- That adoption and update take only a released version, and that the tag `v<version>` is what makes one.
- That adoption reports before it writes, leaves usable scenarios and all change records untouched, writes no clauses for those scenarios, and asks the owner about scenarios that are not usable.
- That an update refuses to replace a core that was edited in the project.
- That the version rises by a minor step in the commit that changes the core, and not while the version is unreleased.
- That a release tag is never moved or deleted.

They do not freeze the wording of the guidance or the procedures, the commands an agent uses to fetch Balka or compare directories, the layout of a report to the owner, which document in `docs/` a project puts a rule in, how short "short" is, or the layout of the release notes beyond a section for each version.

## Design

What Build plans against. All of it is Markdown and Git; there is no script.

### The core

In Balka's repository, everything in `balka/` except the numbered change directories and `balka/todo.md` is the core, and its source. A project's `balka/` has the same layout, with its own change directories and `todo.md`. The core holds:

- **`README.md`.** What Balka is, what the directory holds, which parts are Balka's and which the project's, and where to start: the core entry for work, `adopt.md` and `update.md` for taking Balka in.

- **`AGENTS.md`, the core entry.** It replaces today's `balka/AGENTS.md`, whose note on change records it keeps. It holds "Where to start" for work on a change, taken from today's root `AGENTS.md`, with each route naming the core document and the project's document by its standard path; the route to adopting and updating; and the rules for work on a change that today's root `AGENTS.md` holds under "Every task" and that apply in any project. It says that what the project's own documents say applies where it differs from the core, that the core comes from Balka and is replaced by an update, and that it is not edited in a project.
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

- **Root `AGENTS.md`.** Laconic, in the shape of the owner's example: what Balka is in a line or two; how to find the documents (`tree docs`, then `docs/product.md` for what Balka provides, `docs/behavior.md` for the contract, and the playbook for work on the loop); `balka/AGENTS.md` for any work on a change; and the few rules every task needs: the contract changes only in Design, a question is not permission to change files, and Balka stays independent of the app, model, or harness. The rest of today's "Every task" moves to the core entry or to the document for its topic.
- **`docs/product.md`.** What Balka is and its current scope, with the core, adoption, update, and release in it. The vocabulary is a link to `balka/concepts.md`.
- **Balka's own rules (CORE-11, CORE-12).** `docs/product.md` says that a term every project uses goes into `balka/concepts.md`, in place of `docs/product.md` in the Design guidance. `docs/deploy.md` says that a change to the core raises the version and writes its release notes in Build, as RELEASE-2 and RELEASE-3 say, and that its plan names both. There is no `docs/loop.md`.
- **`docs/behavior.md`, `features/`, `docs/deploy.md`, `docs/maintain.md`, the change directories, and `balka/todo.md`.** Stay where they are; they are at the standard paths already.
- **`balka/capability-review.md`.** Moves with `git mv` to `balka/000-capability-review/capability-review.md`, so that Balka's own record is in a numbered directory and does not travel with the core. The links to it follow.
- **Root `README.md`.** Links to `balka/README.md` and to `balka/adopt.md` for a project that wants to adopt Balka, and its other links follow the moves.

Existing change records keep their links to the old paths, which will no longer resolve. They are records and are not rewritten.

### Adopting

`balka/adopt.md` is one document an agent follows in the project's repository:

1. **Get Balka.** Clone Balka at its newest release tag into a temporary directory outside the project, with Git.
2. **Survey, read-only.** For the core's files in `balka/` and each standard path, find whether the project has nothing there, has what Balka keeps there, or has something else, which is a conflict. Find the documents the project already maintains that hold product knowledge, a delivery or maintenance procedure, or rules about how changes move, and whether its scenarios are in a usable state (ADOPT-11, ADOPT-16). Report to the owner as ADOPT-3 says, and wait while a conflict is undecided.
3. **Take in the core.** Copy everything in the clone's `balka/` except its numbered directories and `todo.md`.
4. **Root `AGENTS.md`.** Add the short passage ADOPT-7 names, which the procedure gives to copy and adapt. Where the file holds more than a short route, propose to the owner what moves to `docs/` (ADOPT-17).
5. **The project's documents.** For each of `docs/product.md`, `docs/behavior.md`, `docs/deploy.md`, `docs/maintain.md`, and `balka/todo.md`: move what the project has, with `git mv` when a whole file moves, or write it from the project's files and the owner's answers. The procedure says what each holds by linking to the core document that defines it, and gives no template. For `docs/behavior.md` in a project with usable scenarios, it lists each existing feature with a link to its scenario file and no clauses (ADOPT-11).
6. **Rules that differ.** Ask the owner about each rule on how changes move that differs from the core, and keep the ones kept in the project's own documents (CORE-8).
7. **Links.** Update links to moved documents everywhere except the change records.
8. **Report** as ADOPT-15 says.

Each step first checks what is in place and skips it, which is what makes running it again safe (ADOPT-14). In a project that already lands its changes by a process, the adoption is carried as one of the project's changes, as Steppe's will be.

Against Steppe, this gives: `docs/estate.md` moves into `docs/product.md` (Names, Facts) and `docs/deploy.md` (How changes land); the fifteen `.feature` files and their step code stay and keep running, and `docs/behavior.md` lists them; `balka/001` to `balka/020` stay, with `R`-numbered requirements in their specs, and the next change is `021`; the rules in root `AGENTS.md` that changes land by pull request and that the agent merges its own pull request stay the project's, since the core names no way of landing work; root `AGENTS.md` loses the plugin's long block only by Steppe's own decision; `docs/maintain.md` is written from Nikita's answers. `balka/PROPOSALS.md` is reported as a conflict, since it is in `balka/` and is neither a change directory, `todo.md`, nor the core. What becomes of the plugin's block in `AGENTS.md`, `.claude/balka.json`, `REVIEW.md`, and the hooks is for Steppe's migration intent, and the procedure says nothing about them.

### Updating

`balka/update.md` is one document an agent follows in the project's repository:

1. **Get Balka** with its tags, into a temporary directory.
2. **Read the newer version's `update.md`** and follow it from here (UPDATE-4).
3. **Tell the owner** the project's version, the newer released versions, and what the release notes of each say (UPDATE-3). When asked only which Balka the project has, stop here.
4. **Compare** the project's core with Balka's at the tag for the project's version, for example with `diff -r`, leaving out the numbered directories and `todo.md`. On any difference, report and stop (UPDATE-6).
5. **Replace** the core with the newer version's, leaving the numbered directories and `todo.md`.
6. **Report what the release notes ask of a project**, version by version, without doing it (UPDATE-7).
7. **Report** as UPDATE-8 says.

### Versions and the release

- **`balka/VERSION`** holds `1.0`. **`balka/release-notes.md`** has a section for 1.0, which says that it is the first release and points to `adopt.md`.
- **`docs/deploy.md`** gains a second target, the release:
  - **Applies** when no tag `v<version>` exists at the origin for the version in the revision's `balka/VERSION`.
  - **Release authorization.** Nikita Furletov. The agent asks him to authorize the release of that revision as that version, and shows the release notes for it.
  - **Deliver.** `git tag -a v<version> <revision>`, then `git push origin v<version>`.
  - **Check.** `git ls-remote --tags origin v<version>` shows the tag on that revision.
  - **Roll back.** None: the tag stays, and a wrong version is corrected by a later one. When the push failed, nothing was released.
- Balka's accepted work goes to `main`: the first target in `docs/deploy.md` becomes `main`, with the same command, check, and rollback. `main` at the origin has to be brought up to `1.0` first, which is a fast-forward. Tags are named `v<version>`.

This change is the first release: Build writes `VERSION` as `1.0`, and its Deploy asks Nikita to authorize `v1.0`.

## Delivery and maintenance

Delivery changes: `docs/deploy.md` names `main` in place of `1.0`, and gains the release as a second target, which needs Nikita's authorization. Maintenance does not change: `docs/maintain.md` still names nothing to observe, because nothing of Balka has run outside its repository, and a report from a project that Balka's guidance failed in use already starts an investigation.

## Out of scope

- Steppe's move to 1.0, which is Steppe's own change and starts with an intent in Steppe's repository.
- Sending a change made in a project back to Balka: [improvements from projects](../todo.md#other-work).
- [Controls](../todo.md#agent-development) that enforce what adoption and update promise, such as that nobody edits the core in a project. Until they exist these are instructions.
- [Verification tools](../todo.md#other-work), the [scenario runner](../todo.md#other-work), and [change state and continuation](../todo.md#other-work).
- A script for adopting or updating, a project whose records are not under `balka/`, taking any version but the newest, and major versions. Steppe needs none of them.
- Rewriting Balka's existing change records for the moved paths.

## Verification

- Walk through every scenario in the four new files, and the changed ones in `features/project-knowledge.md` and `features/deploy-stage.md`, by hand. Record the expectations checked and those left unchecked; none have been run.
- Check that every clause ID in a `Covers` line exists in `docs/behavior.md` and that each added clause is covered.
- Check the core by search: no clause ID, no link that leaves the core except to a standard path, and no fact about Balka's own project. Check that relative links in the changed Markdown resolve, and that nothing outside the change records still names `docs/loop/`, `docs/project-knowledge.md`, or `docs/piecemeal-growth.md`.
- Run `git diff --check`.
- Exercise the adoption with a fresh agent on a scratch copy of Steppe's repository, from Balka's README alone, taking the core from the built revision in place of a release tag, which does not exist until this change is released. Record what it reported, moved, wrote, and asked. Run the procedure a second time on the result and record that nothing changed. Nothing is pushed to Steppe.
- Exercise the update on that copy: check that it reports an edited core file and replaces nothing. An update between two released versions cannot be exercised until there is a second release, and is listed as unverified.
- Follow the route from Balka's root `AGENTS.md` through the core entry to a stage document, as an agent starting a stage would.

## Fresh-eyes check

An agent with no prior context compared the intent with the diff of `docs/product.md`, `docs/behavior.md`, and `features/`. The design now addresses these findings:

- **Existing scenarios against the Design clauses.** ADOPT-11 names the clauses it stands in place of, DESIGN-4, DESIGN-10, and DESIGN-11, and only for the scenarios a project had before adoption.
- **What a conflict is.** ADOPT-4 gives an example and says that the project's root `AGENTS.md`, README, existing scenarios, and existing records are not conflicts.
- **A target with nothing for a change.** RELEASE-5 says DEPLOY-15 then counts only the other target, and that the request shows the release notes.
- **`balka/concepts.md`** is named in CORE-2 and CORE-11.
- **One rule in several clauses.** CORE-6 and ADOPT-7 refer to KNOW-3 for the root `AGENTS.md`.
- **An option nobody asked for.** ADOPT-2 and UPDATE-4 take the newest released version, with no other version on the owner's word.
- **Update's tools.** UPDATE-1 says updating needs only what adopting needs.
- **Scenario shape.** Covers lines now match what the expectations check, two scenarios lost a second action, and the definitions of the core, a released version, and an update in `docs/product.md` agree with their clauses.

Not changed, for the owner to judge:

- **Fixed file names.** DEPLOY-2 and MAINTAIN-2 now name `docs/deploy.md` and `docs/maintain.md` for every project, where they said "in its `docs/`".
- **`<major>.<minor>` with no rule for a major version** (RELEASE-1, RELEASE-2).
- **A waiting version.** While a version is unreleased, every later change to Balka comes to the release gate, including one that leaves the core as it is, because its revision holds the unreleased version.
- **Compound clauses.** ADOPT-1, ADOPT-4, ADOPT-11, ADOPT-12, UPDATE-4, RELEASE-2, RELEASE-5, and CORE-7 each hold more than one sentence of requirement.
- **Not in a clause.** That Steppe's migration is Steppe's own change, that this change releases 1.0, that Balka's own records are not rewritten, and that the promises are instructions until controls exist are in this spec, not in clauses. MAINTAIN-8 keeps its wording, "nothing of Balka's runs".
- **Thin coverage.** No scenario shows the branch of UPDATE-6 where the project's version cannot be found, an adoption whose conflict the owner has decided, or scenarios rewritten after the owner's decision under ADOPT-16.

## Open questions

The owner answered these in chat on 2026-12-14:

1. **Where the core lives.** In `balka/`, with a README that explains the whole directory, and the loop guidance in `balka/loop/`. The numbered change directories and `balka/todo.md` are the project's; everything else in `balka/` is the core (CORE-1).
2. **Clause IDs in the guidance.** The core's guidance stops citing Balka's clause IDs and linking to Balka's contract: the core has to explain itself without depending on anything outside it (CORE-5).
3. **Existing scenarios in an adopting project.** It depends on their state. Usable scenarios stay as they are (ADOPT-11). Where they are unstructured or missing, adoption brings the structure or writes the scenarios from scratch, on the owner's decision (ADOPT-16).
4. **Versions and branches.** `<major>.<minor>`. Balka's accepted work goes to `main` (DEPLOY-5), which was fast-forwarded to `1.0` at the origin on the owner's word. The core names no working branch: where accepted work lands is the project's to say (LOOP-12).
5. **A release that is not authorized.** No clause: it is self-explanatory. DEPLOY-19 and DEPLOY-20 were removed from the draft.
6. **What the release notes ask of a project.** The update reports it and changes nothing in the project's files (UPDATE-7).
7. **The capability review.** It moves to `balka/000-capability-review/`.

8. **A project's own rules, and root `AGENTS.md`.** Root `AGENTS.md` is laconic, like the example the owner gave: it keeps only Balka's core ideas and the way to find documents, and everything else is out of it (KNOW-3, ADOPT-7, ADOPT-17). A project's own rules follow the same rules as the rest of its knowledge: the few every task needs in root `AGENTS.md`, the rest in `docs/` (CORE-8). There is no `docs/loop.md`.

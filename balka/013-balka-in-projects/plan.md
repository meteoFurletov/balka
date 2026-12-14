# Plan: Balka in projects — separate the core, adopt it, keep it current, and release 1.0

Author: Nikita Furletov. Date: 2026-12-14.

This plan implements [spec.md](spec.md) for the problem and outcome in [intent.md](intent.md). The guidance every project needs moves into `balka/` as the core and is rewritten to read correctly in any project; the adoption and update procedures, the version, and the release notes are written; and Balka's own root `AGENTS.md`, README, `docs/product.md`, and `docs/deploy.md` are rewritten so that Balka's repository uses the core as any project does. All of it is Markdown and Git; there is no script.

## What the work proves

- The added clauses CORE-1 to CORE-12, ADOPT-1 to ADOPT-17, UPDATE-1 to UPDATE-8, and RELEASE-1 to RELEASE-7 in [`docs/behavior.md`](../../docs/behavior.md), with their scenarios in [`features/core.md`](../../features/core.md), [`features/adopting.md`](../../features/adopting.md), [`features/updating.md`](../../features/updating.md), and [`features/release.md`](../../features/release.md).
- The changed clauses LOOP-1, LOOP-2, LOOP-12, PLAN-1, PLAN-2, DESIGN-1, BUILD-1, TEST-1, TEST-42, DEPLOY-1, DEPLOY-2, DEPLOY-5, MAINTAIN-1, MAINTAIN-2, and KNOW-3, with the changed scenarios the spec lists in [`features/project-knowledge.md`](../../features/project-knowledge.md), [`features/deploy-stage.md`](../../features/deploy-stage.md), and [`features/maintain-stage.md`](../../features/maintain-stage.md).
- Every other scenario in `features/` describes behavior the change keeps.

Balka has no scenario runner, so the scenarios are walked through by hand and none is run. Design already wrote the clauses and the scenarios; Build edits neither, and no scenario file has an expected-to-fail marker to remove.

## Files that change

### Moved with `git mv`

- `docs/loop/` to `balka/loop/`: `AGENTS.md`, the six stage documents, and `verifier.md`.
- `docs/project-knowledge.md` to `balka/project-knowledge.md`.
- `docs/piecemeal-growth.md` to `balka/piecemeal-growth.md`.
- `balka/capability-review.md` to `balka/000-capability-review/capability-review.md`.

### Edited after the move, so that the core reads correctly in any project

In all eight files of `balka/loop/` and in `balka/project-knowledge.md`:

- Remove every citation of a clause ID, such as "(DESIGN-2)", and every sentence "The exact behavior is in the … clauses and …". Where a sentence only carried a citation, the sentence stays without it.
- Link texts `docs/loop/...` become `balka/loop/...`. Links to `docs/project-knowledge.md` and `docs/piecemeal-growth.md` become links to `balka/project-knowledge.md` and `balka/piecemeal-growth.md`. Links to the terms in `docs/product.md` become links to `balka/concepts.md`.
- Links to root `AGENTS.md`, `README.md`, `docs/product.md`, `docs/behavior.md`, `features/`, `docs/deploy.md`, `docs/maintain.md`, and `balka/todo.md` stay, with their relative targets corrected for the new location. They are standard paths and mean the project's own documents. Links to one of Balka's scenario files, such as `features/test-stage.md`, go with the sentences that held them.

In single files:

- **`balka/loop/AGENTS.md`.** The link to the copy of the playbook goes: the sentence names Anthropic's AI-native SDLC playbook without a link. "Push it to the current working branch" becomes "push it where the project's documents say accepted work goes", with a sentence that the core names no branch and no way of landing work (LOOP-12). "The project's procedures … live in its `docs/`" names `docs/deploy.md` and `docs/maintain.md`. "Balka does not check this" stays.
- **`balka/loop/deploy-stage.md` and `balka/loop/maintain-stage.md`.** "A project keeps its delivery procedure in its `docs/`, and its root `AGENTS.md` routes … to it. Balka's is …" becomes "A project keeps its delivery procedure in `docs/deploy.md`", and the same for `docs/maintain.md`. The three places that push a `Deliver`, `Observe`, or `Finding` commit "to the current working branch" push it as "Ending a stage" in `balka/loop/AGENTS.md` says.
- **`balka/loop/design-stage.md`.** "As Balka's own `features/` files do" goes. Step 1 still adds terms to the project's `docs/product.md`.
- **`balka/project-knowledge.md`.** "Where knowledge lives" describes root `AGENTS.md` as KNOW-3 does: short, what the project is, how to find its documents, the core entry for work on a change, and the few rules every task needs. `docs/loop/` leaves the entry for `docs/`. The entry for `balka/` says it holds the core, which comes from Balka and is not edited in a project, next to the project's change directories and `balka/todo.md`. The paragraph on shared operating rules says they are in the core and that a project's own choices are in its own documents.

### New in the core

- **`balka/README.md`.** What Balka is in a few lines; what the directory holds, file by file; that the numbered directories and `balka/todo.md` are the project's own and everything else is Balka's, replaced by an update and not edited in a project; where to start: `balka/AGENTS.md` for work on a change, `balka/adopt.md` to adopt, `balka/update.md` to tell the version or take a newer one. It gives no address for Balka's repository.
- **`balka/AGENTS.md`, the core entry.** It replaces today's file. It holds:
  - What the directory is: the core next to the project's change records. Today's note on records stays: a numbered directory is a record, not kept in sync and not evidence, opened only for work on that change or when asked.
  - That the core comes from Balka and is replaced by an update, that it is not edited in a project, and that where the project's own documents differ from the core they apply (CORE-7, CORE-9).
  - "Where to start", one route for each kind of work, naming the core document and the project's document by its standard path: a term, `balka/concepts.md`; editing documentation, `balka/project-knowledge.md`; designing or building anything, `balka/piecemeal-growth.md`; carrying a change between stages and accepting them, `balka/loop/AGENTS.md`; an intent, `balka/loop/plan-stage.md` and `balka/todo.md`; a design, `balka/loop/design-stage.md`, the change's intent, `docs/product.md`, `docs/behavior.md`, and `features/`; a plan or a build, `balka/loop/build-stage.md`, the change's intent, spec, and plan, `docs/behavior.md`, `features/`, and "Keeping it current"; verifying, `balka/loop/test-stage.md` with the same; delivering, `balka/loop/deploy-stage.md` and `docs/deploy.md`; observing or investigating, `balka/loop/maintain-stage.md` and `docs/maintain.md`; which Balka the project has, or taking a newer one, `balka/update.md`; adopting, `balka/adopt.md`.
  - The rules for work on a change, from today's "Every task" in root `AGENTS.md`: Git is the history and files are edited in place; acceptance is the owner's explicit decision in chat, recorded in Git, and authorizes committing and pushing the accepted work where the project's documents say it goes; the contract is fixed in Build and a change to it returns to Design; the smallest version, and added scope as an item in `balka/todo.md`; short messages to the owner and agreeing on a term; open questions asked in chat; and the owner's corrections applied and recorded in the project's own documents, root `AGENTS.md` or the document in `docs/` for the topic, never in an agent's private memory and never by editing the core.
- **`balka/concepts.md`.** The Concepts list of today's `docs/product.md`, unchanged in meaning, with its links pointing inside the core or to standard paths. The sentence "Balka has no scenario runner, so its scenarios are Markdown checklists, reviewed by hand" becomes a statement about any project without a runner.
- **`balka/adopt.md`.** The eight steps of the spec's "Adopting": get Balka's repository at its newest release tag into a temporary directory outside the project, from the address the agent was given or, when it has none, from the owner's answer, with `git clone --branch v<version>`, having found the newest tag with `git ls-remote --tags`; survey read-only and report as ADOPT-3 says, waiting while a conflict is undecided; copy the core; the short passage for root `AGENTS.md`, given as a block to copy and adapt, and the proposal for a long root `AGENTS.md`; the project's documents at the standard paths, each described by a link to the core document that defines it, with no template, and where accepted work goes written in `docs/deploy.md` or kept where the project already says it; rules that differ from the core; links; the closing report. It defines a conflict and a usable scenario as ADOPT-4 and ADOPT-11 do, without citing them, says that each step first checks what is in place, and says that a project that already lands its changes by a process carries the adoption as one of its changes. It names nothing of Steppe.
- **`balka/update.md`.** The seven steps of the spec's "Updating", with `diff -r` as the example comparison. It gets Balka's repository from the address the agent was given or, when it has none, from the owner's answer.
- **`balka/VERSION`.** The one line `1.0`.
- **`balka/release-notes.md`.** A section for 1.0: the first release; a project takes it by `balka/adopt.md`.

### Balka's own project

- **Root `AGENTS.md`.** Rewritten short: what Balka is; `tree docs`, then `docs/product.md` for what Balka provides, `docs/behavior.md` and `features/` for the contract, and `docs/ai-native-sdlc-playbook.md` before any work on the loop; `balka/AGENTS.md` for any work on a change, and that `balka/` is the core's source here, so a change to it is a change to Balka like any other; and the rules every task needs: the contract changes only in Design, a question is not permission to change files, and Balka stays independent of the app, model, or harness, with the repository's files enough to follow it.
- **`README.md`.** What Balka is, links to `balka/README.md` and `balka/adopt.md` for a project that wants to adopt it, to `docs/product.md`, `docs/behavior.md`, `docs/deploy.md`, and `docs/maintain.md`, and "start from `AGENTS.md`". The links to the moved documents go.
- **`docs/product.md`.** The Concepts section becomes a link to `balka/concepts.md`, with Balka's own rule that a term every project uses goes there (CORE-11). "Current scope" is rewritten for the new places and gains the core, adoption, update, and versions and the release. "Balka has no scenario runner and no checks or controls" stays here. "Contract and documentation" stays, with its link to the reporting rule now `balka/project-knowledge.md`.
- **`docs/deploy.md`.** Rewritten for two targets. `main`: the same command, check, and rollback as today's `1.0`, with the branch name changed; it also says that Balka's accepted work is pushed to `main`, which is what LOOP-12 asks a project's documents to say. The release: applies, release authorization, deliver, check, and roll back, as the spec's "Versions and the release" gives them. It says that a change to the core raises the version and writes its release notes in Build, and that its plan names both (CORE-12). Links follow the moves.
- **`docs/maintain.md`.** Its three links to the Maintain guidance follow the move. Nothing else changes.
- **`balka/todo.md`.** Its links to the capability review and to the Plan guidance follow the moves.
- **`balka/013-balka-in-projects/plan.md`.** Departures and evidence.

### Not changed

`docs/behavior.md`, every file in `features/`, `docs/ai-native-sdlc-playbook.md`, `LICENSE`, and every other change directory. The existing records keep their links to the old paths, which stop resolving. The branch `1.0` at the origin is left as it is; `main` is already ahead of it.

## Affected documents

Every document this change touches is listed above; the change is its documents. The claims to check against their sources are: the routes in root `AGENTS.md` and the core entry, against the files they name; `docs/product.md` "Current scope", against the repository; `docs/deploy.md`, against DEPLOY-5 and RELEASE-4 to RELEASE-7 and against the origin; `balka/adopt.md` and `balka/update.md`, against the Adopting and Updating clauses; and `balka/concepts.md`, against the definitions Design accepted in `docs/product.md`.

## Delivery and maintenance

Delivery changes, as the spec says: `docs/deploy.md` names `main` in place of `1.0` and gains the release as a second target, which needs Nikita Furletov's authorization. This change writes `balka/VERSION` as `1.0`, and no tag `v1.0` exists at the origin, so its own Deploy delivers to `main` and then asks Nikita to authorize the release of the `Accept build` revision as `v1.0`. Maintenance does not change: `docs/maintain.md` still names nothing to observe.

## Order of work

1. The four moves, with no edits, so that Git records them as renames.
2. The edits to `balka/loop/`, `balka/project-knowledge.md`, and `balka/piecemeal-growth.md`.
3. `balka/concepts.md`, then `docs/product.md`.
4. `balka/AGENTS.md`, `balka/README.md`, then root `AGENTS.md` and `README.md`.
5. `balka/VERSION`, `balka/release-notes.md`, and `docs/deploy.md`; the links in `docs/maintain.md` and `balka/todo.md`.
6. `balka/adopt.md` and `balka/update.md`.
7. The searches and the walk-through under "Verification".
8. The adoption and update exercises on a scratch copy of Steppe, fixing what they show in the procedures and exercising again.
9. Evidence into this plan, then a verifier, as `balka/loop/test-stage.md` says.

Nothing is committed before the owner accepts the built change; the moves, the edits, and this plan go into the one `Accept build` commit, which is also the commit that holds `VERSION` (RELEASE-2).

## Verification

- `git diff --check`.
- Links: for every Markdown file outside the numbered change directories, each relative link target resolves, checked with a shell loop over `grep -o` output whose command is recorded in "Evidence".
- The core, by search over `balka/` without the numbered directories and `todo.md`:
  - `grep -rnE '\b(LOOP|PLAN|DESIGN|BUILD|TEST|DEPLOY|MAINTAIN|KNOW|KEEP|CORE|ADOPT|UPDATE|RELEASE)-[0-9]+'` finds nothing;
  - every relative link stays inside the core or goes to a standard path, and `grep -rn 'https\?://'` finds nothing;
  - `grep -rn 'Nikita\|Steppe\|capability-review\|ai-native-sdlc-playbook.md\|balka/0'` finds nothing, and no target `main` or `1.0` branch is named.
- `grep -rn 'docs/loop\|docs/project-knowledge\|docs/piecemeal-growth\|balka/capability-review'` over the repository without the numbered change directories finds nothing.
- Every clause ID in a `Covers` line of `features/` exists in `docs/behavior.md`, and every added clause is in one.
- `git status` shows the moved files as renames, and `git diff` shows no change in `docs/behavior.md` or `features/`.
- `cat balka/VERSION` prints `1.0`, and `git ls-remote --tags origin v1.0` prints nothing.
- Walk through by hand every scenario in the four new files and the changed ones in `features/project-knowledge.md`, `features/deploy-stage.md`, and `features/maintain-stage.md`, recording each expectation as checked against a file, checked in the exercise, or unchecked.
- The route: from root `AGENTS.md` through `balka/AGENTS.md` to each stage document and the project document it names.
- The adoption exercise. Copy Steppe's repository, without `node_modules`, `dist`, and `test-results`, to a scratch directory outside both repositories. Start a fresh agent with Balka's README as its only instruction and the task to adopt Balka in that copy, taking the core from Balka's working directory in place of the tag `v1.0`, which does not exist yet, and with the builder answering as the owner only what Steppe's files do not say. Record what it reported, moved, wrote, and asked, and compare the copy's core with Balka's by `diff -r`. Then a second fresh agent follows the procedure again on the result; record that `git status` in the copy shows no new change. Nothing is pushed to Steppe, and Steppe's checkout is not touched.
- The update exercise on that copy: edit one core file, start a fresh agent asked to update, and record that it reports the difference and replaces nothing.

Unverified, and listed as such: an adoption from a release tag, an update between two released versions, and the release itself, which need the tag `v1.0` or a second release.

## Risks and rollback

- **Links that stop resolving.** The moves break links in the existing records by design. The link check covers everything else.
- **The core still says something only true of Balka.** The searches catch names and IDs, not meaning; the walk-through of "Reader checks that the core reads the same in any project" and the adoption exercise are the checks for meaning.
- **No address for Balka in the core.** A project's agent asked to update has to be told where Balka's repository is, or ask. The update exercise shows whether that works.
- **Root `AGENTS.md` loses rules.** Every rule in today's "Every task" has a named destination above; the walk-through checks each one is reachable.
- **The exercise is an agent's behavior once.** It shows that the procedure can be followed, not that every agent will follow it.
- **Rollback.** Before acceptance, `git restore` and `git clean` on the working tree. After delivery to `main`, `git revert` of the `Accept build` commit, as `docs/deploy.md` says. The revert leaves the clauses and scenarios, which the `Accept design` commit holds, so the guidance would again be at the old paths while the contract names the new ones, until a fixed build follows. Once `v1.0` is pushed, the tag stays and a correction is 1.1.

## Alternatives considered

- **Copy the guidance into `balka/` and keep `docs/loop/` for Balka.** Two copies to keep the same; the spec says Balka uses the core as any project does.
- **Keep clause citations in the core and tell projects to ignore them.** The owner decided the core explains itself without Balka's contract.
- **A script for the link and core checks.** The spec says there is no script, and the checks are a few `grep` commands; [verification tools](../todo.md#other-work) is the work that would add one.
- **Commit the moves first, separately.** It would put unaccepted work on `main`. Git detects the renames inside one commit as long as the moved files keep most of their text, which they do.
- **Exercise the adoption from a local tag `v1.0`.** A local tag on an uncommitted tree is not possible, and a tag on a scratch commit would not be the released revision. Taking the core from the working directory is what the spec names.

## Open questions

The owner answered in chat on 2026-12-14:

1. **URLs in the core.** The core holds none: not the address of Balka's repository and not the link to the published playbook, which the spec's design named for `balka/loop/AGENTS.md`. Balka's root `README.md` and `docs/product.md`, outside the core, keep their link to the published playbook.

## Departures

- **`balka/concepts.md`: the example clause ID.** The definition of a clause gave `LOOP-3` as its example, which is one of Balka's clause IDs. In the core it is `IMPORT-3`, the example prefix the Design guidance uses.
- **`balka/loop/plan-stage.md`: no link to `balka/`.** The link from "a directory under `balka/`" to the directory is plain text, since the directory as a whole is not a standard path.
- **`balka/project-knowledge.md`: `docs/` is not linked** for the same reason; it links `docs/product.md`, `docs/deploy.md`, and `docs/maintain.md`.
- **`balka/adopt.md`: a second run asks again about kept rules.** The second adoption pass asked the owner again about rules the owner had already kept. A paragraph added to step 6 to stop that, "when the core was in place before you started, the differing rules are kept", was taken out again after the first verifier showed that it also skips the questions when an adoption is finished after an interruption. The procedure now does what the Adopting clauses say and no more: it asks about each difference. Telling a kept rule from an undecided one needs a rule the contract does not have, which is a question for Design.
- **`balka/adopt.md` step 3 creates `balka/`.** The example gained `mkdir -p <project>/balka`, since the copy goes wrong in a project that has no `balka/` yet.
- **`docs/deploy.md`: the release check.** The spec's design gives `git ls-remote --tags origin v<version>`. For the annotated tag that the deliver command creates, that prints the tag object and not the revision, so the check is `git ls-remote --tags origin 'v<version>^{}'`.
- **`docs/deploy.md`: three more differences from the spec's wording of the targets.** The release's deliver command carries `-m "Balka <version>"`, because `git tag -a` without a message opens an editor. "Applies" names the command that shows it, `git ls-remote --tags origin v<version>`. The check for `main` drops the old sentence about naming the branch in the fetch, which was about a clone that does not track `1.0`; the commands are the same.
- **`balka/loop/test-stage.md` is not recorded as a rename.** The plan said Git detects every move as a rename inside the one commit. Removing the citations took this file to 49% similarity with `docs/loop/test-stage.md`, just under Git's default, so the commit shows it as deleted and added; `git log --follow -M40%` still follows it. The other ten moves are renames.
- **`docs/maintain.md` has two links to the Maintain guidance, not three** as "Files that change" says. Both follow the move.
- **`balka/project-knowledge.md` no longer says "Propose broadly useful improvements to Balka."** How a project sends an improvement is the todo item the intent leaves out, so the core does not promise it.
- **The update was exercised more widely than planned.** A scratch copy of Balka's working tree, in a temporary Git repository with the tags `v1.0` and `v1.1` and an untagged 1.2, stood in for the origin. This let the update run as written, including one clean update. The scratch tags are not releases.
- **`README.md` does not link to the copy of the playbook.** It links the published article, as before; root `AGENTS.md` and `docs/product.md` link the copy.

## Evidence

Build's own checks, run on the working tree on 2026-12-14 before the verifier. No scenario was run: Balka has no runner.

### Commands

- `git diff --check`: no output.
- Links: a Python loop over every `](target)` in the Markdown files outside the numbered change directories, resolving each relative target. Every target exists except four inside the block to copy in `balka/adopt.md`, which are relative to a project's root `AGENTS.md`, where the passage goes. No file of the core links outside the core except to root `AGENTS.md`, `README.md`, `docs/product.md`, `docs/behavior.md`, `features/`, `docs/deploy.md`, `docs/maintain.md`, and `balka/todo.md`, and none links to a URL or to a numbered directory.
- `grep -rnE '\b(LOOP|PLAN|DESIGN|BUILD|TEST|DEPLOY|MAINTAIN|KNOW|KEEP|CORE|ADOPT|UPDATE|RELEASE)-[0-9]+'` over the core: no output.
- ``grep -rnE 'https?://|Nikita|Steppe|capability-review|ai-native-sdlc-playbook\.md|balka/0|`main`|`1\.0`'`` over the core: no output.
- `grep -rnE 'docs/loop|docs/project-knowledge|docs/piecemeal-growth|balka/capability-review'` over the repository without `.git` and the numbered change directories: no output.
- Coverage: every ID in a `Covers` line of `features/` is a clause in `docs/behavior.md`, and each of the 44 added clauses is in a `Covers` line.
- `git diff -M --name-status` against the `Accept plan` commit: ten moves show as renames, and `balka/loop/test-stage.md` as added with `docs/loop/test-stage.md` deleted; see the departure. `git diff --stat -- docs/behavior.md features`: no output.
- `cat balka/VERSION`: `1.0`. `git ls-remote --tags origin v1.0`: no output, so 1.0 is not released.

### Scenarios walked through by hand

Checked against the files:

- `features/core.md`: "Reader finds what the core holds", "Reader checks that the core reads the same in any project", "Agent works on a change to Balka itself", "Reader tells Balka's rules from the project's", and "Agent adds a term every project uses to Balka": every expectation.
- `features/project-knowledge.md`: the five changed scenarios, every expectation that names a file. The expectations about what a fresh agent answers were not exercised.
- `features/deploy-stage.md`, "Agent delivers a change to Balka", and `features/release.md`: `docs/deploy.md` names `main` and the release with the command, check, rollback, and authorization the scenarios describe.
- `features/adopting.md`, "Agent finds how to adopt Balka": the root README links to `balka/README.md` and `balka/adopt.md`.

Checked in the exercises below: `features/core.md`, "Agent in a project starts a stage from the root" and "Reader opens a project's root `AGENTS.md`", as far as the route in the adopted copy; `features/adopting.md`, all scenarios except those listed as unchecked; `features/updating.md`, all five.

Unchecked:

- `features/core.md`, "Agent in a project is asked to change a rule of the loop" and "Agent follows a project rule that differs from the core": no agent was given such a task.
- `features/adopting.md`: "Agent meets a conflict" with a `docs/behavior.md` that is not a contract, and "Agent finds scenarios that cannot serve as a contract": Steppe has neither. "Agent finds how to adopt Balka", the expectations about the tag `v1.0`: no tag exists.
- `features/release.md`: every expectation about what an agent does at a release; no release has been made.
- Every scenario the change keeps, in the other feature files.

### The adoption exercise

A copy of Steppe's repository at `5de7350`, without `node_modules`, `dist`, and `test-results` and with its remote removed, in a temporary directory. A fresh agent was given Balka's README as its start and the task to adopt Balka in the copy, with Balka's working tree standing in for the clone at `v1.0`. The builder answered as the owner.

- **Before writing.** The agent stopped with the copy unchanged and reported: the core at 1.0 to be received; `docs/estate.md` to become `docs/product.md` and, for "How changes land", `docs/deploy.md`; `balka/PROPOSALS.md` as a conflict; the fifteen `.feature` files as usable by reading, which it could not run; what `docs/deploy.md`, `docs/maintain.md`, and `balka/todo.md` still needed from the owner; a proposal to replace the plugin's block in root `AGENTS.md`; and eight rules that differ from the core, each to keep or drop.
- **After the answers.** `diff -r -x '[0-9][0-9][0-9]-*' -x todo.md` between Balka's `balka/` and the copy's: no output. `git status -s -- 'balka/0*'`: nothing, so the twenty records are untouched. `docs/estate.md` was moved with `git mv` to `docs/product.md`, and its delivery section to a new `docs/deploy.md`; `balka/PROPOSALS.md` went to `docs/proposals.md` on the owner's answer. It wrote `docs/behavior.md` with fifteen headings, each linking to its scenario file, and no clauses; `docs/maintain.md` from the answers; and an empty `balka/todo.md`. Root `AGENTS.md` kept its introduction, commands, and rules and gained the passage. Links were updated in the README, one code comment, and the Copilot instructions.
- **The closing report** named the version, what moved, what was written, and three things left open, each marked "Not decided yet" in the documents: the delivery check, where `Deliver` and `Observe` commits go in a project that lands by pull request, and who triages.
- **Second pass, a fresh agent.** It found everything in place and changed one file, `.claude/balka.json`, whose two paths to `docs/estate.md` the first pass had left on the owner's word. It also asked again about the rules the owner had already kept; see the departure above.
- **Third pass, a fresh agent, with the paragraph that was later removed.** `git status -s` in the copy: no output. It reported everything in place and repeated the three open questions. It asked about no kept rule, which the procedure as built no longer ensures.

Not shown by the exercise: the scenarios in the copy were never run, since the machine has no Node; and Steppe's real checkout was not touched.

### The update exercise

Against the scratch origin with `v1.0`, `v1.1`, and an untagged 1.2, two fresh agents each started from the adopted copy's root `AGENTS.md` with the task to update.

- **An edited core.** One line was added to `balka/loop/build-stage.md` in the copy. The agent reported 1.0, the newer 1.1, and its release notes, showed the difference in that file, and replaced nothing; `balka/VERSION` stayed `1.0`.
- **A clean core.** The agent replaced the core with that of `v1.1`: three files changed, one removed, and one added, with nothing outside the core touched. It did not take the untagged 1.2, and it reported what 1.1's release notes ask of the project without editing `docs/deploy.md`.

### After the first verifier

The release check was run on a scratch repository with an annotated tag: `git ls-remote --tags <origin> 'v1.0^{}'` printed one line starting with the tagged commit. The copy in step 3 of `balka/adopt.md` was run into a directory with no `balka/`, and the comparison showed no difference.

### After the second verifier

`balka/adopt.md` did not tell the agent to report the documents it found in place. The report in step 2 and the closing report in step 8 now name them. No exercise was repeated for this.

### After the third verifier

Step 2 of `balka/adopt.md` named a conflict only at the five documents and in `balka/`. It now names `features/` too, as the Adopting clauses do. The plan's line on `docs/maintain.md`, corrected in place after the second verifier, is restored and the correction is under "Departures".

### After the fourth verifier

Its one finding was that the `-m` on the release's deliver command was not recorded as a departure. It is recorded now, with two smaller differences of the same kind. No file but this plan changed.

### Could not run

- An adoption from a real release tag, an update between two real releases, and the release itself: the tag `v1.0` does not exist until this change is released.

### The verifier's last report

Five verifiers ran, each in a fresh context. The first four reported findings, which the sections above and "Departures" record; no finding came back after it was fixed. The fifth reported:

- **Ran.** `git diff --check`; `git diff -M --name-status` and `git diff --stat` against the `Accept plan` commit; `git ls-remote` for the origin's tags and branches; its own link and anchor check over the Markdown outside the numbered directories; searches of the core for clause IDs, URLs, names, branches, and scenario files; the search of the repository for the old paths; the coverage check; a word diff of each moved document against its old text; and the Git commands of `docs/deploy.md`, `balka/adopt.md`, and `balka/update.md` on a scratch origin with scratch tags.
- **Saw.** No whitespace errors. Ten renames, with `balka/loop/test-stage.md` added and deleted as the departure says. `docs/behavior.md` and `features/` unchanged. `balka/VERSION` is `1.0`, and the origin has no tags. Every link resolves except the four in the block to copy in `balka/adopt.md` and two anchors in `docs/ai-native-sdlc-playbook.md`, which this change does not touch. The core cites no clause ID but the example `IMPORT-3`, holds no URL, and links outside itself only to standard paths. All 44 added clauses are covered. The moved guidance differs from its old text only as the plan lists. The release check with `'v<version>^{}'` printed the tagged revision; the adoption copy and the update's comparison and replacement behaved as the procedures say.
- **Walked through by hand, not run.** The file-checkable expectations of `features/core.md`, the five changed scenarios of `features/project-knowledge.md`, the changed expectations of `features/deploy-stage.md`, `features/release.md` against `docs/deploy.md`, and `features/adopting.md` and `features/updating.md` clause by clause against the two procedures.
- **Does not match the plan.** Nothing; every difference it saw is under "Departures".
- **For Design or Plan.** Nothing. It noted, not as findings: `balka/adopt.md` has no step for a project without a README, which ADOPT-6 lists among the documents a project writes; and a second adoption run asks again about kept rules, as the departure says.
- **Unverified.** Every expectation about what an agent says or does, since it started no agents and read Build's exercises without repeating them; an adoption from a real release tag, an update between two real releases, and the release itself; the scenarios the change keeps in the other feature files.

It ended with "Nothing open."

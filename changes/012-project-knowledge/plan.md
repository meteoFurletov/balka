# Plan: Make project knowledge discoverable and keep it current

Author: Nikita Furletov. Date: 2026-12-04.

Implements [spec.md](spec.md) for [intent.md](intent.md). The scenarios in [`features/project-knowledge.feature`](../../features/project-knowledge.feature) and [`features/knowledge-through-a-change.feature`](../../features/knowledge-through-a-change.feature) are the contract; Build does not change them.

The owner wants Balka's own documentation to follow the shape of a reference project they are replicating. This plan adopts that project's conventions wherever the accepted scenarios allow, written in Balka's own words. Divergences that would change the scenarios or accepted intents stay as they are; they are listed under "Not aligned in this change".

## Files that change

- `docs/product.md` (new): what Balka is for and who uses it, its concepts as a list of bold terms, its current scope, and how the contract relates to the documentation and the work.
  - The concepts are owner, change, intent, spec, scenario, binding, plan, stage, acceptance, record, and evidence (verified, delivered, observed).
  - The current scope describes only what Balka provides now: the entry route, the rules in `AGENTS.md`, the documentation in `docs/`, and the change records.
  - It names the six loop stages and says their guidance is not built yet. The stage intents under `balka/` record what each stage is meant to do. There is no per-intent status list, and no stage's work is described.
  - The contract section says that the accepted scenarios in `features/` are the precise behavior and that this document does not restate them. Differences between the scenarios, the documentation, and the work need the owner's decision; nobody silently changes one to match another.
- `docs/project-knowledge.md` (new): the knowledge rules in three parts: where knowledge lives, writing it, and keeping it current. The last part covers writing `plan.md`, building, verifying, and reporting contradictions. It refers to both feature files for exact behavior.
- `docs/piecemeal-growth.md` (new, requested by the owner after the spec was accepted): design from forces that exist now. These are the accepted scenarios, the current way of working, and failures that have actually happened. Keep guidance, rules, controls, and documents as narrow as the present need. Make assumptions explicit, repair locally when new pressure appears, and generalize only once real cases show what the generalization must support. Protect real boundaries such as acceptance, authority, and data. It applies to intents, specs, guidance, and implementation alike.
- `AGENTS.md`: rewritten as a short entry in plain paragraphs, not a long rule list. It covers:
  - what Balka is;
  - progressive disclosure: at the start, list the files in `docs/` with whatever the harness provides, then read the document named for the task;
  - where to start by kind of work;
  - rules for every task.
- `balka/AGENTS.md` (new): a short marker for agents that list or enter `balka/`. Each change directory is a record that is not kept in sync with the project. Open one only when working on that change or when explicitly asked. Current knowledge is in `docs/`, `todo.md` is current planning, and `capability-review.md` is a record.
- `README.md`: rewritten as the front page, with three parts:
  - Balka in a few lines;
  - a "Development" section on how to work on Balka: start from `AGENTS.md`, changes go through the loop as change directories under `balka/`, and `git diff --check` runs before a commit;
  - Markdown links into `docs/` for human readers.
  
  It holds no vocabulary and no per-intent paragraphs.
- `balka/todo.md`: one new item, "Requirement references".
  - Today, requirements stay in each change's `spec.md`, and scenario tags such as `@R1` name them. Tags from different changes collide.
  - Make the references more specific, for example by naming the change in the tag, rather than collecting the requirements into one contract file.
  - This changes accepted feature files and the Design contract, so it needs its own intent.
- `balka/012-project-knowledge/plan.md`: departures recorded after Build.

### Documents this change affects

`README.md` and `AGENTS.md` state facts this change moves, and both are rewritten. `balka/todo.md` gains one item. No other current document is affected:

- `balka/todo.md` links to the authorship rule in `AGENTS.md`. That rule stays in `AGENTS.md`, so the link stays correct.
- The intents under `balka/` that describe `AGENTS.md` or `README.md`, such as 003 and 009, are records and are not updated.

## Conventions adopted from the reference project

Each convention is rewritten in Balka's terms. No file is copied.

- Documents refer to repository files by path, as the spec's design says. In `AGENTS.md`, `balka/AGENTS.md`, `docs/`, and the README, each reference is a Markdown link whose visible text is the path from the repository root, for example [`docs/product.md`](../../docs/product.md). The link target is written relative to the file that contains it. A reader can see the path and click it, and the scenarios' "links to" holds under any reading. Change records keep their existing links.
- New rules in "Writing it", alongside the spec's rules:
  - Document only what would surprise an experienced engineer new to the project.
  - When asked to update documentation, bring it in line with the project: remove stale and obvious content.
  - Use descriptive filenames, made of lowercase words separated by hyphens. Keep conventional names such as `README.md` and `AGENTS.md`.
  - Assume the reader can search and follow references.
  - Don't hard-wrap lines.
  - Use no tables unless asked.
- The contract rule in `AGENTS.md` adds one point: whoever proposes a scenario says what behavior it would freeze and how it would couple to the implementation.
- "Questions are not permission to change files" becomes an every-task rule.

## Not aligned in this change

The owner decided to keep these as they are:

- **File names:** the reference project keeps its writing rules in a working-modes folder with underscore filenames. The scenarios fix `docs/project-knowledge.md`, and Balka's names use hyphens.
- **Records location:** change records stay in `balka/` change directories, as intents 009 and 012 define, rather than moving to a separate records folder. `balka/AGENTS.md` marks them instead.
- **Contract document:** requirements stay in each change's spec, not in one maintained contract file. The "Requirement references" item in `balka/todo.md` covers the tag collisions.
- **Discovery command:** the reference project runs a fixed command to see the documentation tree. The intent forbids requiring a particular discovery command, so `AGENTS.md` says to list `docs/` with whatever the harness provides.

## Where AGENTS.md routes

The spec names four kinds of work: drafting or revising an intent, writing a spec, editing documentation, and checking what exists versus what is only planned. This plan adds a fifth: planning, building, or verifying a change. R8 requires the verifier to reach affected guidance from `AGENTS.md`, and the "Keeping it current" part of `docs/project-knowledge.md` is that guidance. All design and build work also reads `docs/piecemeal-growth.md`.

- **Drafting or revising an intent:** the intent rules kept in `AGENTS.md`, plus `balka/todo.md`.
- **Writing or revising a spec:** that change's own `intent.md`. The contract rule under every-task rules applies. The route does not send the agent to the Design intents 004 and 010; that would break the scenario "Open a change's records when working on it". Their requirements reach the agent through the contract rule until Design guidance exists.
- **Editing documentation:** `docs/project-knowledge.md`.
- **Checking what exists versus what is only planned:** `docs/product.md`.
- **Planning, building, or verifying a change:** the change's own records and `features/` files, plus "Keeping it current" in `docs/project-knowledge.md`.

## Where each current AGENTS.md rule goes

- **Every task (stays in `AGENTS.md`):**
  - Harness independence, with no client-specific support lists.
  - Repository files are enough to follow Balka; tools may simplify access.
  - Git is the history; edit in place, and never delete, recreate, or rename a file to bypass a rule.
  - The owner accepts or rejects only in chat; the decision is recorded in Git. Acceptance authorizes committing and pushing to the current branch, and answers to open questions are not acceptance.
  - The BDD contract, including how executed scenarios differ from manual review when no runner exists.
  - The bootstrap rule.
  - Applying the owner's corrections. "Update this file" becomes "update the rule's home in place", which may be `AGENTS.md` or the `docs/` document for its topic.
  - New in this list: questions are not permission to change files, and the change directories under `balka/` are records, as `balka/AGENTS.md` repeats.
- **Intent work (stays in `AGENTS.md` under "Drafting or revising an intent" until Plan guidance exists):**
  - Keep intents under `balka/`.
  - Follow the playbook, and keep additional methods and integrations for separate work the owner requests.
  - Preserve every play's responsibilities.
  - The intent format, authorship, and date.
  - `ai-sdlc-<stage>` directory names.
  - Intents that define intents follow their own rules.
  - `todo.md` handling and the priority order.
  - Ask the owner the open questions.
  - The writing rules in `docs/project-knowledge.md` apply to intents too. `AGENTS.md` says so with a reference and does not repeat them.
- **Where knowledge lives (moves to `docs/project-knowledge.md`):**
  - `AGENTS.md` explains the basics at the start, and the agent loads task guidance once it understands the request.
  - Shared operating rules have one authoritative home in Balka, organized so an agent can load the rules for its task directly. Project-specific choices stay in the adopting repository, and broadly useful improvements are proposed to Balka.
- **Writing documentation (moves to `docs/project-knowledge.md`):**
  - One authoritative home per fact.
  - Avoid duplicated facts, counts, and status summaries.
  - Describe paths by what belongs in them.
  - Write what is true now, and keep old versions, commit hashes, extraction notes, and conversation history out unless needed to explain a current decision.
  - Keep only references that help the reader understand or act, and omit provenance lines.

## Scenarios this work proves

Build checks each scenario by walking through it against the changed files. Some scenarios describe a hypothetical project (a Makefile, an import script, reservations). For those, the walk-through checks that `docs/project-knowledge.md` states the rule that produces the expected result; only an agent exercise can show the behavior. The two scenarios that ask a fresh agent also need Test's agent exercises.

- Reach the vocabulary from AGENTS.md: `AGENTS.md` refers to `docs/product.md`, which defines "owner". This needs an agent exercise.
- AGENTS.md points to guidance instead of copying it: `AGENTS.md` and `docs/project-knowledge.md`.
- The README is the front page: `README.md`.
- Name a build target instead of copying its steps: the rule in "Writing it" (hypothetical project).
- Open a change's records when working on it: the spec route in `AGENTS.md`, the records rule, and `balka/AGENTS.md`.
- Tell an accepted intent from built guidance: `docs/product.md` stage wording. This needs an agent exercise.
- A record is not evidence: the records rule and `balka/AGENTS.md`. `docs/` says nothing about CI drift.
- Link to the scenarios for exact behavior: `docs/project-knowledge.md`.
- The six scenarios in `knowledge-through-a-change.feature`: the "Keeping it current" rules (hypothetical project). The route from `AGENTS.md` to those rules covers "Catch a claim that contradicts its source".

## Order of work

1. Write `docs/product.md`, `docs/project-knowledge.md`, and `docs/piecemeal-growth.md`.
2. Rewrite `AGENTS.md`, checking every current rule against the list above so none is lost.
3. Write `balka/AGENTS.md`, rewrite `README.md`, and add the `balka/todo.md` item.
4. Self-check:
   - walk through each scenario;
   - check that every relative link in the changed files resolves;
   - compare the old and new `AGENTS.md` rule by rule;
   - run `git diff --check`.
5. Record departures in this file, commit as one change, push `1.0`, and pass to Test.

## Verification

Build's checks are:

- the scenario walk-through;
- a one-off path and link check run from the shell and not committed;
- the rule-by-rule comparison;
- `git diff --check`.

There is no runner and no other automated check. The walk-through is manual acceptance review, not executed scenarios.

Test runs the spec's agent exercises with fresh agents that have no part of this conversation, in this repository. It records what each agent read and answered, and the result for every scenario. These exercises use one harness and one model; the result says so and does not claim other harnesses were tried.

## Risks and rollback

- **A rule is lost or weakened.** A rule from the current `AGENTS.md` could be lost or weakened in the rewrite. The list above maps each rule, and Build and the verifier compare the old and new file.
- **`AGENTS.md` grows back.** The new file could grow back into the long list. The every-task section stays limited to rules that apply to every task.
- **`docs/product.md` drifts into status.** It could turn into a status list or describe a planned stage as if it were built. It names the stages, says their guidance is not built, and points to `balka/` as records.
- **The records rule exists twice.** It is in root `AGENTS.md` and in `balka/AGENTS.md`. The nested file is kept to a few lines so the two stay easy to keep the same.
- **Rollback** is reverting the Build commit. The only link into these files from elsewhere is `balka/todo.md` to the authorship rule, which stays.

## Alternatives considered

- **Keep the writing rules in `AGENTS.md`:** rejected because the route should point to them, not copy them (R1).
- **List each intent's status in `docs/product.md`:** rejected because it is a status summary that needs routine upkeep. Records stay in `balka/`.
- **Route spec work to the Design intents 004 and 010:** rejected because the scenario for revising change 012's spec says the agent opens no other change directory.
- **Rely on the root rule alone for records:** rejected at the owner's request. Some harnesses load nested instruction files and some agents list `balka/` directly, so the marker helps both. The root rule covers harnesses that do neither.
- **One maintained contract file with numbered requirements:** rejected by the owner because it gets crowded. Specific references to per-change requirements are future work.

## Departures

- `AGENTS.md` names its intent section "Intent work" instead of "Drafting or revising an intent", and the route points to it by that name.
- `AGENTS.md` no longer sends readers to `README.md` and intent 001 for Balka's direction. [`docs/product.md`](../../docs/product.md) replaces both, because intent 001 is a record.
- The README says what Balka is in one sentence and links to [`docs/product.md`](../../docs/product.md). A longer description would copy `product.md`'s opening, and R2 allows one home for each fact.
- The old rule "Keep repository changes useful" is covered by the one-home and no-duplication rules in [`docs/project-knowledge.md`](../../docs/project-knowledge.md); its wording is not kept.
- [`docs/project-knowledge.md`](../../docs/project-knowledge.md) names `tests/` without a link, because Balka has no `tests/` folder.

## Build result

Manual acceptance review only: Balka has no scenario runner, so no scenario was executed. Every relative link in the changed files resolves, `git diff --check` reports nothing, and every rule in the old `AGENTS.md` has a home in the new files.

- **Reach the vocabulary from AGENTS.md:** the route holds. `AGENTS.md` links `docs/product.md` in its first paragraph and for "what a term means"; `docs/product.md` defines "owner"; the route opens no change directory. Agent behavior is unverified until Test's exercise.
- **AGENTS.md points to guidance instead of copying it:** holds. Documentation work routes to `docs/project-knowledge.md`, and `AGENTS.md` keeps no writing rules.
- **The README is the front page:** holds. It says what Balka is, says to start from `AGENTS.md`, links `docs/product.md`, and defines no vocabulary terms.
- **Name a build target instead of copying its steps:** the rule is in "Writing it". The scenario's project is hypothetical, so the behavior is unverified.
- **Open a change's records when working on it:** the route holds. Spec work routes to the change's own `intent.md`, and the records rule appears in `AGENTS.md` and `balka/AGENTS.md`. Agent behavior is unverified.
- **Tell an accepted intent from built guidance:** the route holds. `docs/product.md` names Deploy only as a stage and says stage guidance is not built and the `ai-sdlc-<stage>` intents are records. Agent behavior is unverified until Test's exercise.
- **A record is not evidence:** the rule holds. `docs/` describes no CI drift check, says Balka has no checks or controls, and marks `capability-review.md` as a record. Agent behavior is unverified.
- **Link to the scenarios for exact behavior:** holds. `docs/project-knowledge.md` links both feature files and does not restate their steps.
- **List the documents a change affects:** the rule is under "Planning the change". This plan lists its own affected documents. The scenario's project is hypothetical.
- **Say why no document is affected:** the rule is under "Planning the change". The scenario's project is hypothetical.
- **Update affected documents with the implementation:** the rule is under "Building". The scenario's project is hypothetical.
- **Catch a claim that contradicts its source:** the route holds. `AGENTS.md` sends verification to "Keeping it current", and "Verifying" requires checking each claim against its source and reporting contradictions. The behavior is unverified.
- **Report a check that could not be run:** the rule is under "Verifying". The behavior is unverified.
- **Report a contradiction with an accepted scenario:** the rule is under "When evidence contradicts a promise". The behavior is unverified.

## Owner corrections after Build

After the Build commit, the owner corrected `AGENTS.md`:

- Agents run `tree docs` at the start. If `tree` is not installed, they list `docs/` recursively another way.
- The rule that let the next stage continue in the same chat, and accepted intents be revised in place, is removed.
- Change directories are named with the change number and a few descriptive words. The rule to include `ai-sdlc-<stage>` is removed. Existing directories keep their names.
- Agents no longer follow the AI-native SDLC playbook directly. The intent sections are stated in `AGENTS.md`, and the loop is to be defined in `docs/` from the accepted stage intents; the "Process guidance and operations" item in `balka/todo.md` tracks this.
- Agents ask the owner about open questions in every stage, not only in intents. The rule moves to the every-task list.

- Work that agents repeat becomes a reusable script or command in the repository, named in the guidance and callable from other tools and code. The rule lives in `docs/project-knowledge.md`, and `AGENTS.md` points to it. Exposing these as a code-callable API is the "Callable operations" item in `balka/todo.md`.

`docs/product.md` and `docs/project-knowledge.md` were aligned with these corrections. `intent.md` and `spec.md` were revised in place, with the owner's acceptance, to match:

- the intent and spec now say agents start with `tree docs`, no longer forbid a discovery command, and add the reusable-scripts rule to R3;
- no scenario changed.

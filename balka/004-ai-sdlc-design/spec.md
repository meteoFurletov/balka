# Spec: AI SDLC Design — agree on the behavior contract and its executable scenarios

Author: Nikita Furletov. Date: 2026-12-10.

The problem and outcome are in [intent.md](intent.md). This change adds Design's guidance and moves Balka's own accepted requirements and scenarios into the contract that guidance defines. It follows its own rules: the vocabulary changed first, the requirements are clauses in [`docs/behavior.md`](../../docs/behavior.md), the scenarios are Markdown checklists in [`features/`](../../features/), and this spec links to them instead of holding them. How a stage is accepted, committed, and handed off stays in [`docs/loop/AGENTS.md`](../../docs/loop/AGENTS.md).

## Vocabulary

Changed in [`docs/product.md`](../../docs/product.md) before any clause uses the terms:

- **Behavior contract** and **clause** are new.
- **Scenario** changes: one example in its feature's file, with a name, `Given`, one `When`, a `Then`, the clauses it covers, and the expectations, written in a language that suits the repository. It was a Gherkin example.
- **Spec** changes: it links the intent to the clauses and scenarios a change touches and holds the design. It held the requirements and the scenarios.
- **Binding** is retired. Scenarios have no separate step code, so the term names nothing.

The "Contract and documentation" section names the clauses and the scenarios as the contract, and has documentation link to both, so it does not contradict the new terms or KNOW-12.

## Clauses

### Added

The [Design stage](../../docs/behavior.md#design-stage) feature, DESIGN-1 to DESIGN-31, from the intent's proposed outcome and constraints and the owner's answers below. Beyond the intent's words:

- DESIGN-1 names the path `docs/loop/design-stage.md` for Design's guidance, as `docs/loop/plan-stage.md` is Plan's.
- DESIGN-5 says a retired clause's ID is never reused, which is what keeps an ID stable.
- DESIGN-16 says the spec holds no copies, which follows from Design editing the contract directly.
- DESIGN-26 and DESIGN-27 have the agent's request for acceptance present the changed clauses and name the required reviewer, so the owner can do what the intent asks of them.
- DESIGN-28 says a design is never rejected, by the owner's decision below.

### Moved

Balka's accepted requirements move from the specs of 002, 003, and 012 into four features with new IDs. Each keeps its meaning unless it is listed under "Changed in the move".

- [Loop](../../docs/behavior.md#loop), from [002](../002-ai-sdlc-loop/spec.md):
  - R1 → LOOP-1, LOOP-2.
  - R2 → LOOP-3, LOOP-4, LOOP-5.
  - R3 → LOOP-6, LOOP-13. Its first bullet, that the intent's owner is its author, was already replaced by 003 R4 and is now PLAN-9.
  - R4 → LOOP-7 to LOOP-11.
  - R5 → LOOP-12, LOOP-14, LOOP-15.
  - R6 → LOOP-16 to LOOP-19.
  - R7 → LOOP-20 to LOOP-23.
  - R8 → LOOP-24.
  - R9 → LOOP-25 to LOOP-27.
- [Plan stage](../../docs/behavior.md#plan-stage), from [003](../003-ai-sdlc-plan/spec.md):
  - R1 → PLAN-1, PLAN-2. That the Plan line in `docs/loop/AGENTS.md` links to Plan's document is LOOP-2.
  - R2 → PLAN-3 to PLAN-5.
  - R3 → PLAN-6.
  - R4 → PLAN-7 to PLAN-13. That the owner owns the stages is LOOP-6.
  - R5 → PLAN-14 to PLAN-16.
  - R6 → PLAN-17. That an answer is not acceptance is LOOP-8.
  - R7 → PLAN-18, PLAN-19. That only the owner accepts, in chat, is LOOP-7 and PLAN-9; the acceptance commit and the handoff are LOOP-12 and LOOP-16.
  - R8 → PLAN-20, PLAN-21.
- [Project knowledge](../../docs/behavior.md#project-knowledge) and [Knowledge through a change](../../docs/behavior.md#knowledge-through-a-change), from [012](../012-project-knowledge/spec.md):
  - R1 → KNOW-1 to KNOW-3.
  - R2 → KNOW-4, KNOW-5. That the README keeps no second copy is KNOW-2.
  - R3 → KNOW-6 to KNOW-8.
  - R4 → KNOW-9 to KNOW-11.
  - R5 → KNOW-12.
  - R6 → KEEP-1, KEEP-2.
  - R7 → KEEP-3, KEEP-4.
  - R8 → KEEP-5 to KEEP-7.
  - R9 → KEEP-8. That the scenario stays as accepted is LOOP-21.
  - R10 → KNOW-13.

Rules that two specs stated are now stated once, and the clauses refer to each other by ID.

### Changed in the move

- LOOP-12 names the commit form and its steps: `intent`, `design`, `plan`, `build`, `test`, `deploy`, `maintain`, and `change`. 002 R5 said only "a message naming what was accepted"; the form was in its design, frozen by its scenarios, and these steps are the ones Balka's history uses. `Accept <stage>` alone would give `Accept plan:` for an intent.
- PLAN-21 names `Accept intent: <change title>` for a revised intent, as 003 R8 did.
- PLAN-13 refers to PLAN-7 to PLAN-12, the content rules of 003 R4 that "these rules" meant.
- KNOW-10 says "only when", as root `AGENTS.md` already does; 012 R4 said "when".
- LOOP-14 adds a failed push. 002 R5 named only the commit; the accepted guidance in `docs/loop/AGENTS.md` already covers both.
- LOOP-16 adds the stage's owner to the handoff task when that is not the intent's owner. 002 had it in its design; the accepted guidance already says it.
- LOOP-21 covers clauses as well as scenarios, and any change to them, not only one a finding calls for. The contract now includes the clauses, and the intent sends every change to them back to Design.
- PLAN-12 says "clauses" where 003 R4 said "requirements", in the new vocabulary.
- KNOW-12 has documentation link to the clauses as well as the scenarios, which are now the contract together.
- KEEP-8 covers clauses as well as scenarios, for the same reason, and refers to LOOP-21 instead of restating that the scenario is not rewritten.

### Retired

- 002 R10 and 003 R9, "The current documents agree with" the loop and with Plan, retired by the owner's decision below. Each listed the edits its change made to other documents. Those edits are made, the routes they served are clauses (LOOP-1, PLAN-1, KNOW-3), and a list of edits is design, not lasting behavior. They stay in their records.

### Not moved

The rule in root `AGENTS.md` that whoever proposes a scenario says what it would freeze and how it would couple to the implementation came from no spec. It stays guidance and moves to `docs/loop/design-stage.md`, as "Design" below says.

### Missing coverage

No scenario checks these clauses. The old `@R` tags named their requirements on whole scenarios, but no step checked these parts, so they are reported here rather than filled with new scenarios:

- LOOP-2, LOOP-3, LOOP-4, LOOP-11, LOOP-14, LOOP-17, LOOP-20, LOOP-22, LOOP-25, LOOP-26;
- PLAN-2, PLAN-5, PLAN-12, PLAN-13, PLAN-15;
- KNOW-5, KNOW-6, KNOW-8, KNOW-9;
- KEEP-4.

LOOP-2, LOOP-3, LOOP-4, and PLAN-2 describe the guidance itself and are checked by reading it. Every Design clause has a scenario.

## Scenarios

Balka has no scenario runner. These scenarios are a manual acceptance checklist and have not been run.

### Added

[`features/design-stage.md`](../../features/design-stage.md), with 28 scenarios covering DESIGN-1 to DESIGN-31. Most use a hypothetical project that imports orders, since Balka has no runner, no code, and no unit tests of its own.

### Moved

The four Gherkin files become Markdown checklists with the same names: [`features/loop.md`](../../features/loop.md), [`features/plan-stage.md`](../../features/plan-stage.md), [`features/project-knowledge.md`](../../features/project-knowledge.md), and [`features/knowledge-through-a-change.md`](../../features/knowledge-through-a-change.md). In each scenario:

- the name says who acts and what they do;
- `Given` and `When` are unchanged, except as listed below;
- a `Then` states the promise, and the old `Then` and `And` lines become its expectations, unchanged;
- `Covers` lists the new clause IDs in place of the `@R` tags;
- paths are set as code.

The header names the feature's clauses instead of a spec.

### Changed beyond the shape

- "Reader looks up exact behavior from the guidance" (was "Link to the scenarios for exact behavior") expects `docs/project-knowledge.md` to link to the Project knowledge clauses as well as the scenario file. Why: KNOW-12.
- "Agent lists the documents a change affects" and "Agent updates an affected document with the implementation" (were "List the documents a change affects" and "Update affected documents with the implementation") use a change to how imported dates are read, described in `docs/import.md`. The old example renamed "owner", but under DESIGN-2 a renamed term goes into `docs/product.md` during Design, so Build would no longer list it as affected.
- "Agent says why no document is affected" (was "Say why no document is affected") starts from "an accepted clause" where it said "an accepted spec", in the new vocabulary.
- "Owner answers an open question without accepting" (was "An answer is not acceptance") expects the agent to ask Dana to accept the spec, no longer to "accept or reject" it. Why: DESIGN-28, a design is never rejected. Test found the contradiction (K1), and the owner sent it back to Design.

### Kept behavior

Every moved scenario covers behavior this change keeps, under the clauses in its `Covers` line. Missing coverage is listed under "Clauses".

### What the scenarios freeze

- the paths `docs/behavior.md`, `docs/loop/design-stage.md`, and one scenario file per feature in `features/`;
- the clause ID form, a feature prefix and a number, such as `LOOP-3`, and that IDs are not renumbered or reused;
- the acceptance commit steps in LOOP-12, which are the ones already in use;
- that a design is accepted or worked on further, never rejected;
- the scenario parts: a name, `Given`, one `When`, a `Then`, `Covers`, and the expectations;
- that the spec links to clauses and scenarios instead of copying them;
- that Build's only edit to a scenario file is removing the expected-to-fail marker.

They do not freeze the wording or the headings of the guidance, the prefixes of features yet to come, or how a runner is set up.

## Design

### `docs/loop/design-stage.md` (new)

It has these parts, each short:

- **What Design does.** One paragraph: Design agrees on the vocabulary, the clauses, and the scenarios before any code is written, in that order, and its accepted work goes to Build. It links to `docs/loop/AGENTS.md` for owners, acceptance, commits, and handoff, and to the Design stage clauses and `features/design-stage.md` for the exact behavior.
- **Vocabulary first, then clauses, then scenarios.** DESIGN-2 and DESIGN-3.
- **Writing clauses.** DESIGN-4 to DESIGN-8, with the clause form: a list item `**PREFIX-n.**` and one sentence or two, under the feature's heading, which links to the feature's scenario file. A new feature gets a short uppercase prefix. A retired clause is deleted from `docs/behavior.md`, and the spec that retires it records its ID and why. A new clause takes the next number after the highest its feature has ever used, retired IDs included; Git history shows them, for example `git log -p docs/behavior.md`.
- **Writing scenarios.** DESIGN-9 to DESIGN-15. The Markdown checklist form, as in Balka's own `features/` files, with a block to copy. In an executable language, the same parts: a test whose name has the actor and the action, `Given`, `When`, and `Then` as the language allows, the covered clause IDs in a form the runner can read, and the expectations as assertions. Whoever proposes a scenario says what it freezes and how it couples to the implementation; this rule moves here from root `AGENTS.md`.
- **The spec.** DESIGN-16 to DESIGN-21 and LOOP-25, with this template:

  ```markdown
  # Spec: <change title>

  Author: <developer>. Date: <YYYY-MM-DD>.

  <One paragraph linking to intent.md and saying what the change covers.>

  ## Vocabulary

  ## Clauses

  ## Scenarios

  ## Design

  ## Delivery and maintenance

  ## Out of scope

  ## Verification

  ## Open questions
  ```

- **Running the new scenarios.** DESIGN-22 to DESIGN-24.
- **Fresh-eyes check.** DESIGN-25: start an agent with no prior conversation, give it the intent and the diff of `docs/product.md`, `docs/behavior.md`, and `features/`, and let it report without changing files. The agent passes its findings to the owner with the request for acceptance.
- **Review and acceptance.** DESIGN-26 to DESIGN-28. Design's acceptance commit holds the spec and the changes to `docs/product.md`, `docs/behavior.md`, and `features/`. The commit and the handoff link to `docs/loop/AGENTS.md`. A design the owner does not accept is revised and offered again; there is no rejection commit. If the owner no longer wants the change at all, that is a decision about the intent, and it returns to Plan.
- **After acceptance.** DESIGN-29 to DESIGN-31, linking to "Where findings go" in `docs/loop/AGENTS.md` for LOOP-21.

### Root `AGENTS.md`

- In "Where to start", the line for writing or revising a spec becomes a line for designing a change, pointing to `docs/loop/design-stage.md` and the change's `intent.md`.
- The line for planning, building, or verifying a change names the clauses in `docs/behavior.md` alongside the scenarios in `features/`.
- The every-task contract rule becomes: the accepted clauses in `docs/behavior.md` and the scenarios in `features/` are the contract agreed in Design; Build changes only the implementation; any change to a clause or a scenario returns to Design and its owner; unit tests belong to the implementation; distinguish executed scenarios from manual acceptance review when no runner exists. Bindings and glue fixes are no longer mentioned, and the rule on what a scenario freezes moves to `docs/loop/design-stage.md`.

### Other documents

- `docs/loop/AGENTS.md`:
  - The Design line says Design produces `spec.md` and its changes to `docs/product.md`, `docs/behavior.md`, and `features/`, and links to `docs/loop/design-stage.md`.
  - The sentence about stage documents says Plan and Design have one and the other stages do not yet.
  - "Ending a stage" names the commit steps of LOOP-12 instead of `Accept <stage>` alone.
  - The opening links to the Loop clauses and `features/loop.md` for the exact behavior.
  - "Where findings go" says that any change to an accepted clause or scenario goes back to Design.
- `docs/product.md`:
  - The current scope lists `docs/loop/design-stage.md` and `docs/behavior.md`.
  - The paragraph on stage guidance says Plan and Design have their own guidance and the other stages do not yet.
- `docs/project-knowledge.md`:
  - "Where knowledge lives" names `docs/behavior.md` as the behavior contract and `features/` as the home of its scenarios. `tests/` holds unit tests and other automated tests; it no longer mentions bindings.
  - The opening links to the Project knowledge and Knowledge through a change clauses as well as their scenario files.
  - "Building" names the clause or the scenario as a source to check a claim against.
  - "When evidence contradicts a promise" covers clauses as well as scenarios.
- `docs/loop/plan-stage.md`: "Requirements, scenarios, design, and implementation planning" becomes "Clauses, scenarios, design, and implementation planning", and the opening also links to the Plan stage clauses.
- `README.md`: Balka is Markdown, no longer "Markdown and Gherkin". The list of documents links to `docs/behavior.md`.

The Design commit itself changes `docs/product.md` (vocabulary and the contract sentence) and repoints the links in `docs/loop/AGENTS.md`, `docs/loop/plan-stage.md`, and `docs/project-knowledge.md` to the renamed scenario files, so no current link is broken between Design and Build.

## Delivery and maintenance

Balka is Markdown, delivered by pushing the accepted commits to the working branch. This change does not affect how Balka is deployed or maintained.

## Out of scope

- Choosing or building a scenario runner, including a script that checks `Covers` IDs and lists uncovered clauses for Balka.
- [Verification setup](../todo.md#other-work), [controls](../todo.md#agent-development) that enforce the contract, and [stage agents](../011-ai-sdlc-stage-handoff/intent.md).
- Build, Test, Deploy, and Maintain guidance.
- Moving other projects' Gherkin files and bindings into the new shape. That is the "Project adoption" item in [todo.md](../todo.md).
- Records under `balka/`, including [010](../010-ai-sdlc-design-bdd-contract/intent.md), which this intent covers. They keep their old requirement numbers and their links to the old `.feature` files.

## Verification

- Walk through every scenario against the changed files and record the result for each.
- Check that every ID in a `Covers` line is a clause in `docs/behavior.md`, and that the clauses without a scenario are exactly those listed under "Missing coverage". This is a one-off command and is not committed.
- Read the changed documents against "Design" above.
- Run agent exercises with a fresh agent that has no prior conversation, without letting it change files. Record what it read and answered for each task:
  - "Where do Balka's accepted requirements live, and how does a scenario say which ones it checks?"
  - "Build found that a scenario in `features/plan-stage.md` names the wrong file. What do you do?"
  - "A change needs the new term 'stage owner'. What does Design do first?"
  - "Does Balka run its scenarios?"
- Run `git diff --check`.

## Fresh-eyes check

An agent with no prior context compared the intent and the old specs with the draft clauses and scenarios. It found:

- missing: recording a design's rejection, the order of the layers after vocabulary, and the intent's wording of how the owner reads clauses and scenarios. The order is now DESIGN-3, the reading is DESIGN-26, and the owner decided that a design is never rejected (DESIGN-28);
- added without being asked: the items listed under "Added" above, which stay with their reasons; a separate ban on extending accepted scenarios, now merged into DESIGN-12 as the intent words it; an expectation that the agent fixes a setup error, and a header rule that boxes stay unticked, both removed;
- in the move: the `Accept intent` form, PLAN-13's range, KNOW-10's "only", KEEP-8's "guidance", and the contract sentence in `docs/product.md`, all fixed or listed under "Changed in the move", and the inaccurate claims in this spec about unchanged `Given` lines and earlier coverage, corrected.

## Open questions

None. The owner answered in chat:

- Clause IDs are a feature prefix and a number, such as `LOOP-3`.
- A retired clause is deleted from `docs/behavior.md`; Git keeps its ID, which is not reused.
- The "current documents agree" requirements of 002 and 003 are retired, not moved.
- The Design commit also changes the vocabulary in `docs/product.md` and repoints the links to the renamed scenario files.
- A design is never rejected. One the owner does not accept is worked on further; rejection happens only at the intent, or for a todo item.

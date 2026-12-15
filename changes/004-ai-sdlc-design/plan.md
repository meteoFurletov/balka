# Plan: AI SDLC Design — agree on the behavior contract and its executable scenarios

Author: Nikita Furletov. Date: 2026-12-10.

Implements the "Design" section of [spec.md](spec.md) for [intent.md](intent.md). The clauses in [`docs/behavior.md`](../../docs/behavior.md) and the scenarios in [`features/`](../../features/) are the contract; Build does not change them. A finding that would change them goes back to Design.

The Design commit already changed the vocabulary in `docs/product.md`, added the contract and the scenario files, and repointed the links to them. Build writes the guidance.

## Files that change

- `docs/loop/design-stage.md` (new). Short parts, in the order of the spec's design:
  - **What Design does.** One paragraph: Design agrees on the vocabulary, the clauses, and the scenarios before any code is written, in that order, and the accepted design goes to Build. It links to [`docs/loop/AGENTS.md`](../../docs/loop/AGENTS.md) for owners, acceptance, commits, and handoff, and to the [Design stage](../../docs/behavior.md#design-stage) clauses and [`features/design-stage.md`](../../features/design-stage.md) for the exact behavior.
  - **Vocabulary first** (DESIGN-2, DESIGN-3). Add or rename terms in `docs/product.md` first, then write the clauses in those terms, then the scenarios that cover them; no implementation code in Design.
  - **Writing clauses** (DESIGN-4 to DESIGN-8):
    - All accepted requirements are clauses in `docs/behavior.md`, under their feature's heading, which links to the feature's scenario file. A new feature gets a short uppercase prefix.
    - The form: a list item `**PREFIX-n.**` followed by one sentence or two.
    - One coherent requirement per clause; split a compound one. State what does not happen when a condition changes the outcome. State a rule once and refer to it by ID.
    - IDs: a clause keeps its ID when its text changes; IDs are never renumbered. A new clause takes the next number after the highest its feature has ever used, retired ones included, which Git shows, for example `git log -p docs/behavior.md`. A retired clause is deleted from `docs/behavior.md`, and the spec that retires it records its ID and why.
  - **Writing scenarios** (DESIGN-9 to DESIGN-15):
    - One file per feature in `features/`, in a language that suits the repository; readable and executable as written, with no separate scenario text or step code.
    - The parts: a name with the actor and the action, `Given`, exactly one `When`, a `Then` that states the promise, the covered clause IDs, and the expectations. Expectations assert only what proves the `Then`; new behavior gets new scenarios instead of changing accepted ones.
    - In an executable language: a test whose name has the actor and the action, `Given`, `When`, and `Then` as the language allows, the covered IDs in a form the runner reads, and the expectations as assertions. Where the runner can, it rejects unknown IDs and lists uncovered clauses.
    - Without a runner: a Markdown checklist in the same shape, as in Balka's own `features/` files, with a block to copy, and the spec says the scenarios have not been run.
    - Whoever proposes a scenario says what behavior it freezes and how it couples to the implementation. This rule moves here from root `AGENTS.md`.
  - **The spec** (DESIGN-16 to DESIGN-21, LOOP-25). Design edits `docs/product.md`, `docs/behavior.md`, and `features/` directly; the spec links to them and copies nothing. What each section holds, briefly, and the template from the spec as a block to copy. Missing coverage of kept behavior goes to the owner in chat, not into invented scenarios.
  - **Running the new scenarios** (DESIGN-22 to DESIGN-24). Where there is a runner: run the new scenarios before asking for acceptance, show each fails because the behavior is missing and not because of a setup error, and list any that already pass with the reason. Keep the shared checks passing, by a separate branch or an expected-to-fail marker, as the project chooses.
  - **Fresh-eyes check** (DESIGN-25). Start an agent with no prior conversation, give it the intent and the diff of `docs/product.md`, `docs/behavior.md`, and `features/`, and let it report missing and unrequested requirements without changing files. Pass its findings to the owner with the request for acceptance.
  - **Review and acceptance** (DESIGN-26 to DESIGN-28). The request for acceptance presents every added, changed, or retired clause, and names any reviewer the project's documents require. The acceptance commit holds the spec and the changes to `docs/product.md`, `docs/behavior.md`, and `features/`; commit and handoff link to `docs/loop/AGENTS.md`. A design the owner does not accept is revised and offered again; there is no rejection commit, and Build does not start. If the owner no longer wants the change, that is a decision about the intent, and it returns to Plan.
  - **After acceptance** (DESIGN-29 to DESIGN-31). The clauses and scenarios are the contract; Build changes only the implementation, and its only edit to a scenario file is removing the expected-to-fail marker. Unit tests belong to the implementation. Any other change goes back to Design, linking to [Where findings go](../../docs/loop/AGENTS.md#where-findings-go).
- `AGENTS.md`:
  - "Where to start": "Writing or revising a spec" becomes "Designing a change: [`docs/loop/design-stage.md`], and the change's own `intent.md`".
  - "Where to start": the planning, building, or verifying line names the change's clauses in [`docs/behavior.md`] alongside its scenarios in [`features/`].
  - "Every task", the contract rule: the accepted clauses in `docs/behavior.md` and the scenarios in `features/` are the contract agreed in Design. Build changes only the implementation. Any change to a clause or a scenario returns to Design and its owner. Unit tests belong to the implementation and may change with it; they are not part of the contract. Distinguish executed scenarios from manual acceptance review when no runner exists. Bindings and glue fixes are dropped; the freeze-and-coupling rule moves to `docs/loop/design-stage.md`.
  - "Every task", the acceptance rule: "accepts or rejects it" becomes "accepts it", with only an intent also rejected, so it does not contradict DESIGN-28. See "Beyond the spec's design".
- `docs/loop/AGENTS.md`:
  - The opening links to the [Loop](../../docs/behavior.md#loop) clauses as well as `features/loop.md`.
  - The Design line: Design agrees on the vocabulary, the clauses, and the scenarios, and produces `spec.md` and its changes to `docs/product.md`, `docs/behavior.md`, and `features/`, as `docs/loop/design-stage.md` describes.
  - The paragraph after the stages: Plan and Design have their own documents; the other stages do not yet. The sentences on the `ai-sdlc-<stage>` intents and on Deploy and Maintain stay.
  - "Ending a stage": the commit is `Accept <step>: <change title>`, with the steps of LOOP-12: `intent`, `design`, `plan` and then `build`, `test`, `deploy`, `maintain`, and `change`.
  - "Where findings go": any change to an accepted clause or scenario, including one a finding calls for, goes back to Design and its owner, and stays as accepted until Design changes it.
- `docs/product.md`:
  - Current scope: a bullet for how Design agrees on the vocabulary, the clauses, and the scenarios, including the spec template, in `docs/loop/design-stage.md`; and a bullet for the behavior contract in `docs/behavior.md` with its scenarios in `features/`.
  - The paragraph on stage guidance: Plan and Design have their own guidance; the other stages' is not built yet.
  - The **owner** concept: "accepts or rejects a stage" becomes "accepts a stage", with only an intent also rejected. See "Beyond the spec's design".
- `docs/project-knowledge.md`:
  - The opening links to the [Project knowledge](../../docs/behavior.md#project-knowledge) and [Knowledge through a change](../../docs/behavior.md#knowledge-through-a-change) clauses as well as their scenario files.
  - "Where knowledge lives": a bullet for `docs/behavior.md`, the behavior contract; `features/` holds the scenarios that cover its clauses; `tests/` holds unit tests and other automated tests, with no mention of bindings.
  - "Building": check a changed claim against the code, the build target, the clause, or the scenario.
  - "When evidence contradicts a promise": covers an accepted clause or scenario, and the change returns to Design.
- `docs/loop/plan-stage.md`: the opening links to the [Plan stage](../../docs/behavior.md#plan-stage) clauses; "Requirements, scenarios, design, and implementation planning" becomes "Clauses, scenarios, design, and implementation planning".
- `README.md`: Balka is Markdown, not "Markdown and Gherkin". The document list gains `docs/behavior.md`, the behavior contract.
- `balka/004-ai-sdlc-design/plan.md`: departures and Build results, recorded after Build.

### Beyond the spec's design

Two sentences outside the spec's list still say every stage can be rejected: root `AGENTS.md` ("Each stage's owner accepts or rejects it") and the owner concept in `docs/product.md`. Under DESIGN-28 and PLAN-18 only an intent is rejected. They are documents this change affects (KEEP-1), so the plan includes the edits above. The intent's own line "The owner accepts or rejects the design" is a record and Plan's to revise; Build leaves it.

### Rules leaving root `AGENTS.md`

- "Whoever proposes a scenario says what behavior it would freeze and how it would couple to the implementation": `docs/loop/design-stage.md`, "Writing scenarios".
- "Bindings", "glue fixes that keep every expected result": dropped. Scenarios have no separate step code (DESIGN-10), and any change to a scenario returns to Design (LOOP-21).
- The rest of the contract rule stays in root `AGENTS.md`, reworded as above.

### Documents this change affects

The documents above. Checked and not affected:

- [`docs/behavior.md`](../../docs/behavior.md) and the scenario files in [`features/`](../../features/) are the accepted contract; Build does not edit them.
- [`docs/piecemeal-growth.md`](../../docs/piecemeal-growth.md) speaks of requirements in general, not of where they live.
- [`balka/todo.md`](../todo.md): the intent's acceptance commit already handled its item; "Project adoption" and "Verification setup" still describe open work.
- [`balka/AGENTS.md`](../AGENTS.md) describes records, which this change does not alter.

## Delivery and maintenance

No deployment or maintenance procedure changes. Balka is Markdown, delivered by pushing the accepted commits to `1.0`.

## Order of work

1. Write `docs/loop/design-stage.md`.
2. Update root `AGENTS.md`, checking each part of the old contract rule against "Rules leaving root `AGENTS.md`".
3. Update `docs/loop/AGENTS.md`, `docs/product.md`, `docs/project-knowledge.md`, `docs/loop/plan-stage.md`, and `README.md`.
4. Self-check:
   - walk through every scenario in `features/design-stage.md`, and the scenarios elsewhere whose guidance changed (loop routing and acceptance, README, `AGENTS.md` routes, exact-behavior links), against the changed files, recording the result for each;
   - check that every `Covers` ID is a clause in `docs/behavior.md`, and that the uncovered clauses are exactly the spec's "Missing coverage", with a one-off command that is not committed;
   - read the changed documents against the spec's "Design";
   - search `docs/`, root `AGENTS.md`, and `README.md` for "Gherkin", "binding", ".feature", "requirement", and "reject";
   - check that every relative link and anchor in the changed files resolves;
   - run `git diff --check`.
5. Record departures and results here, then ask the owner to accept the built change in one commit, `Accept build: AI SDLC Design — agree on the behavior contract and its executable scenarios`.

## Verification

Build's checks are the ones in step 4. There is no scenario runner: the walk-through is manual acceptance review, not executed scenarios.

Test runs the spec's four agent exercises with fresh read-only agents that have no part of this conversation, and records what each read and answered. Those exercises use one harness and one model, and the result says so.

## Risks

- **The contract disagrees with itself.** In [`features/loop.md`](../../features/loop.md), "Owner answers an open question without accepting" expects the agent to ask Dana to "accept or reject the spec", which DESIGN-28 rules out. Build does not edit it; it is reported to the owner for Design. Until Design decides, the guidance follows DESIGN-28.
- **Duplicated acceptance rules.** `design-stage.md` could restate the commit and handoff rules. It states only what is Design's own (what the commit holds, no rejection commit) and links for the rest.
- **Restating the clauses.** KNOW-12 forbids a second contract. `design-stage.md` explains how to do the work and names clause IDs for exactness; it does not copy the clauses one by one.
- **A rule is lost from root `AGENTS.md`.** The list above maps each part of the old contract rule; Build compares the old and new rule.
- **"Tell an accepted intent from built guidance".** Build, Test, Deploy, and Maintain must still read as having no guidance of their own. The changed paragraphs name only Plan and Design.
- **Rollback.** Revert the commit. No data or procedure depends on it.

## Alternatives considered

- **Keep the spec template in a separate file.** Like Plan's intent template, it sits in the stage's document, so the agent loads one document for Design.
- **Leave the "accepts or rejects" wording.** It would contradict DESIGN-28 in the two documents agents read first, so the plan changes it now rather than leaving it for a later change.

## Open questions

- The Loop scenario that expects "accept or reject the spec" contradicts DESIGN-28. Reported to the owner; when it goes back to Design is not yet decided. It does not block Build.

The owner answered in chat that Build rewords the "accepts or rejects" sentences in root `AGENTS.md` and `docs/product.md`, as "Beyond the spec's design" proposes.

## Departures

- **Root contract rule and the marker.** Besides the rewording planned, the rule says Build's only edit to a scenario file is removing an expected-to-fail marker (DESIGN-30), so "any change to a clause or a scenario returns to Design" does not contradict it.
- **Design route.** The line reads "Designing a change, including its spec", so an agent asked to write or revise a spec still finds it.
- **Owner concept.** It reads "accepts a stage of a change; an intent's owner may also reject it".
- **`docs/project-knowledge.md`.** The `features/` bullet also says one file per feature, as DESIGN-9 does.
- **Setup errors.** `docs/loop/design-stage.md` says not to present a setup error as the scenario failing, and does not tell the agent to fix it, since the fresh-eyes check of the design removed that expectation as unrequested.

## Build results

These are Build's checks, not Test's independent verification. Balka has no scenario runner, so no scenario was executed; the walk-through is manual acceptance review.

- `git diff --check` passes, and every relative link and anchor in the changed documents resolves.
- **Coverage.** A one-off script, not committed, found every `Covers` ID in `features/` among the 100 clauses in `docs/behavior.md`. The uncovered clauses are exactly the spec's "Missing coverage": LOOP-2, LOOP-3, LOOP-4, LOOP-11, LOOP-14, LOOP-17, LOOP-20, LOOP-22, LOOP-25, LOOP-26, PLAN-2, PLAN-5, PLAN-12, PLAN-13, PLAN-15, KNOW-5, KNOW-6, KNOW-8, KNOW-9, KEEP-4.
- **Stale terms.** No current document outside `docs/behavior.md` mentions Gherkin, bindings, `.feature` files, or glue fixes. "Reject" remains only for intents, for runners rejecting unknown IDs, and in Design's "never rejected".
- **Root `AGENTS.md`.** The old contract rule's parts all have the homes listed under "Rules leaving root `AGENTS.md`". No other every-task rule changed except the acceptance rule's rewording.
- **The spec's "Design".** The changed documents were read against it, item by item, and match it, with the departures above.
- **Walk-through of [`features/design-stage.md`](../../features/design-stage.md):** each scenario holds against the guidance in `docs/loop/design-stage.md`, reached from root `AGENTS.md` by the "Designing a change" line. Agent behavior is unverified until Test.
  - Finds the guidance (DESIGN-1): the root route links `docs/loop/design-stage.md`.
  - New term first, clauses before scenarios (DESIGN-2, DESIGN-3): "Vocabulary first" orders the layers and rules out implementation code.
  - Clause in its feature, stable IDs, split, absences, refer by ID (DESIGN-4 to DESIGN-8): "Writing clauses" gives one `docs/behavior.md`, the next-number rule (`IMPORT-4` after `IMPORT-3`), deletion and no reuse of retired IDs, splitting, absences, and stating a rule once.
  - Scenario in the repository's language, one `When`, new behavior in new scenarios, runner coverage, checklist without a runner (DESIGN-9 to DESIGN-15): "Writing scenarios" covers each, with the checklist block and the spec's "not run" statement.
  - Spec links, why for changes, kept coverage, missing coverage to the owner (DESIGN-16 to DESIGN-21): "The spec" and its template.
  - Failing first, setup error, already passing, shared checks (DESIGN-22 to DESIGN-24): "Running the new scenarios".
  - Fresh-eyes check (DESIGN-25): its own section.
  - Presenting changed clauses, naming the reviewer, no rejection commit (DESIGN-26 to DESIGN-28): "Review and acceptance".
  - Wrong scenario left as accepted, marker removal, unit tests (DESIGN-29 to DESIGN-31): "After acceptance", root `AGENTS.md`, and "Where findings go" in `docs/loop/AGENTS.md`.
- **Other scenarios whose guidance changed:**
  - "Agent finds the loop guidance from the root" (`features/loop.md`): holds. The Design route leads to `docs/loop/design-stage.md`, which links `docs/loop/AGENTS.md`, and the root still routes stage work there.
  - "Owner answers an open question without accepting" (`features/loop.md`): its expectation that the agent asks Dana to "accept or reject the spec" does not hold. The guidance follows DESIGN-28. This is the contradiction under "Open questions", reported to the owner, and the scenario is unchanged.
  - "Named stage owner accepts the spec": holds. "Ending a stage" gives `Accept design: Import orders`.
  - "Verifier reports a finding that changes an accepted scenario" and "Agent reports a contradiction with an accepted scenario": hold. "Where findings go" and "When evidence contradicts a promise" cover clauses and scenarios.
  - "Reader opens the README as the front page": holds. The README is still a few lines, starts from `AGENTS.md`, links `docs/product.md`, and defines no terms.
  - "Reader looks up exact behavior from the guidance": holds. `docs/project-knowledge.md` links the Project knowledge clauses and `features/project-knowledge.md` without restating them.
  - "Fresh agent tells an accepted intent from built guidance": holds. `docs/product.md` and `docs/loop/AGENTS.md` name only Plan and Design as having their own guidance.
- **Agent exercises** are Test's and are unverified here.

## Findings returned from Test

Test found two documentation gaps, which the owner returned to Build:

- **F1.** In `docs/product.md`, "Contract and documentation" named the scenarios but not the clauses among the things whose differences go to the owner. It now names both.
- **F2.** `docs/loop/design-stage.md` described the spec's "Out of scope" and "Verification" sections as "as for any stage", but no stage document defines them. It now says what each holds.

After the fixes, `git diff --check` passes, and the changed lines add no links. The Loop scenario conflict with DESIGN-28 (K1) is the owner's Design decision and is unchanged.

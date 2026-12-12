# Plan: AI SDLC Build — accept an implementation plan and build the change

Author: Nikita Furletov. Date: 2026-12-11.

Implements the "Design" section of [spec.md](spec.md) for [intent.md](intent.md). Design already changed `docs/behavior.md`, `features/`, and the concepts in `docs/product.md`. Build writes the guidance and does not edit clauses or scenarios.

## What the work proves

- **Clauses:** BUILD-1 to BUILD-19, LOOP-28, and LOOP-29 in [`docs/behavior.md`](../../docs/behavior.md). DESIGN-28 is retired, so no current document may name it.
- **New scenarios:** all 15 in [`features/build-stage.md`](../../features/build-stage.md), and in [`features/loop.md`](../../features/loop.md) "Owner sends a plan back with a fix", "Owner sends a built change back without a fix", "Builder finds that the scope is wrong", and "Agent plans the changes to delivery and maintenance".
- **Changed scenario:** "Owner sends a design back for more work" in [`features/design-stage.md`](../../features/design-stage.md).
- **Kept behavior:** the scenarios the spec lists under "Kept behavior", and "Agent finds the loop guidance from the root" in `features/loop.md`, because its route in root `AGENTS.md` changes.

## Files that change

- `docs/loop/build-stage.md` (new). It explains how to do the work, names clause IDs, and links for rules that live elsewhere. Its parts:
  - **Opening.** Build agrees on a plan, then makes the change against the accepted contract. Design writes the scenarios, Build tries to pass them, and Test verifies that they pass; Build never grades its own work. Links to `docs/loop/AGENTS.md`, the Build stage clauses, and `features/build-stage.md`.
  - **Reading the design** (BUILD-2). What to read before planning: the intent, the spec, the clauses and their scenarios, the code, and the project knowledge the work needs.
  - **The plan** (BUILD-3 to BUILD-8). `plan.md` in the change's directory, and nothing else changes until it is accepted. What each section holds, with the template below. Ask about unresolved decisions in chat, and write the answers into the plan, until another agent could implement it without the conversation.
  - **Accepting the plan** (BUILD-9, BUILD-18). The request shows the plan and names any reviewer the project's documents require. Commit `Accept plan: <change title>`, then implement in the same chat unless the owner says to wait. A plan sent back follows the loop's rule.
  - **Building** (BUILD-10 to BUILD-14). With a runner: start from the failing scenarios and work until they and the project's checks pass. Without one: walk through the scenarios by hand, record what was checked and what was not, and never say they ran. Unit tests do not replace scenario evidence. A wrong, missing, or unreachable clause or scenario stops the work and returns to Design. Affected documents change in the same commit. Departures go into `plan.md`; work beyond the intent or spec returns to Plan or Design.
  - **Accepting the built change** (BUILD-15 to BUILD-17, BUILD-19). Record the evidence in `plan.md` before asking, and present the same evidence in the request: checks that ran and their results, scenarios walked through by hand, and checks that could not run and why. Commit the implementation, the documents, and `plan.md` together as `Accept build: <change title>`. The change is not verified; Test starts in a new chat.
- `docs/loop/AGENTS.md`:
  - The Build line links to the new document and says Build tries to pass the accepted scenarios.
  - The paragraph after the stages lists Plan, Design, and Build as having their own documents.
  - "Owners and acceptance": a new bullet, "Not accepted", states LOOP-28 and LOOP-29. "Build is accepted twice" adds that the implementation follows the accepted plan in the same chat.
- `docs/loop/design-stage.md`: "Not accepted" links to that bullet and drops DESIGN-28. It keeps that a change the owner no longer wants returns to Plan.
- Root `AGENTS.md`, "Where to start": the line "Planning, building, or verifying a change" becomes two:
  - planning the implementation of a change, or building it: `docs/loop/build-stage.md`, then the change's intent, spec, and plan, its clauses and scenarios, and "Keeping it current";
  - verifying a change: `docs/loop/AGENTS.md`, then the same sources as today.
- `docs/product.md`, "Current scope": a bullet for Build's guidance and its plan template, and the paragraph on stage guidance names Plan, Design, and Build.
- `balka/005-ai-sdlc-build/plan.md`: departures and evidence, recorded during Build.

The plan template that `docs/loop/build-stage.md` holds:

```markdown
# Plan: <change title>

Author: <developer>. Date: <YYYY-MM-DD>.

<One paragraph linking to intent.md and spec.md.>

## What the work proves

## Files that change

## Affected documents

## Delivery and maintenance

## Order of work

## Verification

## Risks and rollback

## Alternatives considered

## Open questions

## Departures

## Evidence
```

"Departures" and "Evidence" stay empty until the plan is accepted.

## Affected documents

The documents listed above. Checked and not affected:

- `docs/project-knowledge.md`: its "Keeping it current" already covers affected documents and departures, and the new document links to it.
- `docs/loop/plan-stage.md` and `README.md`: they say nothing that this change makes untrue.
- `balka/todo.md`: no entry covers this work.

## Delivery and maintenance

No procedure changes. Balka is Markdown, delivered by pushing the accepted commits to `1.0`.

## Order of work

1. Add the rule of LOOP-28 and LOOP-29 to `docs/loop/AGENTS.md`, with its other edits.
2. Write `docs/loop/build-stage.md`.
3. Update `docs/loop/design-stage.md`, root `AGENTS.md`, and `docs/product.md`.
4. Run the checks below, and record the results and any departures here.
5. Ask the owner to accept the built change. On acceptance, commit everything together as `Accept build: AI SDLC Build — accept an implementation plan and build the change`.

## Verification

Balka has no scenario runner and no build, test, or lint target, so the scenarios are walked through by hand.

- Walk through every scenario under "What the work proves" against the changed files, and record the result for each. What an agent actually does stays unchecked until Test's exercises.
- `git diff --check`, after `git add -N docs/loop/build-stage.md` so that the new file is included.
- `git diff --stat 694b718 -- docs/behavior.md features/` prints nothing: the contract is untouched.
- `grep -rn "DESIGN-28" AGENTS.md README.md docs features` prints nothing.
- A one-off script, not committed, checks that every ID in a `Covers` line is a clause in `docs/behavior.md`, that BUILD-1 to BUILD-19, LOOP-28, and LOOP-29 are covered, and that every relative link and anchor in the changed files resolves.
- Read the changed documents against the spec's "Design".

Test, not Build, runs the spec's four exercises with fresh agents.

## Risks and rollback

- **Two meanings of "plan".** The Plan stage writes the intent, and Build writes `plan.md`. The route in root `AGENTS.md` says "planning the implementation" so that an agent does not open the wrong document.
- **A second contract.** The new document could restate the clauses (KNOW-12). It says how to do the work and links for the rest.
- **The rule on sending work back exists twice.** It is stated only in `docs/loop/AGENTS.md`; the Design and Build documents link to it.
- **Stages without guidance look built.** Test, Deploy, and Maintain must still read as having no document of their own.
- **Rollback.** Revert the `Accept build` commit. That leaves the accepted contract without its guidance, so `docs/loop/design-stage.md` would name the retired DESIGN-28 again until Build is redone. No data depends on it.

## Alternatives considered

- **Put Build's guidance in `docs/loop/AGENTS.md`.** Every stage would then load it, and BUILD-1 names a separate document.
- **Keep the plan template in its own file.** Plan and Design hold their templates in the stage's document, so the agent loads one file.
- **Keep Build's evidence in a separate file.** BUILD-19 puts it in `plan.md`.

## Open questions

None.

## Departures

## Evidence

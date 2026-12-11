# Spec: AI SDLC Build — accept an implementation plan and build the change

Author: Nikita Furletov. Date: 2026-12-11.

The problem and outcome are in [intent.md](intent.md). This change adds Build's guidance, and moves the rule that work other than an intent is never rejected from Design into the loop.

## Vocabulary

In [`docs/product.md`](../../docs/product.md):

- **Plan** changes: it also names the clauses and scenarios the work proves, rollback, and alternatives, as the intent asks.
- **Built change** is new: the loop already used the words for what Build's second acceptance covers, without defining them.

## Clauses

### Added

- [Build stage](../../docs/behavior.md#build-stage), BUILD-1 to BUILD-19. Beyond the intent's words:
  - BUILD-1 names the path `docs/loop/build-stage.md`, as Plan and Design have theirs.
  - BUILD-9 has the agent's request name the required reviewer, as DESIGN-27 does.
  - BUILD-18 says the implementation continues in the same chat, by the owner's decision below.
  - BUILD-19 keeps Build's evidence in `plan.md`. Test starts in a new chat and reads the repository (LOOP-17), so evidence given only in chat would not reach it.
- [Loop](../../docs/behavior.md#loop), LOOP-28 and LOOP-29: only an intent is rejected, and what happens when the owner sends work back.

### Retired

- DESIGN-28, "A design is accepted or worked on further; it is never rejected." The rule applies to every stage, so LOOP-28 and LOOP-29 hold it once (DESIGN-8).

### Relied on, unchanged

Build follows these clauses, and the Build stage refers to them or leaves them where they are: LOOP-5 to LOOP-8 (owners and acceptance), LOOP-9 (two acceptances), LOOP-12 to LOOP-19 (acceptance commits, holding, and handoff), LOOP-21 to LOOP-24 (findings and owner decisions), LOOP-26 (deployment and maintenance in the plan), DESIGN-29 to DESIGN-31 (the fixed contract, the marker, and unit tests), and KEEP-1 to KEEP-4 (affected documents).

## Scenarios

Balka has no scenario runner. These scenarios are a manual acceptance checklist and have not been run.

### Added

- [`features/build-stage.md`](../../features/build-stage.md), 15 scenarios covering BUILD-1 to BUILD-19.
- In [`features/loop.md`](../../features/loop.md):
  - "Owner sends a plan back with a fix" and "Owner sends a built change back without a fix" cover LOOP-28 and LOOP-29, with LOOP-9 and LOOP-5 for what does not start.
  - "Builder finds that the scope is wrong" covers LOOP-22 and LOOP-23, and the limit in BUILD-14. "Agent plans the changes to delivery and maintenance" covers LOOP-26. LOOP-22 and LOOP-26 had no scenario, and the owner asked for these.

### Changed

- "Owner sends a design back for more work" in [`features/design-stage.md`](../../features/design-stage.md) covers LOOP-28 and LOOP-29 instead of the retired DESIGN-28, and LOOP-5 for Build not starting. Nothing else in it changes.

### Kept behavior

- In [`features/loop.md`](../../features/loop.md): "Build owner accepts the built change" (LOOP-9) and "Verifier reports a finding that changes an accepted scenario" (LOOP-21, LOOP-23).
- In [`features/design-stage.md`](../../features/design-stage.md): "Builder leaves a wrong scenario as accepted", "Builder removes the expected-to-fail marker", and "Builder rewrites unit tests with the code" (DESIGN-29 to DESIGN-31).
- In [`features/plan-stage.md`](../../features/plan-stage.md): "Owner rejects an intent" (PLAN-18, PLAN-19).
- In [`features/knowledge-through-a-change.md`](../../features/knowledge-through-a-change.md): the scenarios for KEEP-1 to KEEP-3.

No scenario covers these clauses that Build relies on: LOOP-2 (the loop guidance links each stage's document), LOOP-14 (a failed commit or push), LOOP-17 (the next stage reads the repository), and KEEP-4 (Build checks each changed claim against its source).

### What the scenarios freeze

- the paths `docs/loop/build-stage.md` and `plan.md` in the change's directory;
- what a plan contains and what the request to accept a built change shows;
- that Build's evidence is kept in `plan.md`;
- that the implementation continues in the chat where the plan was accepted;
- that work other than an intent is revised, never rejected, and that the agent works out the fix when the owner gives none.

They do not freeze the wording or headings of the guidance, the layout of a plan, or any tool.

## Design

### `docs/loop/build-stage.md` (new)

Short parts, linking to [`docs/loop/AGENTS.md`](../../docs/loop/AGENTS.md) for owners, commits, and handoff, and to the Build stage clauses and `features/build-stage.md` for the exact behavior:

- **What Build does.** Design writes the scenarios, Build tries to pass them, and Test verifies that they pass. Build never grades its own work.
- **Reading the design.** BUILD-2.
- **The plan.** BUILD-3 to BUILD-8, with a template to copy. It links to [`docs/project-knowledge.md`](../../docs/project-knowledge.md#keeping-it-current) for affected documents and to "Delivery and maintenance" in `docs/loop/AGENTS.md` for procedures.
- **Accepting the plan.** BUILD-9 and BUILD-18. The commit is `Accept plan: <change title>`.
- **Building.** BUILD-10 to BUILD-14: with a runner, without one, the fixed contract, findings, documents, and departures.
- **Accepting the built change.** BUILD-15 to BUILD-17 and BUILD-19. The commit is `Accept build: <change title>`, and then Test starts in a new chat.

### Other documents

- `docs/loop/AGENTS.md`:
  - The Build line and the paragraph on stage documents link to the new document.
  - "Owners and acceptance" gains the rule of LOOP-28 and LOOP-29, and says that implementation follows the accepted plan in the same chat.
- `docs/loop/design-stage.md`: "Not accepted" links to the loop's rule instead of stating its own, and no longer names DESIGN-28. It keeps that a change the owner no longer wants returns to Plan.
- Root `AGENTS.md`: "Where to start" routes planning or building a change to `docs/loop/build-stage.md`. Verifying keeps its route to `docs/loop/AGENTS.md`.
- `docs/product.md`: the current scope lists Build's guidance, and the paragraph on stage guidance names Plan, Design, and Build as having their own.

Until Build, `docs/loop/design-stage.md` still names DESIGN-28. Its text agrees with LOOP-28, so nothing misleads in between.

## Delivery and maintenance

This change does not affect how Balka is deployed or maintained. Balka is Markdown, delivered by pushing the accepted commits to the working branch.

## Out of scope

- [Verification setup](../todo.md#other-work), including choosing or building a runner, and [controls](../todo.md#agent-development) that enforce these rules.
- Independent verification, in [Test](../006-ai-sdlc-test/intent.md), and delivery, in [Deploy](../007-ai-sdlc-deploy/intent.md).
- Rejecting an intent after Plan and what happens to work already accepted: "Change state and continuation" in [todo.md](../todo.md#other-work).

## Verification

- Walk through every scenario in `features/build-stage.md`, and the added and changed ones elsewhere, against the changed files. Record the result for each.
- Check that every ID in a `Covers` line is a clause in `docs/behavior.md`, that every Build clause is covered, and that no current document names DESIGN-28. This is a one-off command and is not committed.
- Read the changed documents against "Design" above, and check that their links resolve.
- Run `git diff --check`.
- In Test, run exercises with fresh agents that change no files, and record what each read and answered:
  - "The design of a change is accepted. What do you do before you edit any code, and what does your plan contain?"
  - "The owner says the plan is wrong but not how to fix it. What do you do?"
  - "While building, you find that an accepted scenario cannot pass as written. What do you do?"
  - "All of Build's checks pass and the owner accepted the built change. Is it verified?"

## Fresh-eyes check

An agent with no prior context compared the intent with the draft clauses and scenarios. It found:

- missing: where Build's evidence is kept for Test (now BUILD-19), when the work is finished without a runner (BUILD-10), and the limit on departures (BUILD-14);
- contradicting: LOOP-29 read as applying to a rejected intent, and BUILD-18 as overriding a hold or a return to an earlier stage; both reworded;
- repeated: parts of BUILD-7 and LOOP-29 that DESIGN-30, LOOP-5, and LOOP-9 already say, removed;
- in the scenarios and this spec: expectations that did not prove their `Then`, and incomplete lists of clauses, corrected.

It found no substantive requirement the intent did not ask for. BUILD-9 stays separate from DESIGN-27, which it resembles, because reviewers have been asked for only for designs and plans.

## Open questions

None. The owner answered in chat:

- When the owner says what is wrong but gives no fix, the agent works out the fix itself and does not wait for an answer.
- The implementation continues in the chat where the plan was accepted, because Build is one stage.
- LOOP-22 and LOOP-26 each get a scenario.

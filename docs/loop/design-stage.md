# Design

Design turns an accepted intent into what the project promises: the vocabulary, the clauses, and the scenarios, agreed in that order before any code is written. The accepted design goes to Build. Owners, acceptance commits, and handing off to the next stage follow [`docs/loop/AGENTS.md`](AGENTS.md). The exact behavior is in the [Design stage](../behavior.md#design-stage) clauses and [`features/design-stage.md`](../../features/design-stage.md).

## Vocabulary first

Work through the layers in order, each before the one that depends on it (DESIGN-2, DESIGN-3):

1. Add new or renamed terms to [`docs/product.md`](../product.md).
2. Write the clauses in [`docs/behavior.md`](../behavior.md), using those terms.
3. Write the scenarios in [`features/`](../../features/) that cover the clauses.

Design writes no implementation code.

## Writing clauses

A project's accepted requirements are clauses in one `docs/behavior.md`, under the heading of their feature (DESIGN-4 to DESIGN-8).

- **Form.** A list item `**PREFIX-n.**` followed by one sentence or two. The feature's heading has a short description and links to the feature's scenario file. A new feature gets a short uppercase prefix, such as `IMPORT`.
- **One requirement each.** A clause holds one requirement that can change on its own. Split a compound one.
- **Absences.** When a condition changes the outcome, say what does not happen as well, for example that nothing is imported when the preview is not confirmed.
- **Once.** State a rule in one clause, and refer to it by its ID elsewhere.
- **IDs.** A clause keeps its ID when its text changes, and IDs are never renumbered. A new clause takes the next number after the highest its feature has ever used, retired ones included; Git shows them, for example `git log -p docs/behavior.md`.
- **Retiring.** Delete a retired clause from `docs/behavior.md`. The spec that retires it records its ID and why. Its ID is not reused.

## Writing scenarios

Each feature has one scenario file in `features/`, written in a language that suits the repository (DESIGN-9 to DESIGN-15). A scenario is readable and executable as written; there is no separate scenario text and no step code. It has:

- a name that says who acts and what they do;
- `Given`, exactly one `When`, and a `Then` that states the promise;
- the IDs of the clauses it covers;
- the expectations that check its `Then`, and nothing beyond it.

Because a scenario asserts only what proves its `Then`, behavior a change adds gets new scenarios instead of changing accepted ones. A scenario with two actions becomes two scenarios.

In a programming language, a scenario is one test: its name has the actor and the action, `Given`, `When`, and `Then` are marked as the language allows, the covered IDs are in a form the runner reads, and the expectations are assertions. Where the runner can, it rejects a scenario that covers an unknown ID and lists the clauses no scenario covers.

A project without a runner writes the same shape as a Markdown checklist, as Balka's own `features/` files do, and its spec says the scenarios have not been run. Copy this block:

```markdown
## <Actor> <does something>

Covers: <PREFIX-n>, <PREFIX-m>

- Given <the starting state>
- And <more of the starting state, if needed>
- When <the one action>
- Then <the promise>
  - [ ] <An expectation that checks the promise.>
```

Whoever proposes a scenario says what behavior it would freeze and how it would couple to the implementation.

## The spec

Design edits `docs/product.md`, `docs/behavior.md`, and `features/` directly. The change's `spec.md` links to them and copies no clause or scenario (DESIGN-16 to DESIGN-21, LOOP-25):

- **Vocabulary.** The terms added, changed, or retired.
- **Clauses.** A link to each clause the change adds, changes, or retires, and why for each change to existing behavior.
- **Scenarios.** A link to each scenario the change adds, changes, or retires, why for each change, and the scenarios that cover behavior the change keeps. Report kept behavior that no scenario covers to the owner in chat; do not invent a scenario to fill the gap. Without a runner, say that the scenarios have not been run.
- **Design.** What Build plans against.
- **Delivery and maintenance.** Whether the change affects how the project is deployed or maintained.
- **Out of scope.** Related work the change leaves out, linked to its item in `balka/todo.md` or its intent where there is one.
- **Verification.** How the change will be checked: the scenarios to run or, without a runner, to walk through by hand, other checks such as link or coverage checks, and any exercises with fresh agents that Test runs.
- **Open questions.** Ask each one in chat and record the owner's answer.

Copy this template:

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

## Running the new scenarios

Where there is a runner, run the new scenarios before asking for acceptance (DESIGN-22 to DESIGN-24):

- Show the owner that each fails because the behavior is missing. An error in setup, such as a missing fixture, is not that failure; do not present it as one.
- List each new scenario that already passes, with the reason, so the owner can tell real coverage from a check that tests nothing.
- Keep the project's shared checks passing while the new scenarios fail on purpose, by a separate branch or an "expected to fail" marker, as the project chooses.

## Fresh-eyes check

Before asking for acceptance, start an agent with no prior conversation (DESIGN-25). Give it the intent and the diff of `docs/product.md`, `docs/behavior.md`, and `features/`, and ask it to report requirements that are missing and requirements added without being asked for. It changes no files. Pass its findings to the owner with the request for acceptance.

## Review and acceptance

- **The request.** Present every added, changed, or retired clause for the owner to read; the owner reads the scenarios as closely as the change needs. When the project's documents name a reviewer that this design needs, name them so the owner can consult them (DESIGN-26, DESIGN-27).
- **Accepted.** Commit as [Ending a stage](AGENTS.md#ending-a-stage) says, with `Accept design: <change title>`. The commit holds the spec and the changes to `docs/product.md`, `docs/behavior.md`, and `features/`. Then start Build as [Starting the next stage](AGENTS.md#starting-the-next-stage) says.
- **Not accepted.** Revise the design as [Not accepted](AGENTS.md#owners-and-acceptance) in the loop says, and ask again; there is no rejection commit, and Build does not start. If the owner no longer wants the change at all, that is a decision about the intent, and it returns to Plan.

## After acceptance

The accepted clauses and scenarios are the contract, and Build changes only the implementation (DESIGN-29 to DESIGN-31). Build's only edit to a scenario file is removing the marker that let a scenario fail on purpose. Unit tests belong to the implementation and change with it. Any other change to a clause or a scenario goes back to Design and its owner, as [Where findings go](AGENTS.md#where-findings-go) says.

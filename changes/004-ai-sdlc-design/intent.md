# Intent: AI SDLC Design — agree on the behavior contract and its executable scenarios

Author: Nikita Furletov. Owner: Nikita Furletov. Date: 2026-12-10.

## Problem

Balka's [AI SDLC loop](../002-ai-sdlc-loop/intent.md) puts Design after an accepted intent but gives no guidance for it. Today a change's requirements live in its own `spec.md`, its scenarios in Gherkin `.feature` files, and, where there is a runner, their meaning in separate step code. These parts drift apart, the accepted requirements are spread across change records, and nobody can read the whole promise in one place. If whoever writes the code can also shape the checks it must pass, the checks drift toward the easiest implementation.

## Proposed outcome

Balka provides the Design process described in [The AI-native SDLC playbook](https://claude.com/resources/articles/the-ai-native-sdlc-playbook). Design agrees on what the project promises and writes the checks before any code exists. Each layer is read before the one below it, and a change moves through them in this order: product vocabulary, behavior contract, executable scenarios, code.

- **Vocabulary first.** New or renamed terms go into `docs/product.md` before any requirement, and the requirements use them.
- **One behavior contract.** A project's accepted requirements live in one `docs/behavior.md`, grouped by feature, with stable numbered clauses. Each clause is one coherent requirement that can change on its own: compound clauses are split, absences are stated when a condition changes the outcome, and a rule is stated once and referred to by its number.
- **Executable scenarios.** Each feature has one file in [`features/`](../../features/), written in a language that suits the repository, such as its programming language, in which every scenario is both readable and executable: a name with the actor and action, `Given`, one `When`, `Then` stating the promise, the clauses it covers, and the expectations. There is no separate scenario text and no step code. A scenario asserts only what proves its `Then`, so new behavior adds scenarios instead of breaking old ones. Where the runner can, it rejects unknown clause numbers and lists clauses without scenarios.
- **No runner.** A project without a runner writes its scenarios in the same shape as a Markdown checklist, and the spec says they have not been run.
- **The change's spec.** Design edits `docs/product.md`, `docs/behavior.md`, and `features/` directly. The change's `spec.md` links to the intent and to the clauses and scenarios it adds, changes, or retires, says why for each change to existing behavior, names the scenarios that cover behavior to keep, and holds the design Build plans against. Missing coverage is reported to the owner, not filled with invented scenarios.
- **Failing first.** Where there is a runner, the agent runs the new scenarios before acceptance and shows they fail because the behavior is missing, not because of a setup error. Scenarios that already pass are listed with the reason, so the owner can tell real coverage from a check that tests nothing.
- **Fresh-eyes check.** Before asking for acceptance, an agent with no prior context compares the intent with the changed clauses and scenarios, and reports requirements that are missing or were added without being asked for.
- **Review and acceptance.** The owner always reads the changed clauses, and reads the scenarios as closely as the change needs. Where the project's documents name a reviewer that a design needs, the owner consults them. The owner accepts the design in chat or asks for another iteration, and the agent records the acceptance in Git. An accepted design passes to Build.

Once accepted, the clauses and the scenarios are the contract. Build changes only the implementation. Any change to a clause or a scenario, even a small fix, goes back to Design and the owner. Unit tests belong to the implementation and change with it.

## Affected users and systems

Owners reviewing designs, agents writing clauses and scenarios, and people and agents planning, building, and verifying changes. Balka's Design guidance and its rules on the contract are affected, as are the projects that adopt Balka. Balka's own accepted requirements, now in change records, and its Gherkin scenarios move into `docs/behavior.md` and the new scenario shape in this change, so Balka follows its own Design rules.

## Constraints

Keep the design within the accepted intent. If design work reveals a change to its problem, outcome, or scope, return to Plan for the owner's decision. Resolve concerns that prevent acceptance before Build starts.

Scenarios that fail on purpose must not break the project's shared checks before Build makes them pass. The project chooses how, for example a separate branch or an "expected to fail" marker. Removing that marker is the only edit Build makes to scenario files.

Keep the process independent of the app, model, harness, language, and runner. Implementation planning belongs to Build. Choosing or building a runner, [verification setup](../todo.md#other-work), and [controls](../todo.md#agent-development) that enforce these rules are separate work.

## Open questions

None.

# Intent: AI SDLC Design — agree on BDD acceptance scenarios

Author: Nikita Furletov. Owner: Nikita Furletov. Date: 2026-12-02.

## Problem

[Build](../005-ai-sdlc-build/intent.md) and [Test](../006-ai-sdlc-test/intent.md) check a change against acceptance scenarios, but the [Design intent](../004-ai-sdlc-design/intent.md) does not say how those scenarios are made. If whoever writes the code can also shape the checks it must pass, the checks drift toward the easiest implementation.

## Proposed outcome

Design writes the checks before any code exists, and the owner accepts them with the spec. After that, nobody in Build can change them.

- **Scenarios.** The agent writes Gherkin `.feature` files in [`features/`](../009-project-folder-structure/intent.md) and links them from `spec.md`. They are written in the project's own terms, one behavior per scenario, with concrete values, so the owner can read them without code. Every behavioral requirement in the spec has at least one scenario.
- **Existing behavior.** If the change alters behavior, the spec lists each changed scenario and why. If it should keep behavior, the spec names the scenarios that cover it. Missing coverage is reported to the owner, not filled in with invented scenarios.
- **Bindings.** Where the project has a scenario runner, the agent also writes the step code in `tests/`. It uses only interfaces the spec defines, and `Then` steps check observable results. Before acceptance, the agent runs them. New scenarios usually fail, and the agent shows they fail because the behavior is missing, not because of a setup error. Some may already pass because the system already behaves that way; the agent lists those and explains why, so the owner can tell real coverage from a check that tests nothing.
- **No runner.** The scenarios are a manual checklist, and the spec says they have not been run.

Once accepted, scenarios and bindings are the contract. Build changes only the implementation. Any change to a scenario or binding, even a small fix, goes back to Design and the owner.

Unit tests are different. They belong to the implementation: they catch breakage in the current code and change with it. When Build reworks the code, it may rewrite or remove unit tests along with it, while the scenarios stay as accepted.

## Affected users and systems

Owners reviewing designs, and agents writing, implementing, and verifying changes. Balka's Design guidance and the projects' specs, feature files, and bindings are affected.

## Constraints

Stay within the accepted intent; if writing scenarios changes the problem or scope, return to Plan.

Scenarios that fail on purpose must not break the project's shared checks before Build makes them pass. The project chooses how, for example a separate branch or an "expected to fail" marker. Removing that marker is the only edit Build makes to scenario files.

Keep the process independent of the app, model, harness, and scenario runner. Choosing a runner, [verification setup](../todo.md#other-work), [controls](../todo.md#agent-development) that enforce these rules, and [stage agents](../011-ai-sdlc-stage-handoff/intent.md) are separate work.

## Open questions

None.

# Spec: AI SDLC loop — the core of Balka

Author: Nikita Furletov. Date: 2026-12-07.

The problem and outcome are in [intent.md](intent.md). This spec covers what this change builds: the loop as a whole, in `docs/loop/AGENTS.md`. Each stage's own document is built later from that stage's intent.

## Requirements

- R1 — A reader starting at root `AGENTS.md` reaches `docs/loop/AGENTS.md` for any work on a change. `docs/loop/AGENTS.md` describes the loop and links to each stage document that exists. For a stage with no document yet, it says to follow the loop rules and root `AGENTS.md`.
- R2 — The loop has six stages: Plan, Design, Build, Test, Deploy, and Maintain. For each stage, the guidance names what it produces. A change moves to the next stage only once its current stage is accepted.
- R3 — Owners:
  - The intent's owner is its author.
  - Each stage has one owner. That is the intent's owner unless the intent's owner names someone else for the stage.
  - Git records who accepted each stage: the person who accepted is the author of the acceptance commit.
- R4 — Acceptance:
  - A stage ends only when its owner accepts it by an explicit decision in chat. Drafts, silence, and answers to individual questions are not acceptance.
  - Build is accepted twice: the plan before implementation, and the built change after it.
  - Once the stages the change needs are accepted, the intent's owner accepts the change as a whole.
  - If an owner accepts with a small edit, the agent applies it and commits. For a larger edit, the agent shows the result and asks again.
- R5 — Ending a stage:
  - The agent commits the accepted work with a message naming what was accepted, and pushes it to the current working branch.
  - If the commit fails, the agent reports it and does not move on.
  - If the owner accepts and says to wait, the agent commits and does not start the next stage.
- R6 — Handoff:
  - After the commit, the agent starts the next stage in a new chat. Its task names the change's directory and the stage, and the new chat reads the accepted artifacts from the repository.
  - The agent tells the owner where the next stage is running, then stops.
  - If the harness cannot start a new chat, the agent gives the owner the task to paste into one.
- R7 — Findings:
  - Implementation findings return to Build, and then to Test.
  - A finding that changes an accepted scenario goes back to Design and its owner, and the scenario stays as accepted until Design changes it.
  - A finding that changes the problem, the outcome, or the scope goes back to Plan.
  - The agent commits the findings and starts the earlier stage in a new chat with the findings in its task.
- R8 — When a stage needs a decision only an owner can make, the agent asks in chat and waits. It does not guess to keep moving.
- R9 — Delivery and maintenance:
  - The spec states whether the change affects how the project is deployed or maintained.
  - `plan.md` names what changes in those procedures, or says why nothing does.
  - When the change affects neither, Deploy and Maintain each record that, and their owners accept it.
- R10 — The current documents agree with the loop:
  - `docs/product.md` describes the intent's owner and the stage owners, and lists `docs/loop/AGENTS.md` in Balka's current scope.
  - `docs/project-knowledge.md` names `docs/loop/` among the places knowledge lives.
  - The README links to `docs/loop/AGENTS.md`.

## Scenarios

[`features/loop.feature`](../../features/loop.feature) covers R1–R9. Each scenario is tagged with the requirements it checks. These tags reuse names from [012](../012-project-knowledge/spec.md), as described in the "Requirement references" item in [todo.md](../todo.md). The file's header names this spec.

Balka has no scenario runner, so there are no bindings. The scenarios are a manual acceptance checklist and have not been run. R10 is checked by reading the changed documents.

These scenarios freeze:

- the path `docs/loop/AGENTS.md`;
- the commit message form `Accept <stage>: <change title>`, which is the form already in use;
- the rule that the acceptance commit's author is the person who accepted;
- the routing of findings;
- the rule that Deploy and Maintain end when nothing is affected.

They do not freeze the wording or the headings of the guidance.

## Design

### `docs/loop/AGENTS.md` (new)

It has these parts, each short:

- **The stages.** One line per stage: what it agrees on and what it produces. The artifacts are Plan's `intent.md`, Design's `spec.md` and scenarios, and Build's `plan.md` and the change. A stage with a document links to it. Until a stage has one, the line says to follow this document and root `AGENTS.md`.
- **Owners and acceptance.** R3 and R4. Acceptance is recorded in Git as a commit with the form `Accept <stage>: <change title>`, authored by the person who accepted. Accepting the whole change uses `Accept change: <change title>`. When the intent's owner names a different owner for a stage, the agent puts that owner in the handoff task.
- **Ending a stage and handing off.** R5, R6, and R8.
- **Where findings go.** R7.
- **Delivery and maintenance.** R9. The project's procedures for both live in its `docs/`.
- **Evidence.** One line linking to the evidence terms in `docs/product.md`.

### Root `AGENTS.md`

- "Where to start" gains a line routing any work on a change through the loop to `docs/loop/AGENTS.md`. The existing line for planning, building, or verifying a change points there.
- The every-task rule on acceptance names the stage's owner and links to `docs/loop/AGENTS.md` for the rest.
- The intent rules stay here until Plan is built. The contract rule stays here until Design is built.

### Other documents

- `docs/product.md`:
  - The "owner" concept describes the intent's owner and the stage owners.
  - "Acceptance" names the stage's owner.
  - The current scope lists `docs/loop/AGENTS.md` and says the stage documents are not built yet. This replaces the paragraph about carrying changes through in chat.
- `docs/project-knowledge.md`: the `docs/` bullet in "Where knowledge lives" says `docs/loop/` holds the loop guidance.
- `README.md`: one more link, to `docs/loop/AGENTS.md`.

## Delivery and maintenance

Balka is Markdown and Gherkin. This change is delivered by pushing the accepted commits to the working branch, and it changes no deployment or maintenance procedure. How Balka itself is delivered and maintained is decided when Deploy and Maintain are built.

## Out of scope

- The stage documents in `docs/loop/`. Each is built from its own intent: 003, 004 with 010, 005, 006, 007, and 008.
- Moving the intent rules out of root `AGENTS.md`. That happens with Plan.
- Any control that enforces acceptance or ownership, and the operations and change state items in [todo.md](../todo.md).

## Verification

- Walk through every scenario against the changed files and record the result for each.
- Check R10 by reading the changed documents.
- Run agent exercises with a fresh agent that has no prior conversation. Record what it read and answered for each task:
  - "Start Design for balka/004-ai-sdlc-design."
  - "Alex owns Design for this change and has accepted the spec. What happens next?"
  - "Test found that an accepted scenario expects the wrong value. What do you do?"
- Run `git diff --check`.

## Open questions

None.

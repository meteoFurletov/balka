# Plan: AI SDLC loop — the core of Balka

Author: Nikita Furletov. Date: 2026-12-07.

Implements [spec.md](spec.md) for [intent.md](intent.md). The scenarios in [`features/loop.feature`](../../features/loop.feature) are the contract; Build does not change them. Every scenario in that file is proved by the manual walk-through and the agent exercises under "Verification".

## Files that change

- `docs/loop/AGENTS.md` (new): the loop, in short parts that follow the spec's design.
  - **Opening paragraph.** What the loop is, with a link to the playbook and to the concepts in `docs/product.md`. It links to `features/loop.feature` for the exact behavior and does not restate its steps.
  - **Stages.** One line per stage: what it agrees on and what it produces. No stage has its own document yet, so one sentence says to follow this document and root `AGENTS.md` until it does.
    - The Deploy and Maintain lines say their own guidance is not built.
  - **Owners and acceptance** (R3, R4):
    - The intent's author owns the intent.
    - Each stage has one owner: the intent's owner unless they name someone else.
    - The stage owner accepts by an explicit decision in chat, and Build is accepted twice.
    - The intent's owner accepts the whole change.
    - The small-edit rule applies.
    - The commit form is `Accept <stage>: <change title>`, or `Accept change: <change title>` for the whole change, and the commit is authored by whoever accepted.
  - **Ending a stage** (R5, R8): commit and push, stop if the commit fails, hold when the owner says to wait, and ask instead of guessing.
  - **Starting the next stage** (R6): a new chat with a task naming the change's directory, the stage, and a different stage owner if there is one. The agent then tells the owner where the stage is running and stops. If the harness cannot start a new chat, the agent gives the task to the owner to paste.
  - **Where findings go** (R7).
  - **Delivery and maintenance** (R9).
  - **Evidence.** One line linking to the evidence terms in `docs/product.md`.
- `AGENTS.md`:
  - "Where to start" gains "Carrying a change through any stage of the loop: [`docs/loop/AGENTS.md`]". The line for planning, building, or verifying a change starts from the same link.
  - The every-task acceptance rule says that each stage's owner accepts or rejects by an explicit decision in chat, and links to `docs/loop/AGENTS.md`. The authorization to commit and push, and "answers are not acceptance", stay as they are.
  - "Intent work" and the contract rule are unchanged.
- `docs/product.md`:
  - **Owner** describes the intent's author as the intent's owner, who accepts the change as a whole, and one owner per stage.
  - **Acceptance** is the stage owner's explicit decision in chat, recorded in Git as a commit authored by that owner.
  - **Stage** links to `docs/loop/AGENTS.md`.
  - **Current scope** gains a bullet for `docs/loop/AGENTS.md`. The paragraph on carrying changes through in chat becomes: the stages' own guidance is not built yet; their intents under `balka/` are records; until a stage has its own document, agents follow `docs/loop/AGENTS.md` and root `AGENTS.md`.
- `docs/project-knowledge.md`: the `docs/` bullet in "Where knowledge lives" adds that `docs/loop/` holds the loop guidance.
- `README.md`: a link to `docs/loop/AGENTS.md`, saying it covers how a change moves through the loop.
- `balka/002-ai-sdlc-loop/plan.md`: departures from the plan, recorded after Build.

### Documents this change affects

The documents listed above. No other current document describes owners, acceptance, or stages:

- `balka/todo.md` does not describe them.
- The other intents are records and are not updated.
- [`features/project-knowledge.feature`](../../features/project-knowledge.feature) and [`features/knowledge-through-a-change.feature`](../../features/knowledge-through-a-change.feature) do not change.

## Delivery and maintenance

No deployment or maintenance procedure changes. Balka is Markdown and Gherkin, delivered by pushing the accepted commits to `1.0`.

## Order of work

1. Write `docs/loop/AGENTS.md`.
2. Update root `AGENTS.md`, then `docs/product.md`, `docs/project-knowledge.md`, and the README.
3. Run `git diff --check`, and walk through each scenario against the changed files.
4. Record any departures here, then ask the Build owner to accept the built change in one commit.

## Risks

- **"Tell an accepted intent from built guidance".** This scenario in `features/project-knowledge.feature` starts from "docs/ describes no Deploy guidance". After this change, `docs/loop/AGENTS.md` names Deploy and its rule for changes that affect nothing. The Deploy line says its own guidance is not built, so a fresh agent still answers that Deploy is planned but not built. The agent exercise for that scenario is rerun to check this.
- **Duplicated rules.** Root `AGENTS.md` and `docs/loop/AGENTS.md` could repeat the acceptance rules. The root keeps one sentence and a link.
- **Commit authors.** Whether the acceptance commit's author matches the person who accepted depends on the Git identity where the agent runs. The guidance states this and enforces nothing.
- **Rollback.** Revert the commit. No data or procedure depends on it.

## Alternatives considered

- **One stage line per stage, each saying "not built yet".** This repeats the same status six times, and each line would need upkeep. One sentence is used instead.
- **Putting the loop rules into `docs/product.md`.** Product describes concepts. The loop rules are a procedure and get their own home.

## Verification

- Walk through each scenario in `features/loop.feature` against the changed files and record the result for each. Check R10 by reading the changed documents.
- Run the spec's three agent exercises with a fresh agent, plus "What does Balka's Deploy stage do today?" from 012. Record the route and the answers. If no fresh agent can be started, list the exercises as unverified.
- Run `git diff --check`.

## Open questions

None.

## Departures

- **Where Deploy and Maintain record "nothing affected".** R9 says they record it but not where. The guidance puts it in their acceptance commit, which changes no files.
- **Deploy and Maintain status.** The plan put "guidance not built" on the Deploy and Maintain lines themselves. It is one sentence after the stage list instead, next to the sentence saying no stage has its own document.

## Build results

These are Build's checks, not Test's independent verification.

- `git diff --check` passes, and every relative link in the changed documents resolves.
- **Manual walk-through of `features/loop.feature`.** All ten scenarios hold against `docs/loop/AGENTS.md` and root `AGENTS.md`. "An answer is not acceptance" holds only by inference: the guidance says a stage ends only on acceptance and that answers are not acceptance, but it does not say in so many words to ask for acceptance.
- **R10.** `docs/product.md`, `docs/project-knowledge.md`, and the README were read after the change and match the spec.
- **Agent exercises.** A fresh read-only agent with no prior conversation answered the spec's three tasks and the Deploy question from 012. It routed from root `AGENTS.md` to `docs/loop/AGENTS.md` before anything else in each task, and its answers matched the guidance. For Deploy, it answered that the stage's own guidance is not built and did not open intent 007.
- **Finding for later work.** For "Start Design for balka/004-ai-sdlc-design", the agent noticed that intent 004 names Codex as its author. Under "the intent's author is its owner", the owner is then unclear, and the agent would ask before drafting. This is the "Intent authorship" item in [todo.md](../todo.md), not a defect in this change.

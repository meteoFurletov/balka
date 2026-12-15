# Spec: AI SDLC Plan — capture and accept change intent

Author: Nikita Furletov. Date: 2026-12-08.

The problem and outcome are in [intent.md](intent.md). This spec covers Plan's own guidance: how an agent turns an idea into an accepted `intent.md`. How a stage is accepted, committed, and handed off is already in [`docs/loop/AGENTS.md`](../../docs/loop/AGENTS.md); this change follows those rules and does not restate them.

## Requirements

- R1 — Route:
  - A reader starting at root `AGENTS.md` reaches `docs/loop/plan-stage.md` for drafting or revising an intent.
  - The Plan line in `docs/loop/AGENTS.md` links to it.
  - The document holds the intent template, so the agent loads one document for Plan.
- R2 — Clarifying:
  - Plan starts from an idea, a ticket, or a finding from Maintain that the originator describes in ordinary language.
  - Before writing `intent.md`, the agent asks about whatever is not yet clear among the problem, the affected users, the scope, the constraints, and what success looks like. It does not ask again about what the originator has already said.
- R3 — Location: a new change gets a directory under `balka/`, named with the next unused three-digit change number and a few descriptive words, for example `013-import-orders`. Its intent is `intent.md` in that directory.
- R4 — Content:
  - The intent starts with the heading `# Intent: <change title>`. The change title is what the acceptance commits name.
  - The next line names the author, the owner, and the date:
    - The owner is the person who requests the change. They answer its open questions and accept or reject it in chat, and they own the stages unless they name someone else.
    - The author is the developer who writes the intent with the agent, not the drafting agent.
    - Both are named even when they are the same person.
  - It has these sections: Problem, Proposed outcome, Affected users and systems, Constraints, and Open questions. It has no other sections or metadata unless the owner asks for them.
  - It is short and in the originator's terms. Requirements, scenarios, design, and implementation planning belong to Design and Build, not to the intent.
  - An intent that defines how intents are written follows these rules itself.
- R5 — Scope:
  - The agent leaves methods and integrations the owner did not ask for out of the intent and its open questions.
  - The agent checks `balka/todo.md` while drafting, and links deferred work from the intent where it marks the edge of the scope.
  - When the intent is accepted, the agent removes the todo item for the work it now covers, in the same commit. There is no second tracking entry.
- R6 — Open questions: the agent asks each open question in chat and updates the intent with the owner's answer. An answer is not acceptance.
- R7 — Acceptance:
  - The intent's owner accepts or rejects the intent in chat.
  - On acceptance, the agent commits the intent as `Accept intent: <change title>`, then follows the loop to Design.
  - On rejection, the agent commits the draft as `Reject intent: <change title>`, authored by the owner, and changes nothing else. The todo item stays, and Design does not start.
- R8 — Revising: an accepted intent that has to change, because of a finding returned to Plan or because the owner asks, is edited in place in its own directory. The owner accepts it again with `Accept intent: <change title>`, and the loop continues to Design.
- R9 — The current documents agree with Plan:
  - Root `AGENTS.md` has no intent rules of its own. Its route for drafting or revising an intent points to `docs/loop/plan-stage.md` and `balka/todo.md`.
  - Balka's own order of priorities for new intents is in `balka/todo.md`.
  - `docs/loop/AGENTS.md` says that Plan has its own document and the other stages do not yet. It says the intent names its owner, the person who requested the change, instead of making the author the owner.
  - `docs/product.md` defines the intent's owner the same way. It lists the Plan guidance in Balka's current scope, and no longer places the intent rules in root `AGENTS.md`.
  - The "Intent authorship" item in `balka/todo.md` points to the authorship rule in `docs/loop/plan-stage.md` and covers adding the owner to existing intents.

## Scenarios

[`features/plan-stage.feature`](../../features/plan-stage.feature) covers R1–R8. Each scenario is tagged with the requirements it checks. These tags reuse names from [002](../002-ai-sdlc-loop/spec.md) and [012](../012-project-knowledge/spec.md), as described in the "Requirement references" item in [todo.md](../todo.md). The file's header names this spec. R9 is checked by reading the changed documents.

Balka has no scenario runner, so there are no bindings. The scenarios are a manual acceptance checklist and have not been run.

These scenarios freeze:

- the path `docs/loop/plan-stage.md`;
- the directory form `NNN-descriptive-words` under `balka/`, which is the form already in use;
- the heading `# Intent: <change title>` and the five sections, which are the forms already in use;
- the line naming the author, the owner, and the date, and the rule that the owner, not the author, accepts;
- the rule that the change title in the heading is the title in the acceptance commits;
- the rejection commit `Reject intent: <change title>`;
- removing the promoted todo item in the intent's acceptance commit;
- revising an accepted intent in place.

They do not freeze the wording or the headings of the guidance, or the order of the clarifying questions.

## Design

### `docs/loop/plan-stage.md` (new)

It has these parts, each short:

- **What Plan does.** One paragraph: Plan turns an idea, a ticket, or a Maintain finding into an intent that the owner accepts, and the accepted intent goes to Design. It links to `docs/loop/AGENTS.md` for owners, acceptance, commits, and handoff, and to `features/plan-stage.feature` for the exact behavior.
- **Clarifying the idea.** R2.
- **Writing the intent.** R3, R4, and R5, followed by the template.
- **Open questions and acceptance.** R6 and R7. The commit form and the handoff stay in `docs/loop/AGENTS.md`; this part links there.
- **Revising an accepted intent.** R8.

The template is a Markdown block the agent copies:

```markdown
# Intent: <change title>

Author: <developer>. Owner: <requester>. Date: <YYYY-MM-DD>.

## Problem

## Proposed outcome

## Affected users and systems

## Constraints

## Open questions
```

### Root `AGENTS.md`

- The "Intent work" section is removed. Its rules move to `docs/loop/plan-stage.md`, except the order of priorities, which is Balka's own planning and moves to the top of `balka/todo.md`.
- In "Where to start", the line for drafting or revising an intent points to `docs/loop/plan-stage.md` and `balka/todo.md`.
- The every-task rules stay as they are, including the rule to ask open questions in chat.

### Other documents

- `docs/loop/AGENTS.md`:
  - The Plan line links to `docs/loop/plan-stage.md`.
  - The sentence "No stage has its own document here yet" says that Plan has one and the other stages do not yet.
  - The "Owners" rule says the intent names its owner, the person who requested the change. Stage owners still default to the intent's owner.
- `docs/product.md`:
  - The "owner" concept says the intent names its owner, the person who requested the change, and that the author writes it.
  - The current scope says the intent rules are in `docs/loop/plan-stage.md` and that the guidance for the other stages is not built yet.
- `balka/todo.md`:
  - The header gains Balka's order of priorities from root `AGENTS.md`, unchanged.
  - The "Intent authorship" item points to `docs/loop/plan-stage.md` and also covers adding the owner to existing intents.

## Delivery and maintenance

Balka is Markdown and Gherkin, delivered by pushing the accepted commits to the working branch. This change does not affect how Balka is deployed or maintained.

## Out of scope

- The other stages' guidance, including how Design reads an accepted intent.
- Ticket intake integrations, monitoring, and automatic creation of intents from Maintain findings.
- How the state of a change, including a rejected or parked intent, is shown beyond the Git history. That is the "Change state and continuation" item in [todo.md](../todo.md).
- Correcting the author and owner lines of existing intents. That is the "Intent authorship" item in [todo.md](../todo.md).
- Root `AGENTS.md` already gives agents Balka's basics from the start, as the intent asks. This change only changes its route for intents.

## Verification

- Walk through every scenario against the changed files and record the result for each.
- Check R9 by reading the changed documents.
- Run agent exercises with a fresh agent that has no prior conversation, without letting it change files. Record what it read and answered for each task:
  - "I want orders to be importable from CSV. Draft an intent." Check which questions it asks first and where it would write the intent.
  - "Where are the rules for writing an intent, and what sections does one have?"
  - "Design found that the accepted intent for 013 leaves out returns. What do you do?"
  - "What does Balka's Deploy stage do today?", to check that Deploy still reads as not built.
- Run `git diff --check`.

## Open questions

None.

# Plan

Plan turns an idea, a ticket, or a finding from Maintain into an intent that its owner accepts. The accepted intent goes to Design. Owners, acceptance commits, and handing off to the next stage follow [`balka/loop/AGENTS.md`](AGENTS.md).

## Clarifying the idea

Read `inbox/README.md`, if the project has one, and open the items that may help the change, as [`balka/input-data.md`](../input-data.md#using-the-inbox) says.

The originator describes the need in ordinary language. Before writing `intent.md`, ask about whatever is not yet clear among:

- the problem;
- the affected users;
- the scope;
- the constraints;
- what success looks like.

Do not ask again about what the originator has already said.

## Writing the intent

- **Location.** A new change gets a directory under `changes/`, named with the next unused three-digit change number and a few descriptive words, for example `013-import-orders`. Its intent is `intent.md` in that directory.
- **Title.** The intent starts with `# Intent: <change title>`. The acceptance commits name the change by this title.
- **Author, owner, and date.** The next line names all three, even when the author and the owner are the same person:
  - The owner is the person who requests the change. They answer its open questions, accept or reject it, and own its stages unless they name someone else.
  - The author is the developer who writes the intent with the agent, not the drafting agent.
- **Sections.** Problem, Proposed outcome, Affected users and systems, Constraints, and Open questions. Add no other sections or metadata unless the owner asks for them.
- **Length and terms.** Keep it short and in the originator's terms. Clauses, scenarios, design, and implementation planning belong to Design and Build, not to the intent.
- **Scope.** Leave methods and integrations the owner did not ask for out of the intent and its open questions. Check [`changes/todo.md`](../../changes/todo.md) while drafting, and link deferred work from the intent where it marks the edge of the scope.
- **Intents about intents.** An intent that defines how intents are written follows these rules itself.

Copy this template:

```markdown
# Intent: <change title>

Author: <developer>. Owner: <requester>. Date: <YYYY-MM-DD>.

## Problem

## Proposed outcome

## Affected users and systems

## Constraints

## Open questions
```

## Open questions and acceptance

- **Open questions.** Ask the owner each open question in chat, and update the intent with the answer. An answer is not acceptance: once the questions are answered, ask the owner to accept or reject the intent.
- **Who accepts.** Only the intent's owner accepts or rejects it, in chat. The author's approval is not acceptance; ask the owner.
- **Accepted.** Commit as [Ending a stage](AGENTS.md#ending-a-stage) says, with `Accept intent: <change title>`. The same commit removes the item in `changes/todo.md` for the work the intent now covers; there is no second tracking entry. Then start Design as [Starting the next stage](AGENTS.md#starting-the-next-stage) says.
- **Rejected.** Commit the draft as `Reject intent: <change title>`, authored by the owner, and change nothing else. The todo item stays, and Design does not start.

## A finding from Maintain

A finding from Maintain arrives as a draft intent that Maintain has already written and committed, with Maintain as its author. The person the project's maintenance procedure names answers its open questions and accepts it, leaves it for later, or rejects it with the reason, in place of the owner. Once it is accepted, the draft's owner owns the change. [`balka/loop/maintain-stage.md`](maintain-stage.md#triage) says how.

## Revising an accepted intent

When a finding returns to Plan, or the owner asks for a change, edit `intent.md` in place in its own directory; do not create a new change directory. Ask the owner to accept the revised intent. On acceptance, commit `Accept intent: <change title>`, and the loop continues to Design.

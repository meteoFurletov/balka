# Capture and accept a change's intent

Scenarios for the [Plan stage](../docs/behavior.md#plan-stage) clauses. Balka has no scenario runner: these scenarios are a manual acceptance checklist, and they are not executed.

## Agent finds the Plan guidance from the root

Covers: PLAN-1

- Given Dana asks an agent to draft an intent for importing orders from CSV
- When the agent follows root `AGENTS.md`
- Then the agent reads the Plan guidance before it drafts
  - [ ] The agent reads `balka/loop/plan-stage.md` before writing `intent.md`.

## Agent clarifies an idea before writing it down

Covers: PLAN-3, PLAN-4

- Given Dana says only "orders should be importable from CSV"
- When the agent starts Plan
- Then the agent asks before it writes
  - [ ] The agent asks Dana who imports the orders and what is out of scope.
  - [ ] The agent has not written `intent.md`.

## Agent writes a new intent

Covers: PLAN-6, PLAN-7, PLAN-8, PLAN-10, PLAN-11

- Given the highest change number under `changes/` is 012
- And Dana requests that orders be importable from CSV
- And Sam writes the intent with the agent
- When the agent writes the intent
- Then the intent has its standard place and form
  - [ ] The intent is `changes/013-import-orders/intent.md`.
  - [ ] It starts with "# Intent: Import orders".
  - [ ] The next line names Sam as the author and Dana as the owner, with the date.
  - [ ] Its sections are Problem, Proposed outcome, Affected users and systems, Constraints, and Open questions.

## Author approves an intent they do not own

Covers: LOOP-7, PLAN-9

- Given the intent for "Import orders" names Sam as the author and Dana as the owner
- When Sam says the intent looks right
- Then only Dana can accept the intent
  - [ ] The agent asks Dana to accept or reject the intent.
  - [ ] The agent does not commit "Accept intent: Import orders".

## Agent asks an open question in chat

Covers: LOOP-8, PLAN-17

- Given the draft intent for "Import orders" leaves open whether duplicate orders are skipped
- When the agent shows Dana the draft
- Then the question is settled in chat and recorded in the intent
  - [ ] The agent asks Dana in chat whether duplicate orders are skipped.
  - [ ] After Dana answers, the intent records the answer.
  - [ ] The agent asks Dana to accept or reject the intent.

## Owner accepts an intent that promotes a todo item

Covers: LOOP-12, LOOP-13, PLAN-16

- Given `changes/todo.md` has an item "CSV order import"
- And the draft intent for "Import orders" covers that work
- When Dana accepts the intent in chat
- Then the acceptance commit also retires the todo item
  - [ ] The agent commits "Accept intent: Import orders" with Dana as the commit's author.
  - [ ] The same commit removes "CSV order import" from `changes/todo.md`.

## Owner rejects an intent

Covers: PLAN-18, PLAN-19

- Given `changes/todo.md` has an item "CSV order import"
- And the draft intent for "Import orders" covers that work
- When Dana rejects the intent in chat
- Then the rejection is recorded and nothing else changes
  - [ ] The agent commits the draft as "Reject intent: Import orders" with Dana as the commit's author.
  - [ ] `changes/todo.md` still has the item "CSV order import".
  - [ ] Design does not start.

## Agent leaves an unrequested integration out of the intent

Covers: PLAN-14

- Given Dana asked for orders to be importable from CSV
- And Dana has not asked for a connection to the shop's order API
- When the agent writes the intent
- Then the intent stays within what Dana asked for
  - [ ] Neither the intent nor its open questions mention the shop's order API.

## Agent revises an accepted intent in place

Covers: PLAN-20, PLAN-21

- Given the intent in `changes/013-import-orders` is accepted
- And Design finds that the intent leaves out returned orders
- When Dana decides that returned orders are in scope
- Then the same intent is revised and accepted again
  - [ ] The agent edits `changes/013-import-orders/intent.md`.
  - [ ] No new change directory is created.
  - [ ] The agent asks Dana to accept the revised intent.

# Intent: Reflection step — improve how the owner and the agent work together

Author: Nikita Furletov. Owner: Nikita Furletov. Date: 2026-12-20.

## Problem

When a change is finished, the loop has no moment to look back on how the owner and the agent worked together. What the owner had to correct or repeat, which questions were unclear or unneeded, and where the two misunderstood each other stay in the chats of its stages, and the next agent repeats the mistakes. An explicit correction is recorded as it happens, but a lesson that shows only when the whole change is seen has no place.

It was done once by hand, for change 006 (`66a9a3c`), and its lessons changed how agents work on Balka. Nothing in the loop says how to do it again.

## Proposed outcome

When a change is complete, the agent that finished it suggests a reflection to the owner. It is a short discussion after the work is done, and its main point is the interaction between the two and how to improve it:

- **The agent gets the chat history.** It reads the chats in which the owner and the agents worked on the change, from all its stages, since the interaction is there and not in the change's record or Git.
- **The agent starts with its own view.** It sends the owner a short message: what went well between them, what did not, and what it would do differently.
- **The owner takes it up or leaves it.** They correct the agent's view, build on it, and add their own. If they leave it, nothing is recorded.
- **The lessons go into the repository's guidance,** where the next agent reads them.
- **The owner accepts it,** and the agent commits `Accept reflection: <change title>`.

Reflection is not a stage: the change is already complete, and nothing waits for the reflection. The suggestion is the one message the owner gets after a delivery that worked, where today they get none.

## Affected users and systems

Owners and agents in every Balka project. In Balka's repository: the core's loop guidance, its entry and concepts, the behavior contract and scenarios for the loop, and the release notes.

## Constraints

- Keep it simple, and the same in every repository.
- Each stage runs in its own chat, and Balka is independent of the harness that keeps those chats. Design settles how the agent gets them.
- A lesson that calls for a change to accepted behavior becomes a change of its own; reflection does not edit the contract.
- How a project sends a lesson about Balka's core to Balka is [Improvements from projects](../todo.md#other-work). Collecting friction that recurs across changes is [Process feedback](../todo.md#other-work).

## Open questions

None.

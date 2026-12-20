# Reflect on how the owner and the agent worked together

Scenarios for the [Reflection](../docs/behavior.md#reflection) clauses. Balka has no scenario runner: these scenarios are a manual acceptance checklist, and they are not executed.

The scenarios describe a project that imports orders. Dana owns the change "Import orders" in `changes/013-import-orders` and all its stages, each of which ran in its own chat. In Design, Dana asked twice for shorter messages. In Build, the agent asked Dana which parser to use, although the accepted spec named it. The project's maintenance procedure names one observation after a delivery.

## Agent finds the reflection guidance from the root

Covers: REFLECT-1

- Given the change "Import orders" is complete
- When an agent asked to reflect on it follows root `AGENTS.md`
- Then the agent reads the reflection guidance before it writes to Dana
  - [ ] The agent reads `balka/loop/reflection.md`.

## Agent suggests a reflection after Maintain

Covers: REFLECT-2, REFLECT-4, REFLECT-6, MAINTAIN-16

- Given the harness lets the agent read the chats of every stage of the change
- When the agent pushes the "Observe" commit that ends Maintain
- Then Dana gets the agent's own view of how the two worked together, drawn from the chats
  - [ ] The agent reads the chats of Plan, Design, Build, Deploy, and Maintain before it writes to Dana.
  - [ ] The agent sends Dana one short message, in the chat where Maintain ran.
  - [ ] The message says what went well, what did not, such as the repeated request for shorter messages, and what the agent would do differently.
  - [ ] The message ends by asking for Dana's view.

## Agent suggests a reflection after Deploy

Covers: REFLECT-2, DEPLOY-15

- Given a project whose maintenance procedure names nothing to observe after a delivery
- When the agent pushes the last "Deliver" commit of a change
- Then the agent that ran Deploy suggests the reflection
  - [ ] The agent sends the suggestion to the intent's owner, in the chat where Deploy ran.
  - [ ] The agent starts no chat for Maintain.

## Agent cannot read the chats of a stage

Covers: REFLECT-4, REFLECT-5

- Given the change "Import orders" is complete
- And its Design ran on another machine, whose chats the agent's access does not reach
- When the agent suggests the reflection
- Then the suggestion rests on the chats the agent read, and says which it did not
  - [ ] The message names Design as the stage whose chats the agent could not read.
  - [ ] The message does not say what happened in the chats of Design.
  - [ ] The agent does not look for or use other access to reach them.

## Owner leaves the suggestion unanswered

Covers: REFLECT-3, REFLECT-7

- Given the agent has suggested a reflection on "Import orders"
- When Dana starts another change without answering
- Then the suggestion lapses, and nothing waited for it
  - [ ] The agent makes no "Accept reflection" commit and changes no file for it.
  - [ ] The agent does not ask Dana about the reflection again.
  - [ ] The new change starts as any other does.

## Owner corrects the agent's view

Covers: REFLECT-8, REFLECT-9

- Given the agent's suggestion says its messages in Design were too long
- When Dana answers that the length mattered less than finding the question at the end, and adds that the agent should look in the spec before asking
- Then the agent proposes lessons that follow Dana's view, and records none yet
  - [ ] The agent shows Dana a rule to put the question first in a message, and a rule to look in the accepted spec before asking.
  - [ ] Each is written as a general rule that does not retell the conversation, and the agent says which of the project's own documents it goes into.
  - [ ] The agent asks Dana to accept the reflection, and commits nothing before Dana does.

## Owner accepts the reflection

Covers: REFLECT-9, REFLECT-10, REFLECT-13, LOOP-12, LOOP-13

- Given the agent has shown Dana two lessons for root `AGENTS.md`
- When Dana accepts the reflection
- Then the lessons are where the next agent reads them
  - [ ] Root `AGENTS.md` holds both rules, and the agent does not keep them in a private memory instead.
  - [ ] The agent commits them as "Accept reflection: Import orders" with Dana as the commit's author.
  - [ ] The agent pushes the commit where the project's documents say accepted work goes.

## Discussion yields no lesson

Covers: REFLECT-7

- Given the agent's suggestion says the two worked well together and proposes nothing to do differently
- When Dana answers that they agree and have nothing to add
- Then the reflection is over, and nothing is recorded
  - [ ] The agent does not ask Dana to accept the reflection.
  - [ ] The agent makes no "Accept reflection" commit.

## Owner accepts a lesson that calls for a change to the contract

Covers: REFLECT-11

- Given an accepted clause says the nightly import report goes to Dana only as a log file
- And the agent has shown Dana the lesson that agents should send a summary instead of pointing Dana to the log, as an item for `changes/todo.md`
- When Dana accepts the reflection
- Then the lesson waits to become a change of its own
  - [ ] The "Accept reflection" commit adds the item to `changes/todo.md`.
  - [ ] The commit edits nothing in `docs/behavior.md` or `features/`.

## Owner accepts a lesson that differs from the core

Covers: REFLECT-9, REFLECT-12

- Given the agent has shown Dana the lesson that in the orders project Design shows a sketch before the clauses, which the core's Design guidance does not ask for
- When Dana accepts the reflection
- Then the lesson becomes the project's own rule
  - [ ] The "Accept reflection" commit writes the rule into the orders project's own documents.
  - [ ] The commit edits nothing in `balka/`.

## Owner of Balka accepts a lesson about the core

Covers: REFLECT-12

- Given a change to Balka's own repository is complete
- And the agent has shown its owner a lesson that calls for an edit to `balka/loop/design-stage.md`, as an item for `changes/todo.md`
- When the owner accepts the reflection
- Then the edit waits to become a change of its own
  - [ ] The "Accept reflection" commit adds the item to `changes/todo.md`.
  - [ ] The commit edits nothing in `balka/`.

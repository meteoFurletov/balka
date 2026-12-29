# Intent: New input data handling way

Author: Nikita Furletov. Owner: Nikita Furletov. Date: 2026-12-29.

## Problem

Sometimes the owner only wants to hand data to the agent: to update what the repository says, such as its docs, or to add context for the work. Balka describes one way to work, a change that goes through the whole loop, and that is too much for this. Nothing says what the agent does with such data, where it goes, or how the owner agrees to the result.

## Proposed outcome

Balka has a small workflow, separate from the loop, for data the owner hands over:

- **The owner gives any data, in any form,** and does not write an intent for it. It can be about the whole project, about a change under way, or material the project uses, such as what a control center gathers for its projects.
- **The agent puts it where it belongs.** It updates the documents that hold those facts, or adds the data where the agents doing the work will find it.
- **What has no use yet waits.** The agent keeps such data unprocessed in one place, with a list of what is there, and extracts what is useful into the documents once there is a use for it. Until then, nobody takes it as true of the project.
- **The agent shows what it changed,** and asks only when the data is unclear or contradicts what the repository says.
- **The owner accepts the result,** and only then the agent commits it.
- **Data that calls for more becomes a change.** When it would change accepted behavior or needs something built, the agent says so and proposes a change instead.

## Affected users and systems

Owners and agents in every Balka project, including Balka's own repository. In Balka: the core's entry, concepts, and guidance, the behavior contract and scenarios, and the release notes.

## Constraints

- Keep it small: lighter than the loop, with no stages and one acceptance.
- Keep it agile: Balka sets no fixed list of the kinds of data it takes.
- It does not change accepted clauses or scenarios; those change only in Design.
- It follows the existing rules for where project knowledge lives and how it is written.
- It works the same in any app, model, or harness.

## Open questions

None.

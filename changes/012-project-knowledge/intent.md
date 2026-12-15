# Intent: Make project knowledge discoverable and keep it current

Author: Nikita Furletov. Owner: Nikita Furletov. Date: 2026-12-04.

## Problem

An agent picking up a change needs to know what the product is for, what its terms mean, and which constraints matter. If that knowledge lives in an earlier chat or is scattered across notes, the agent has to ask again or guess. A proposal described in the same terms as a shipped feature can lead it to build on behavior that does not exist.

## Proposed outcome

A contributor or agent can start at the repository root and find the knowledge needed for the task without reading every document. The README is the repository's front page: what the project is in a few lines, how to run and develop it, and links into `docs/`. Root `AGENTS.md` points from the kind of work to the relevant source: for a change to a user-facing term, for example, start with the project's vocabulary and then follow the link to the behavior that uses it. An agent starts by running `tree docs` to see the maintained documents.

`docs/` holds the project's maintained knowledge: its purpose, users, vocabulary, and important boundaries, and the architecture, conventions, and procedures needed to work on it. The README links to these documents rather than keeping a second copy.

The project records conventions, working commands, and lessons from past mistakes where they help with the next decision. If a build target already defines the checks, guidance names the target and explains when to use it rather than copying its steps. Work that agents repeat becomes a script or command in the repository, so the next agent runs it instead of working it out again.

The change directories under `balka/` are the project's records. Their intents, specs, and plans show what was proposed and decided, and they are not kept in sync as the project changes. Agents open a change's records when working on that change or when asked to; current knowledge lives in `docs/`.

Readers can tell what the project promises, what the implementation or a runtime observation demonstrates, and what someone has only proposed. Project documentation explains the product and points to the [accepted Design contract](../010-ai-sdlc-design-bdd-contract/intent.md) for precise behavior; it does not become a second contract. An open intent or a record is not evidence that a feature works.

When a change touches a documented fact, the agent identifies the affected guidance during planning, checks it against the relevant source, and updates it with the change. A verifier follows the same route a future contributor would use and checks the claim, not just that the link resolves. If a check cannot be run, the agent says what remains unverified. If evidence contradicts an accepted promise, the agent reports the discrepancy rather than rewriting the promise to match the code.

## Affected users and systems

Project owners define the product terms and boundaries; contributors and agents use and maintain that knowledge across changes. The affected repository files are the entry points, maintained project documentation, and the sources they reference.

## Constraints

Use the [project folder structure](../009-project-folder-structure/intent.md) and reuse existing authoritative documents. Do not require a particular stack or agent harness. Project facts belong to the adopting repository. [Reusable guidance and controls](../todo.md#agent-development), [verification setup and project adoption](../todo.md#other-work) are separate work.

## Open questions

None.

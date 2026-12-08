# Plan: AI SDLC Plan — capture and accept change intent

Author: Nikita Furletov. Date: 2026-12-08.

Implements [spec.md](spec.md) for [intent.md](intent.md). The scenarios in [`features/plan-stage.feature`](../../features/plan-stage.feature) are the contract; Build does not change them. A finding that would change them goes back to Design.

## Files that change

- `docs/loop/plan-stage.md` (new). Short parts, in the order of the spec's design:
  - **What Plan does.** One paragraph: Plan turns an idea, a ticket, or a Maintain finding into an intent that its owner accepts, and the accepted intent goes to Design. It links to [`docs/loop/AGENTS.md`](../../docs/loop/AGENTS.md) for owners, acceptance commits, and handoff, and to [`features/plan-stage.feature`](../../features/plan-stage.feature) for the exact behavior.
  - **Clarifying the idea** (R2). The originator describes the need in ordinary language. Before writing `intent.md`, the agent asks about whatever is still unclear among the problem, the affected users, the scope, the constraints, and what success looks like, and does not ask again about what the originator has already said. No fixed order of questions.
  - **Writing the intent** (R3, R4, R5):
    - A new change gets a directory under `balka/`, named with the next unused three-digit number and a few descriptive words, for example `013-import-orders`; the intent is `intent.md` in it.
    - The heading is `# Intent: <change title>`, and that title is the one the acceptance commits name.
    - The next line names the author, the owner, and the date. The owner is the person who requested the change: they answer its open questions, accept or reject it, and own the stages unless they name someone else. The author is the developer who writes it with the agent, never the drafting agent. Both are named even when they are the same person.
    - The five sections and nothing else unless the owner asks. Short, in the originator's terms; requirements, scenarios, design, and implementation planning belong to Design and Build.
    - An intent that defines how intents are written follows these rules itself.
    - Methods and integrations the owner did not ask for stay out of the intent and its open questions.
    - Check [`balka/todo.md`](../todo.md) while drafting, and link deferred work from the intent where it marks the edge of the scope.
    - The template from the spec, as a Markdown block to copy.
  - **Open questions and acceptance** (R6, R7):
    - Ask each open question in chat and record the owner's answer in the intent. An answer is not acceptance, and neither is the author's approval: only the owner accepts or rejects.
    - On acceptance, commit as the loop says, and remove the todo item the intent now covers in that same commit. Link to "Ending a stage" and "Starting the next stage" in `docs/loop/AGENTS.md` instead of repeating the commit and handoff rules.
    - On rejection, commit the draft as `Reject intent: <change title>`, authored by the owner, and change nothing else: the todo item stays, and Design does not start.
  - **Revising an accepted intent** (R8): when a finding returns to Plan or the owner asks, edit `intent.md` in place in its own directory, create no new directory, and ask the owner to accept it again with `Accept intent: <change title>`; the loop then continues to Design.
- `AGENTS.md`:
  - Remove the "Intent work" section.
  - In "Where to start", the intent line becomes "Drafting or revising an intent: [`docs/loop/plan-stage.md`], and [`balka/todo.md`]".
  - Every-task rules are unchanged.
- `docs/loop/AGENTS.md`:
  - The Plan line in "Stages" links to `docs/loop/plan-stage.md`.
  - "No stage has its own document here yet. Until one does, …" becomes: Plan has its own document; the other stages do not yet, and until they do, follow this document and root `AGENTS.md`. The sentences about the `ai-sdlc-<stage>` intents and about Deploy and Maintain stay.
  - "Owners": the intent names its owner, the person who requested the change. Stage owners still default to the intent's owner.
- `docs/product.md`:
  - **Owner** concept: the intent names its owner, the person who requested the change, and the author writes it. The rest of the definition stays.
  - **Current scope**: the `AGENTS.md` bullet keeps only the every-task rules; a new bullet names `docs/loop/plan-stage.md` for capturing and accepting a change's intent. The paragraph on stage guidance says that Plan's guidance is in `docs/loop/plan-stage.md` and the other stages' guidance is not built yet.
- `balka/todo.md`:
  - The header gains Balka's order of priorities, moved unchanged from root `AGENTS.md`.
  - "Intent authorship" checks existing intents against the authorship rule in `docs/loop/plan-stage.md` and covers adding the owner to them. The developer-not-agent wording and "ask the owner if the developer is unclear" stay.
- `balka/003-ai-sdlc-plan/plan.md`: departures and Build results, recorded after Build.

### Rules leaving root `AGENTS.md`

Each rule in "Intent work" has one new home:

- "Until Plan guidance exists, these rules govern intents": removed; Plan guidance now exists.
- Own directory under `balka/`, named with the change number and descriptive words: R3 in `plan-stage.md`.
- Keep unrequested methods and integrations out of intents and their open questions: R5 in `plan-stage.md`.
- The five sections, developer as author, the date, no Core idea or other sections unless requested: R4 in `plan-stage.md`. The "Core idea" mention is dropped; "no other sections or metadata unless the owner asks" covers it.
- An intent defining intents follows its own rules: R4 in `plan-stage.md`.
- `todo.md` handling (check it, link deferred work, remove promoted items, no second entry): R5 and R7 in `plan-stage.md`.
- Order of priorities: the header of `balka/todo.md`.

### Documents this change affects

The documents above. Checked and not affected:

- [`docs/project-knowledge.md`](../../docs/project-knowledge.md) says `docs/loop/` holds the loop guidance, which still covers a stage's own document. Its writing rules already apply to intents through root `AGENTS.md`'s documentation line, which stays.
- [`README.md`](../../README.md) links the main documents and `docs/loop/AGENTS.md`, which now links Plan's document; a second link would add upkeep without a new route.
- [`balka/AGENTS.md`](../AGENTS.md) describes records, which this change does not alter.
- The other feature files do not change. [`features/loop.feature`](../../features/loop.feature) already speaks of the person who owns the intent, not its author.
- Existing intents, including this change's own, name only an author. They are records; adding owners is the "Intent authorship" item, as the spec places it out of scope.

## Delivery and maintenance

No deployment or maintenance procedure changes. Balka is Markdown and Gherkin, delivered by pushing the accepted commits to `1.0`.

## Order of work

1. Write `docs/loop/plan-stage.md`.
2. Move the rules out of root `AGENTS.md` and the priorities into `balka/todo.md`, checking each against the list above so none is lost; update the "Intent authorship" item.
3. Update `docs/loop/AGENTS.md` and `docs/product.md`.
4. Self-check: walk through each scenario, read the changed documents against R9, check that every relative link in the changed files resolves, compare old and new root `AGENTS.md` rule by rule, and run `git diff --check`.
5. Record departures and results here, then ask the owner of Build to accept the built change in one commit.

## Verification

Build's checks are the ones in step 4. The link check is a one-off shell command and is not committed. There is no scenario runner: the walk-through is manual acceptance review, not executed scenarios.

Test runs the spec's four agent exercises with fresh read-only agents that have no part of this conversation, and records what each read and answered. Those exercises use one harness and one model, and the result says so.

## Risks

- **A rule is lost in the move.** The list above maps every "Intent work" rule; Build compares the old and new root `AGENTS.md`.
- **Duplicated acceptance rules.** `plan-stage.md` could restate the commit and handoff rules from `docs/loop/AGENTS.md`. It states only what is Plan's own (the todo removal, the rejection commit, the owner-not-author rule) and links for the rest.
- **The owner-versus-author change ripples.** "The intent's author is its owner" is stated in `docs/loop/AGENTS.md` and `docs/product.md`. Both change in the same commit; a search for "author" across `docs/` and root `AGENTS.md` confirms no other copy.
- **"Tell an accepted intent from built guidance".** Deploy must still read as not built. The paragraphs that change keep saying that only Plan has its own document; Test reruns the Deploy question.
- **Commit authors.** Whether the acceptance or rejection commit's author is the owner depends on the Git identity where the agent runs. The guidance states the rule and enforces nothing.
- **Rollback.** Revert the commit. No data or procedure depends on it.

## Alternatives considered

- **Keep the template in a separate file.** R1 wants one document to load for Plan, so the template sits in `plan-stage.md`.
- **Put the rejection commit form in `docs/loop/AGENTS.md`.** Only Plan has a recorded rejection so far; keeping it in Plan's document avoids a general rule for stages that have not needed one.

## Open questions

None.

## Departures

- **"Intent authorship" wording.** The item now says to ask in chat when the developer or the owner is unclear, instead of "ask the owner if the developer is unclear", since the owner may be the unclear part.
- **Where Plan is linked in `docs/loop/AGENTS.md`.** Besides the Plan line, the paragraph after the stage list names `docs/loop/plan-stage.md` when it says Plan has its own document.
- **"Keep work that is not ready for an intent in `balka/todo.md`".** This root rule has no new line of its own: the header of `balka/todo.md` and the current scope in `docs/product.md` already say it.

## Build results

These are Build's checks, not Test's independent verification. Balka has no scenario runner, so no scenario was executed; the walk-through is manual acceptance review.

- `git diff --check` passes, and every relative link and anchor in the changed documents resolves.
- **Root `AGENTS.md`, rule by rule.** Every rule in the removed "Intent work" section has the home listed under "Rules leaving root `AGENTS.md`". No other rule changed. No current document still says the intent's author is its owner or names "Intent work".
- **R9.** Root `AGENTS.md`, `docs/loop/AGENTS.md`, `docs/product.md`, and `balka/todo.md` were read after the change and match the spec.
- **Walk-through of [`features/plan-stage.feature`](../../features/plan-stage.feature):**
  - **Find the Plan guidance from the root:** holds. The intent line in "Where to start" links `docs/loop/plan-stage.md`, and so does the loop's Plan line.
  - **Clarify an idea before writing it down:** holds. Users and scope are among what the agent asks about before writing `intent.md`. Agent behavior is unverified until Test.
  - **Write a new intent:** holds. The location rule gives `balka/013-import-orders/intent.md` after 012, and the heading, the author-owner-date line, and the sections follow the rules and the template.
  - **The owner accepts, not the author:** holds. "Who accepts" says the author's approval is not acceptance and to ask the owner.
  - **Ask an open question in chat:** holds. The open-questions rule says to ask in chat, record the answer, and then ask the owner to accept or reject.
  - **Accept an intent that promotes a todo item:** holds. The acceptance rule removes the todo item in the acceptance commit, and the loop's "Who accepted" makes the owner its author.
  - **Record a rejected intent:** holds. The rejection rule commits the draft as `Reject intent: Import orders` by the owner, changes nothing else, and does not start Design.
  - **Leave an unrequested integration out of the intent:** holds. The scope rule keeps unrequested integrations out of the intent and its open questions.
  - **Revise an accepted intent in place:** holds. The revision rule edits the intent in its own directory, creates no new one, and asks the owner to accept again.
- **Agent exercises** are Test's and are unverified here.

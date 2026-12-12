# Behavior

This is Balka's behavior contract: the requirements it has accepted, as clauses grouped by feature. Each feature's scenarios are in its file in [`features/`](../features/), and each scenario names the clauses it covers. A clause keeps its ID when its text changes, and an ID is never reused. Only Design changes a clause, and its owner accepts the change, as [`docs/loop/AGENTS.md`](loop/AGENTS.md) describes.

## Loop

How a change moves through the stages, who accepts each one, and where findings go. Scenarios: [`features/loop.md`](../features/loop.md).

- **LOOP-1.** A reader starting at root `AGENTS.md` reaches `docs/loop/AGENTS.md` for any work on a change.
- **LOOP-2.** `docs/loop/AGENTS.md` links to the document of each stage that has one. For a stage without one, it says to follow `docs/loop/AGENTS.md` and root `AGENTS.md`.
- **LOOP-3.** A change moves through six stages in this order: Plan, Design, Build, Test, Deploy, and Maintain.
- **LOOP-4.** The loop guidance names what each stage produces.
- **LOOP-5.** A change moves to the next stage only once its current stage is accepted. The one exception is that Build hands the built change to Test without acceptance, as TEST-3 says.
- **LOOP-6.** Each stage has one owner: the intent's owner, unless the intent's owner names someone else for that stage.
- **LOOP-7.** A stage ends only when its owner accepts it by an explicit decision in chat.
- **LOOP-8.** Drafts, silence, and answers to individual questions are not acceptance.
- **LOOP-9.** Build is accepted twice: its plan before implementation, and the built change together with Test, once Test passes, as TEST-22 says.
- **LOOP-10.** Once the stages a change needs are accepted, the intent's owner accepts the change as a whole.
- **LOOP-11.** If an owner accepts with a small edit, such as a word or a string, the agent applies it and commits. For a larger edit, the agent shows the result and asks again. The acceptance of Build and Test follows TEST-25 instead.
- **LOOP-12.** The agent commits accepted work as `Accept <step>: <change title>` and pushes it to the current working branch. The step is `intent` for Plan, `design` for Design, `plan` for Build's plan, `build and test` for the built change and Test together, `deploy` or `maintain` for the later stages, and `change` for the change as a whole.
- **LOOP-13.** The author of an acceptance commit is the person who accepted.
- **LOOP-14.** If the commit or the push fails, the agent reports it and does not move on.
- **LOOP-15.** If the owner accepts and says to wait, the agent commits and does not start the next stage.
- **LOOP-16.** After the acceptance commit, the agent starts the next stage in a new chat. Its task names the change's directory, the stage, and the stage's owner when that is not the intent's owner.
- **LOOP-17.** The next stage reads the accepted artifacts from the repository, not the previous conversation.
- **LOOP-18.** The agent tells the owner where the next stage is running, then stops.
- **LOOP-19.** If the harness cannot start a new chat, the agent gives the owner the task to paste into one.
- **LOOP-20.** Implementation findings return to Build, and then to Test.
- **LOOP-21.** Any change to an accepted clause or scenario, including one a finding calls for, goes back to Design and its owner. Until Design changes it, the clause or scenario stays as accepted.
- **LOOP-22.** A finding that changes the problem, the outcome, or the scope goes back to Plan.
- **LOOP-23.** When a finding goes back to Design or Plan, the agent starts that stage in a new chat with the findings and their evidence in its task. It does not commit the findings.
- **LOOP-24.** When a stage needs a decision only an owner can make, the agent asks in chat and waits. It does not guess to keep moving.
- **LOOP-25.** The spec states whether the change affects how the project is deployed or maintained.
- **LOOP-26.** `plan.md` names what changes in the project's deployment and maintenance procedures, or says why nothing does.
- **LOOP-27.** When a change affects neither deployment nor maintenance, Deploy and Maintain each record that, and each stage's owner accepts it.
- **LOOP-28.** Only an intent is rejected, as PLAN-18 says. The work of every other stage, including Build's plan and built change, is accepted or worked on further.
- **LOOP-29.** When the owner sends work back, they say what is wrong and, if they choose, how to fix it. The agent revises the work, working out the fix itself when the owner gives none, and asks again.
- **LOOP-30.** Test has no owner of its own: the owner of Build owns Test.

## Plan stage

How Plan turns an idea into an intent that its owner accepts. Scenarios: [`features/plan-stage.md`](../features/plan-stage.md).

- **PLAN-1.** A reader starting at root `AGENTS.md` reaches `docs/loop/plan-stage.md` for drafting or revising an intent.
- **PLAN-2.** `docs/loop/plan-stage.md` holds the intent template, so the agent loads one document for Plan.
- **PLAN-3.** Plan starts from an idea, a ticket, or a finding from Maintain that its originator describes in ordinary language.
- **PLAN-4.** Before writing `intent.md`, the agent asks about whatever is not yet clear among the problem, the affected users, the scope, the constraints, and what success looks like.
- **PLAN-5.** The agent does not ask again about what the originator has already said.
- **PLAN-6.** A new change gets a directory under `balka/`, named with the next unused three-digit change number and a few descriptive words, for example `013-import-orders`. Its intent is `intent.md` in that directory.
- **PLAN-7.** The intent starts with the heading `# Intent: <change title>`, and the acceptance commits name the change by that title.
- **PLAN-8.** The line after the heading names the author, the owner, and the date, even when the author and the owner are the same person.
- **PLAN-9.** The intent's owner is the person who requests the change. They answer its open questions and accept or reject the intent.
- **PLAN-10.** The intent's author is the developer who writes it with the agent, not the drafting agent.
- **PLAN-11.** The intent has the sections Problem, Proposed outcome, Affected users and systems, Constraints, and Open questions, and no other sections or metadata unless the owner asks for them.
- **PLAN-12.** The intent is short and in the originator's terms. Clauses, scenarios, design, and implementation planning belong to Design and Build, not to the intent.
- **PLAN-13.** An intent that defines how intents are written follows PLAN-7 to PLAN-12 itself.
- **PLAN-14.** The agent leaves methods and integrations the owner did not ask for out of the intent and its open questions.
- **PLAN-15.** The agent checks `balka/todo.md` while drafting, and links deferred work from the intent where it marks the edge of the scope.
- **PLAN-16.** The commit that accepts an intent removes the item in `balka/todo.md` for the work the intent now covers. There is no second tracking entry.
- **PLAN-17.** The agent asks each open question in chat and updates the intent with the owner's answer.
- **PLAN-18.** When the owner rejects the intent, the agent commits the draft as `Reject intent: <change title>`, authored by the owner, and changes nothing else.
- **PLAN-19.** After a rejection, Design does not start.
- **PLAN-20.** An accepted intent that has to change, because of a finding returned to Plan or because the owner asks, is edited in place in its own directory. No new change directory is created.
- **PLAN-21.** The owner accepts a revised intent again, with `Accept intent: <change title>`, before the loop continues to Design.

## Design stage

How Design agrees on the vocabulary, the clauses, and the scenarios before any code is written. Scenarios: [`features/design-stage.md`](../features/design-stage.md).

- **DESIGN-1.** A reader starting at root `AGENTS.md` reaches `docs/loop/design-stage.md` for designing a change.
- **DESIGN-2.** New or renamed terms go into `docs/product.md` before any clause uses them, and the clauses use those terms.
- **DESIGN-3.** Clauses are written before the scenarios that cover them, and the scenarios before any implementation code.
- **DESIGN-4.** A project's accepted requirements are clauses in one `docs/behavior.md`, grouped by feature.
- **DESIGN-5.** A clause keeps its ID when its text changes. An ID is never renumbered, and the ID of a retired clause is never reused.
- **DESIGN-6.** Each clause is one coherent requirement that can change on its own. A compound requirement is split into clauses.
- **DESIGN-7.** When a condition changes the outcome, the clause also states what does not happen.
- **DESIGN-8.** A rule is stated in one clause, and other clauses refer to it by its ID.
- **DESIGN-9.** Each feature has one scenario file in `features/`, written in a language that suits the repository.
- **DESIGN-10.** A scenario is both readable and executable as written. There is no separate scenario text and no step code.
- **DESIGN-11.** A scenario has a name with the actor and the action, `Given`, exactly one `When`, a `Then` that states the promise, the IDs of the clauses it covers, and the expectations that check its `Then`.
- **DESIGN-12.** A scenario's expectations assert only what proves its `Then`, so behavior a change adds gets new scenarios instead of breaking accepted ones.
- **DESIGN-13.** Where the project's runner can, it rejects a scenario that covers an unknown clause ID, and it lists the clauses that no scenario covers.
- **DESIGN-14.** A project without a runner writes its scenarios in the same shape, as a Markdown checklist.
- **DESIGN-15.** In a project without a runner, the spec says that its scenarios have not been run.
- **DESIGN-16.** Design edits `docs/product.md`, `docs/behavior.md`, and `features/` directly. The change's spec holds no copies of clauses or scenarios.
- **DESIGN-17.** The spec links to the intent and to each clause and scenario the change adds, changes, or retires.
- **DESIGN-18.** For each clause or scenario the change changes or retires, the spec says why.
- **DESIGN-19.** The spec names the scenarios that cover behavior the change keeps.
- **DESIGN-20.** When behavior the change must keep has no scenario, the agent reports the missing coverage to the owner. It does not invent a scenario to fill the gap.
- **DESIGN-21.** The spec holds the design that Build plans against.
- **DESIGN-22.** Where there is a runner, the agent runs the new scenarios before asking for acceptance, and shows that each fails because the behavior is missing, not because of a setup error.
- **DESIGN-23.** A new scenario that already passes is listed for the owner with the reason it passes.
- **DESIGN-24.** Scenarios that fail on purpose do not break the project's shared checks before Build makes them pass. The project chooses how, for example a separate branch or an "expected to fail" marker.
- **DESIGN-25.** Before asking for acceptance, an agent with no prior context compares the intent with the changed clauses and scenarios, and reports requirements that are missing or were added without being asked for.
- **DESIGN-26.** The owner reads every added, changed, or retired clause before accepting a design, and reads the scenarios as closely as the change needs. The agent's request for acceptance presents those clauses.
- **DESIGN-27.** When the project's documents name a reviewer that a design needs, the owner consults them. The agent's request for acceptance names that reviewer.
- **DESIGN-29.** Once a design is accepted, its clauses and scenarios are the contract, and Build changes only the implementation.
- **DESIGN-30.** The only edit Build makes to scenario files is removing the marker that lets a scenario fail on purpose.
- **DESIGN-31.** Unit tests belong to the implementation and change with it. They are not part of the contract.

## Build stage

How Build agrees on a plan with its owner, then makes the change against the accepted contract. Scenarios: [`features/build-stage.md`](../features/build-stage.md).

- **BUILD-1.** A reader starting at root `AGENTS.md` reaches `docs/loop/build-stage.md` for planning or building a change.
- **BUILD-2.** Before planning, the agent reads the accepted intent and spec, the clauses the change adds, changes, or retires, and their scenarios. It inspects the repository and loads the project knowledge the work needs.
- **BUILD-3.** The plan is `plan.md`, in the change's directory next to the intent and the spec.
- **BUILD-4.** Until the plan is accepted, the agent changes nothing except `plan.md`.
- **BUILD-5.** The plan links to the intent and the spec, and names the clauses and scenarios the work proves.
- **BUILD-6.** The plan names the files that change, the order of work, the risks, how to roll back, the alternatives considered, and the commands that verify the work.
- **BUILD-7.** When a change adds or changes no scenarios, the plan says so.
- **BUILD-8.** The agent asks for acceptance of the plan only once another agent could implement it without the conversation.
- **BUILD-9.** When the project's documents name a reviewer that a plan needs, the owner consults them. The agent's request for acceptance names that reviewer.
- **BUILD-10.** The agent implements the plan until the project's applicable build, test, and lint checks pass. Where there is a runner, Build starts from the new scenarios that fail because the behavior is missing, and the scenarios must pass too. BUILD-16 covers a check that cannot run.
- **BUILD-11.** Without a runner, the agent walks through the scenarios by hand and records which expectations it checked and which remain unchecked. It does not claim that the scenarios ran.
- **BUILD-12.** Passing unit tests do not replace scenario evidence.
- **BUILD-13.** When a clause or a scenario is wrong, missing, or cannot reach the implementation, the agent stops and returns the finding to Design, as LOOP-21 and LOOP-23 say. It does not work around it.
- **BUILD-14.** The agent records in `plan.md` where and why the work departed from the plan. Work that would go beyond the accepted intent or spec is not a departure: it returns to Plan or Design.
- **BUILD-15.** Build's evidence names the checks that ran and their results, the scenarios walked through by hand, and the checks that could not run and why.
- **BUILD-16.** A blocked or unrun check is reported as such, never as passed.
- **BUILD-17.** Build's own checks do not make the built change verified. Test verifies it independently.
- **BUILD-18.** Once the plan is accepted, Build continues with the implementation in the same chat, unless the owner says to wait. Accepting the plan does not end the stage, so LOOP-16 does not apply.
- **BUILD-19.** Build records the evidence BUILD-15 names in `plan.md`, so that Test can read it from the repository.

## Test stage

How Test verifies a built change independently, works through findings with Build, and reaches one acceptance of Build and Test. Scenarios: [`features/test-stage.md`](../features/test-stage.md).

- **TEST-1.** A reader starting at root `AGENTS.md` reaches `docs/loop/test-stage.md` for verifying a change.
- **TEST-2.** Accepting the plan lets Build commit and push the built change to its change branch without another confirmation. Nothing from the change branch reaches the working branch before the owner accepts Build and Test.
- **TEST-3.** Once Build's own checks pass, Build commits the built change, with its evidence in `plan.md`, to the change branch, pushes it, and starts the verifier as a separate chat, session, or agent run, as the harness allows. It does not ask the owner to accept the built change. The verifier's task names the change's directory, the change branch, and the revision to verify.
- **TEST-4.** The verifier is not the agent that built the change, and does not read Build's conversation.
- **TEST-5.** The verifier reads the accepted intent, spec, and plan, the clauses the change adds, changes, or retires and their scenarios, the project knowledge the change touches, the change itself, and Build's evidence.
- **TEST-6.** The verifier checks that every clause and scenario the change covers holds in the implementation.
- **TEST-7.** The verifier checks that the clauses and scenarios are as Design accepted them, apart from removed expected-to-fail markers.
- **TEST-8.** The verifier checks that no check passes because it was weakened, skipped, or removed. A unit test that changed must follow the reworked code, not hide a failure.
- **TEST-9.** The verifier checks that the departures recorded in `plan.md` are all the departures there are, and that they stay within the accepted intent and spec.
- **TEST-10.** The verifier checks that the affected documents are current, as KEEP-5 to KEEP-7 say.
- **TEST-11.** The verifier runs the project's applicable scenario, build, test, and lint checks, and exercises the changed behavior and the flows next to it.
- **TEST-12.** Where an accepted design of a user interface exists, the verifier compares the changed interface with it.
- **TEST-13.** Without a runner, the verifier walks through the scenarios by hand, says which expectations it checked and which remain unverified, and does not claim that the scenarios ran.
- **TEST-14.** A change to guidance or controls for agents is also tried on agents, with tasks that exercise it.
- **TEST-15.** The verifier records each finding with its evidence. It fixes nothing and changes no files.
- **TEST-16.** The verifier reports its result to Build. Build fixes the implementation findings in the chat where it built the change, without asking the owner, and starts a new verifier, as TEST-3 says.
- **TEST-17.** A verification result applies only to the revision it names. After Build changes the change, the new verifier gets the previous result in its task, runs again the checks the changes affect, and its result replaces the old one.
- **TEST-18.** When Build and Test cannot agree, because Build disputes a finding or a finding Build has fixed comes back, Build stops and asks the owner, as LOOP-24 says.
- **TEST-19.** A contract finding or an intent finding stops the work between Build and Test, and Build takes it to the owner, as LOOP-21, LOOP-22, and LOOP-24 say.
- **TEST-20.** The verification result names the revision it verified, what was checked and how, the outcomes, the findings still open, and the checks that could not run and why. It reports failed, blocked, and unrun checks as BUILD-16 says.
- **TEST-21.** The verification result tells apart checks that ran, manual review, and agent exercises.
- **TEST-22.** When the verification result has no open finding, Build asks the owner to accept Build and Test together, presenting the built change, Build's evidence, and the result. Build does not ask for that acceptance before.
- **TEST-23.** The acceptance of Build and Test is one commit on the working branch, made as LOOP-12 and LOOP-13 say, that holds the implementation, the documents, and `plan.md`, with the verification result in its message.
- **TEST-24.** The acceptance commit has the same files as the revision Test verified. If the working branch has moved since the change branch was made, Build brings the change branch up to date and Test verifies it again before the owner is asked.
- **TEST-25.** When the owner sends the built change back, or accepts it with an edit however small, Build makes the change on the change branch and a new verifier verifies it before Build asks again.
- **TEST-26.** The owner deals only with Build, in the chat where it built the change. The verifier asks the owner nothing.

## Project knowledge

Where a project's knowledge lives and how a reader finds it. Scenarios: [`features/project-knowledge.md`](../features/project-knowledge.md).

- **KNOW-1.** A reader starting at the repository root reaches the knowledge a task needs without reading every document.
- **KNOW-2.** The README is the front page: it says what the project is in a few lines and how to run and develop it, and it links into `docs/`. It keeps no second copy of what `docs/` says.
- **KNOW-3.** Root `AGENTS.md` maps each kind of work to the source to start from, and does not copy those sources.
- **KNOW-4.** `docs/` holds the project's maintained knowledge: its purpose, users, vocabulary, boundaries, architecture, conventions, and procedures.
- **KNOW-5.** Each fact has one home in `docs/`, and other documents refer to it instead of copying it.
- **KNOW-6.** Conventions, working commands, and lessons from past mistakes are recorded in the document for the topic they inform.
- **KNOW-7.** Guidance names an existing build target or script and says when to use it. It does not copy the target's steps.
- **KNOW-8.** Procedures that agents repeat become reusable scripts or commands in the repository.
- **KNOW-9.** The change directories under `balka/` are records. They are not kept in sync as the project changes.
- **KNOW-10.** An agent opens a change's records only when working on that change or when asked.
- **KNOW-11.** Documentation describes built behavior as current. It never presents an intent, spec, plan, or other record as working behavior, or cites one as evidence that something works.
- **KNOW-12.** Documents other than `docs/behavior.md` explain the product and link to its clauses and to the scenarios for precise behavior. They do not restate them as a second contract.
- **KNOW-13.** Balka's own repository follows KNOW-1 to KNOW-12.

## Knowledge through a change

How a change keeps the project's knowledge current from planning to verification. Scenarios: [`features/knowledge-through-a-change.md`](../features/knowledge-through-a-change.md).

- **KEEP-1.** While planning a change, the agent lists in `plan.md` the documents whose facts the change affects.
- **KEEP-2.** When the change affects no document, `plan.md` says why.
- **KEEP-3.** Build updates the affected documents in the same commit as the implementation.
- **KEEP-4.** Build checks each changed claim against its source before writing it.
- **KEEP-5.** The verifier reaches the affected guidance by the route a future contributor would follow from root `AGENTS.md`.
- **KEEP-6.** The verifier checks that each claim matches its source. A link that resolves is not a verified claim.
- **KEEP-7.** The verifier reports each check it could not run as unverified, and does not state what the check would have shown.
- **KEEP-8.** When evidence contradicts an accepted clause or scenario, the agent reports the discrepancy to the owner. It does not rewrite the guidance to match the code or describe the contradicting behavior as intended. The clause or scenario stays as LOOP-21 says.

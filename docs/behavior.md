# Behavior

This is Balka's behavior contract: the requirements it has accepted, as clauses grouped by feature. Each feature's scenarios are in its file in [`features/`](../features/), and each scenario names the clauses it covers. A clause keeps its ID when its text changes, and an ID is never reused. Only Design changes a clause, and its owner accepts the change, as [`docs/loop/AGENTS.md`](loop/AGENTS.md) describes.

## Loop

How a change moves through the stages, who accepts each one, and where findings go. Scenarios: [`features/loop.md`](../features/loop.md).

- **LOOP-1.** A reader starting at root `AGENTS.md` reaches `docs/loop/AGENTS.md` for any work on a change.
- **LOOP-2.** `docs/loop/AGENTS.md` links to the document of each stage that has one. For a stage without one, it says to follow `docs/loop/AGENTS.md` and root `AGENTS.md`.
- **LOOP-3.** A change moves through six stages in this order: Plan, Design, Build, Test, Deploy, and Maintain. Test runs inside Build, as LOOP-30 says.
- **LOOP-4.** The loop guidance names what each stage produces.
- **LOOP-5.** A change moves to the next stage only once its current stage is accepted.
- **LOOP-6.** Each stage has one owner: the intent's owner, unless the intent's owner names someone else for that stage.
- **LOOP-7.** A stage ends only when its owner accepts it by an explicit decision in chat.
- **LOOP-8.** Drafts, silence, and answers to individual questions are not acceptance.
- **LOOP-9.** Build is accepted twice: its plan before implementation, and the built change once the verifier reports nothing open, as TEST-22 says.
- **LOOP-10.** Once the stages a change needs are accepted, the intent's owner accepts the change as a whole.
- **LOOP-11.** If an owner accepts with a small edit, such as a word or a string, the agent applies it and commits. For a larger edit, the agent shows the result and asks again.
- **LOOP-12.** The agent commits accepted work as `Accept <step>: <change title>` and pushes it to the current working branch. The step is `intent` for Plan, `design` for Design, `plan` for Build's plan, `build` for the built change, `deploy` or `maintain` for the later stages, and `change` for the change as a whole.
- **LOOP-13.** The author of an acceptance commit is the person who accepted.
- **LOOP-14.** If the commit or the push fails, the agent reports it and does not move on.
- **LOOP-15.** If the owner accepts and says to wait, the agent commits and does not start the next stage.
- **LOOP-16.** After the acceptance commit, the agent starts the next stage in a new chat. Its task names the change's directory, the stage, and the stage's owner when that is not the intent's owner.
- **LOOP-17.** The next stage reads the accepted artifacts from the repository, not the previous conversation.
- **LOOP-18.** The agent tells the owner where the next stage is running, then stops.
- **LOOP-19.** If the harness cannot start a new chat, the agent gives the owner the task to paste into one.
- **LOOP-20.** Implementation findings return to Build, which fixes them and runs a fresh verifier, as TEST-16 says.
- **LOOP-21.** Any change to an accepted clause or scenario, including one a finding calls for, goes back to Design and its owner. Until Design changes it, the clause or scenario stays as accepted.
- **LOOP-22.** A finding that changes the problem, the outcome, or the scope goes back to Plan.
- **LOOP-23.** When a finding goes back to Design or Plan, the agent starts that stage in a new chat with the findings and their evidence in its task. It does not commit the findings.
- **LOOP-24.** When a stage needs a decision only an owner can make, the agent asks in chat and waits. It does not guess to keep moving.
- **LOOP-25.** The spec states whether the change affects how the project is deployed or maintained.
- **LOOP-26.** `plan.md` names what changes in the project's deployment and maintenance procedures, or says why nothing does.
- **LOOP-27.** When a change affects neither deployment nor maintenance, Deploy and Maintain each record that, and each stage's owner accepts it.
- **LOOP-28.** Only an intent is rejected, as PLAN-18 says. The work of every other stage, including Build's plan and built change, is accepted or worked on further.
- **LOOP-29.** When the owner sends work back, they say what is wrong and, if they choose, how to fix it. The agent revises the work, working out the fix itself when the owner gives none, and asks again.
- **LOOP-30.** Test runs inside Build, without the owner. The owner's acceptance of the built change ends Test as well as Build, so Test has no owner or acceptance of its own.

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
- **DESIGN-13.** The project's runner rejects a scenario that covers an unknown clause ID, and lists the clauses that no scenario covers.
- **DESIGN-16.** Design edits `docs/product.md`, `docs/behavior.md`, and `features/` directly. The change's spec holds no copies of clauses or scenarios.
- **DESIGN-17.** The spec links to the intent and to each clause and scenario the change adds, changes, or retires.
- **DESIGN-18.** For each clause or scenario the change changes or retires, the spec says why.
- **DESIGN-19.** The spec names the scenarios that cover behavior the change keeps.
- **DESIGN-20.** When behavior the change must keep has no scenario, the agent reports the missing coverage to the owner. It does not invent a scenario to fill the gap.
- **DESIGN-21.** The spec holds the design that Build plans against.
- **DESIGN-22.** The agent runs the new scenarios before asking for acceptance, and shows that each fails because the behavior is missing, not because of a setup error.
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
- **BUILD-10.** The agent implements the plan, starting from the new scenarios that fail because the behavior is missing, until the scenarios and the project's other applicable checks pass. BUILD-16 covers a check that cannot run.
- **BUILD-12.** Passing unit tests do not replace scenario evidence.
- **BUILD-13.** When a clause or a scenario is wrong, missing, or cannot reach the implementation, the agent stops and returns the finding to Design, as LOOP-21 and LOOP-23 say. It does not work around it.
- **BUILD-14.** The agent records in `plan.md` where and why the work departed from the plan. Work that would go beyond the accepted intent or spec is not a departure: it returns to Plan or Design.
- **BUILD-15.** Build's evidence is the output of the checks that ran, and names the checks that could not run and why.
- **BUILD-16.** A blocked or unrun check is reported as such, never as passed.
- **BUILD-17.** Build's own checks do not make the built change verified. It is verified only when a verifier reports nothing open.
- **BUILD-18.** Once the plan is accepted, Build continues with the implementation in the same chat, unless the owner says to wait. Accepting the plan does not end the stage, so LOOP-16 does not apply.
- **BUILD-19.** Build records its evidence and the verifier's last report in `plan.md`, and the commit that accepts the built change holds them.

## Test stage

How Build checks its own work as it goes, and how a verifier in a fresh context checks it before the owner sees it. Test runs inside Build. Scenarios: [`features/test-stage.md`](../features/test-stage.md).

- **TEST-1.** A reader starting at root `AGENTS.md` reaches `docs/loop/test-stage.md` for verifying a change.
- **TEST-27.** Every project provides `make specs`, which runs all its scenarios.
- **TEST-28.** Every project provides `make deploy`, which runs the app on the agent's machine or in a sandbox. Agents in Build and Test never use the app in production.
- **TEST-29.** Every project provides `make lint`, which checks the code and the documents.
- **TEST-30.** A project with a user interface gives its agents a browser or screenshot tool.
- **TEST-31.** The project's documents name each tool TEST-27 to TEST-30 list once, with an example of a healthy result.
- **TEST-32.** When a tool is missing, the agent says what it could not check, as BUILD-16 says.
- **TEST-33.** Every project runs its scenarios with a runner. There is no path for a project without one.
- **TEST-34.** `docs/loop/test-stage.md` helps a project choose a runner that meets DESIGN-13 and RUN-1 to RUN-3.
- **TEST-35.** While building, the agent runs the checks, uses the app through `make deploy`, and fixes what fails, as many times as the work needs.
- **TEST-36.** Before reporting the work complete, Build runs the checks and shows their output.
- **TEST-37.** When a check fails, Build fixes the code, not the check.
- **TEST-38.** For a user interface, Build takes a screenshot, compares it with the accepted design, and adjusts the implementation until they match.
- **TEST-39.** A change that touches a scenario or a check while fixing the code that check tests is a finding, not a fix.
- **TEST-3.** When Build believes the work is done, it starts a verifier in a fresh context, as a subagent, a separate session, or a separate run, as the harness allows. Every built change has one before the owner is asked to accept it.
- **TEST-4.** The verifier does not see Build's conversation.
- **TEST-5.** The verifier reads the change's accepted intent, spec, and plan, and the change as Build left it.
- **TEST-40.** The verifier uses the same tools as Build: it runs the checks and the app, and exercises the changed behavior and the nearest neighboring flows.
- **TEST-41.** The verifier works out what to check from the change. Its definition gives it no further scope.
- **TEST-15.** The verifier fixes nothing and changes no files.
- **TEST-20.** The verifier reports what it ran, what it saw, and each behavior that does not match the plan.
- **TEST-42.** The verifier is defined once, in `docs/loop/verifier.md`, and Build gives that definition to every verifier it starts, whatever runs the agents.
- **TEST-16.** Build fixes the implementation findings the verifier reports and starts a fresh verifier on the fixed work, until a verifier reports nothing open.
- **TEST-18.** If a fresh verifier reports a problem that Build has already fixed, Build stops and tells the owner what was reported and what it fixed. It does not start another verifier.
- **TEST-19.** A contract finding or an intent finding stops the work, and Build takes it to the owner, as LOOP-21, LOOP-22, and LOOP-24 say.
- **TEST-26.** The owner does not manage the verifier or the rounds between Build and the verifier. The verifier asks the owner nothing.
- **TEST-22.** When a verifier reports nothing open, Build asks the owner to accept the built change, presenting Build's evidence and the verifier's last report. Build does not ask before.

## Scenario runner

How a project's runner executes its scenarios and reports them. Scenarios: [`features/scenario-runner.md`](../features/scenario-runner.md).

- **RUN-1.** A project's runner executes its scenario files as written. Where the scenarios are code, as in most software, the runner runs them as tests.
- **RUN-2.** The runner reports each scenario as passed, failed, or not run because of an error in its setup.
- **RUN-3.** For a failed scenario, the runner reports each expectation that was not met.

## Continuous evals

How a project tests the configuration that steers its agents. Scenarios: [`features/continuous-evals.md`](../features/continuous-evals.md).

- **EVAL-1.** A project whose agents are steered by configuration keeps an eval suite: real tasks, each with its accepted outcome.
- **EVAL-2.** CI runs the eval suite on every change to the agent configuration and on a schedule.
- **EVAL-3.** A change that lowers the suite's pass rate is reviewed before it merges. It does not merge without that review.
- **EVAL-4.** Each incident adds a task to the eval suite, and the task stays.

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

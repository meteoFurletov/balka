# Behavior

This is Balka's behavior contract: the requirements it has accepted, as clauses grouped by feature. Each feature's scenarios are in its file in [`features/`](../features/), and each scenario names the clauses it covers. A clause keeps its ID when its text changes, and an ID is never reused. Only Design changes a clause, and its owner accepts the change, as LOOP-21 says.

## Loop

How a change moves through the stages, who accepts each one, and where findings go. Scenarios: [`features/loop.md`](../features/loop.md).

- **LOOP-1.** A reader starting at root `AGENTS.md` reaches `balka/loop/AGENTS.md` for any work on a change.
- **LOOP-2.** `balka/loop/AGENTS.md` links to the document of each stage.
- **LOOP-3.** A change moves through six stages in this order: Plan, Design, Build, Test, Deploy, and Maintain.
- **LOOP-4.** The loop guidance names what each stage produces.
- **LOOP-5.** A change moves to the next stage only once its current stage is accepted or, for Deploy, has ended as DEPLOY-15 says.
- **LOOP-6.** Each stage has one owner: the intent's owner, unless the intent's owner names someone else for that stage.
- **LOOP-7.** A stage ends only when its owner accepts it by an explicit decision in chat, except Deploy and Maintain, which end as DEPLOY-15 and MAINTAIN-16 say.
- **LOOP-8.** Drafts, silence, and answers to individual questions are not acceptance.
- **LOOP-9.** Build is accepted twice: its plan before implementation, and the built change after it.
- **LOOP-10.** A change is complete once Maintain has ended for it, or once Deploy has ended when MAINTAIN-11 gives Maintain nothing to do. Nobody accepts the change as a whole, and the agent asks nobody to.
- **LOOP-11.** If an owner accepts with a small edit, such as a word or a string, the agent applies it and commits. For a larger edit, the agent shows the result and asks again.
- **LOOP-12.** The agent commits accepted work as `Accept <step>: <change title>` and pushes it where the project's documents say accepted work goes. The core names no branch and no way of landing work: a project may keep one branch, a branch for each change, or pull requests. The step is `intent` for Plan, `design` for Design, `plan` and then `build` for Build's two acceptances, and `reflection` for a reflection, which is not a stage. Deploy and Maintain have no acceptance commit; DEPLOY-14 and MAINTAIN-13 cover their records.
- **LOOP-13.** The author of an acceptance commit is the person who accepted.
- **LOOP-14.** If the commit or the push fails, the agent reports it and does not move on.
- **LOOP-15.** If the owner accepts and says to wait, the agent commits and does not start the next stage.
- **LOOP-16.** After the acceptance commit, the agent starts the next stage in a new chat. Its task names the change's directory, the stage, and the stage's owner when that is not the intent's owner.
- **LOOP-17.** The next stage reads the accepted artifacts from the repository, not the previous conversation.
- **LOOP-18.** The agent tells the owner where the next stage is running, then stops.
- **LOOP-19.** If the harness cannot start a new chat, the agent gives the owner the task to paste into one.
- **LOOP-20.** Implementation findings return to Build, which fixes them and has the fixed work verified again, as TEST-16 says.
- **LOOP-21.** Any change to an accepted clause or scenario, including one a finding calls for, goes back to Design and its owner. Until Design changes it, the clause or scenario stays as accepted.
- **LOOP-22.** A finding that changes the problem, the outcome, or the scope goes back to Plan.
- **LOOP-23.** The agent commits the findings, then starts the earlier stage in a new chat with the findings in its task.
- **LOOP-24.** When a stage needs a decision only an owner can make, the agent asks in chat and waits. It does not guess to keep moving.
- **LOOP-25.** The spec states whether the change affects how the project is deployed or maintained.
- **LOOP-26.** `plan.md` names what changes in the project's deployment and maintenance procedures, or says why nothing does.
- **LOOP-28.** Only an intent is rejected, as PLAN-18 says. The work of every other stage, including Build's plan and built change, is accepted or worked on further.
- **LOOP-29.** When the owner sends work back, they say what is wrong and, if they choose, how to fix it. The agent revises the work, working out the fix itself when the owner gives none, and asks again.
- **LOOP-30.** Test runs inside Build, and Build's owner is its owner. The acceptance of the built change ends Test as well as Build, so Test has no acceptance of its own, and the next stage is Deploy.

## Plan stage

How Plan turns an idea into an intent that its owner accepts. Scenarios: [`features/plan-stage.md`](../features/plan-stage.md).

- **PLAN-1.** A reader starting at root `AGENTS.md` reaches `balka/loop/plan-stage.md` for drafting or revising an intent.
- **PLAN-2.** `balka/loop/plan-stage.md` holds the intent template, so the agent loads one document for Plan.
- **PLAN-3.** Plan starts from an idea, a ticket, or a finding from Maintain that its originator describes in ordinary language.
- **PLAN-4.** Before writing `intent.md`, the agent asks about whatever is not yet clear among the problem, the affected users, the scope, the constraints, and what success looks like.
- **PLAN-5.** The agent does not ask again about what the originator has already said.
- **PLAN-6.** A new change gets a directory under `changes/`, named with the next unused three-digit change number and a few descriptive words, for example `013-import-orders`. Its intent is `intent.md` in that directory.
- **PLAN-7.** The intent starts with the heading `# Intent: <change title>`, and the acceptance commits name the change by that title.
- **PLAN-8.** The line after the heading names the author, the owner, and the date, even when the author and the owner are the same person.
- **PLAN-9.** The intent's owner is the person who requests the change. They answer its open questions and accept or reject the intent.
- **PLAN-10.** The intent's author is the developer who writes it with the agent, not the drafting agent.
- **PLAN-11.** The intent has the sections Problem, Proposed outcome, Affected users and systems, Constraints, and Open questions, and no other sections or metadata unless the owner asks for them.
- **PLAN-12.** The intent is short and in the originator's terms. Clauses, scenarios, design, and implementation planning belong to Design and Build, not to the intent.
- **PLAN-13.** An intent that defines how intents are written follows PLAN-7 to PLAN-12 itself.
- **PLAN-14.** The agent leaves methods and integrations the owner did not ask for out of the intent and its open questions.
- **PLAN-15.** The agent checks `changes/todo.md` while drafting, and links deferred work from the intent where it marks the edge of the scope.
- **PLAN-16.** The commit that accepts an intent removes the item in `changes/todo.md` for the work the intent now covers. There is no second tracking entry.
- **PLAN-17.** The agent asks each open question in chat and updates the intent with the owner's answer.
- **PLAN-18.** When the owner rejects the intent, the agent commits the draft as `Reject intent: <change title>`, authored by the owner, and changes nothing else.
- **PLAN-19.** After a rejection, Design does not start.
- **PLAN-20.** An accepted intent that has to change, because of a finding returned to Plan or because the owner asks, is edited in place in its own directory. No new change directory is created.
- **PLAN-21.** The owner accepts a revised intent again, with `Accept intent: <change title>`, before the loop continues to Design.

## Design stage

How Design agrees on the vocabulary, the clauses, and the scenarios before any code is written. Scenarios: [`features/design-stage.md`](../features/design-stage.md).

- **DESIGN-1.** A reader starting at root `AGENTS.md` reaches `balka/loop/design-stage.md` for designing a change.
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

- **BUILD-1.** A reader starting at root `AGENTS.md` reaches `balka/loop/build-stage.md` for planning or building a change.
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
- **BUILD-15.** The request to accept the built change presents the checks that ran and their output, the scenarios walked through by hand, and the checks that could not run and why.
- **BUILD-16.** A blocked or unrun check is reported as such, never as passed.
- **BUILD-17.** Neither Build's own checks nor the owner's acceptance makes the built change verified. It is verified only when a verifier reports nothing open, as TEST-16 says.
- **BUILD-18.** Once the plan is accepted, Build continues with the implementation in the same chat, unless the owner says to wait. Accepting the plan does not end the stage, so LOOP-16 does not apply.
- **BUILD-19.** Build records in `plan.md` the evidence BUILD-15 names and the verifier's last report, so the change's record holds what the owner accepted.

## Test stage

How Build checks its own work as it goes, and how a verifier in a fresh context checks it before the owner sees it. Test runs inside Build, as LOOP-30 says. Scenarios: [`features/test-stage.md`](../features/test-stage.md).

- **TEST-1.** A reader starting at root `AGENTS.md` reaches `balka/loop/test-stage.md` for verifying a change.
- **TEST-35.** While building, Build runs the project's checks and fixes what fails, as many times as the work needs.
- **TEST-37.** When a check fails, Build fixes the code, not the check: it does not weaken, skip, or remove the check to make it pass. BUILD-12 and BUILD-13 cover a unit test or a scenario that is itself wrong.
- **TEST-3.** Once Build's checks pass and it believes the work is done, it starts a verifier in a fresh context: a subagent, a separate session, or a separate run, as the harness allows. Every built change has a verifier before the owner is asked to accept it.
- **TEST-4.** The verifier does not see Build's conversation.
- **TEST-5.** The verifier reads the change's accepted intent, spec, and plan, its `input/`, and the change as Build left it.
- **TEST-40.** The verifier exercises the changed behavior and the nearest neighboring flows with the checks the project has.
- **TEST-41.** The verifier works out what to check from the change. Beyond KEEP-5 to KEEP-7 for the documents it checks, its definition gives it no further scope.
- **TEST-15.** The verifier fixes nothing and changes no files in the repository.
- **TEST-20.** The verifier reports what it ran, what it saw, and each behavior that does not match the plan.
- **TEST-42.** The verifier is defined once, in `balka/loop/verifier.md`, and Build gives that definition to every verifier it starts, whatever runs the agents.
- **TEST-16.** Build fixes the implementation findings a verifier reports, then starts a fresh verifier on the fixed work, until a verifier reports nothing open.
- **TEST-18.** If a fresh verifier reports a problem that Build has already fixed, Build stops and tells the owner what was reported and what it fixed. It does not start another verifier or ask for acceptance.
- **TEST-19.** When a verifier reports that a clause or a scenario is wrong, or that the problem, the outcome, or the scope must change, Build does not fix it. It stops and returns the finding to Design or Plan, as BUILD-13 and LOOP-21 to LOOP-23 say.
- **TEST-26.** The owner does not manage the verifier or the rounds between Build and the verifier. The verifier asks the owner nothing.
- **TEST-22.** Build asks the owner to accept the built change only once a verifier reports nothing open. The request presents Build's evidence and the verifier's last report.

## Deploy stage

How the agent delivers a verified change by the project's delivery procedure, and stops where a person must authorize the release. Scenarios: [`features/deploy-stage.md`](../features/deploy-stage.md).

- **DEPLOY-1.** A reader starting at root `AGENTS.md` reaches `balka/loop/deploy-stage.md` for delivering a change.
- **DEPLOY-2.** A project keeps its delivery procedure in `docs/deploy.md`, and an agent starting at its root `AGENTS.md` reaches it for delivering a change.
- **DEPLOY-3.** The delivery procedure names each target, the command that delivers to it, the check that shows a delivery to it worked, and how to roll it back.
- **DEPLOY-4.** The delivery procedure says which targets need a release authorization and who gives it. The agent delivers on its own to the others.
- **DEPLOY-5.** Balka's own delivery procedure is `docs/deploy.md`. It names two targets: the branch `main`, which the agent delivers to by pushing the accepted commits and which needs no release authorization, and the release, as RELEASE-5 to RELEASE-7 say.
- **DEPLOY-6.** Deploy starts once the built change is accepted. Every change goes through it and is delivered by it, including one that leaves the delivery procedure as it is.
- **DEPLOY-7.** Deploy is the agent's work: it delivers, watches the delivery to its end, and records the result without the owner. Deploy has no acceptance of its own.
- **DEPLOY-8.** Deploy delivers the revision Build ended with: the `Accept build` commit, which holds what the last verifier reported nothing open on and the owner accepted.
- **DEPLOY-9.** When the change has been changed after that revision, the agent delivers nothing and returns the change to Build.
- **DEPLOY-10.** For a target that needs a release authorization, the agent prepares the release, stops, and asks the person the delivery procedure names. It does not deliver to that target without the authorization.
- **DEPLOY-11.** A release authorization is an explicit decision for one revision and one target. It does not cover a later revision or another target.
- **DEPLOY-12.** An accepted intent, plan, or built change, a verifier's report, or a passing check is not a release authorization.
- **DEPLOY-13.** After delivering to a target, the agent runs the delivery procedure's check for it. The delivery worked only when the check shows the revision at the target.
- **DEPLOY-14.** The agent records each delivery that worked in a commit `Deliver: <change title>` that changes no files. Its message names the revision, the target, and the check's output, and the agent pushes it as LOOP-12 says.
- **DEPLOY-15.** Deploy ends once the change is delivered to the delivery procedure's targets and each delivery is recorded. When MAINTAIN-11 gives Maintain something to do, the agent then starts it in a new chat, as LOOP-16, LOOP-17, and LOOP-19 say for the stage after an acceptance commit. It tells the owner nothing about a delivery that worked. When Maintain has nothing to do, REFLECT-2 applies.
- **DEPLOY-16.** When a delivery fails or the agent cannot check it, the agent rolls back as the delivery procedure says and notifies Deploy's owner of what happened.
- **DEPLOY-17.** A delivery that failed or could not be checked is not reported as delivered and gets no `Deliver` commit, and the change does not pass to Maintain.
- **DEPLOY-18.** The agent delivers only by the delivery procedure's commands and with the access it already has. When those are not enough, it does not try another route or use wider access; DEPLOY-16 applies.

## Maintain stage

How the agent observes a delivered change by the project's maintenance procedure, investigates what it sees, and returns each finding to Plan as a draft intent. Scenarios: [`features/maintain-stage.md`](../features/maintain-stage.md).

- **MAINTAIN-1.** A reader starting at root `AGENTS.md` reaches `balka/loop/maintain-stage.md` for observing a delivered change or investigating what is observed.
- **MAINTAIN-2.** A project keeps its maintenance procedure in `docs/maintain.md`, and an agent starting at its root `AGENTS.md` reaches it for maintaining the project.
- **MAINTAIN-3.** The maintenance procedure names what is observed after a delivery, where to read it, and what it shows when the change is working.
- **MAINTAIN-4.** The maintenance procedure names what starts an investigation.
- **MAINTAIN-5.** The maintenance procedure names what the agent may read and run while investigating.
- **MAINTAIN-6.** The maintenance procedure names the recovery actions authorized in advance.
- **MAINTAIN-7.** The maintenance procedure names the person who triages findings.
- **MAINTAIN-8.** Balka's own maintenance procedure is `docs/maintain.md`. It names nothing to observe after a delivery, because nothing of Balka's runs where Balka can observe it: its tools run only in the projects that have them. An investigation starts when a person or an agent reports that Balka's guidance or one of its tools failed in use, and the agent may run the core's tools and their unit tests on a scratch copy to reproduce it.
- **MAINTAIN-9.** Balka's maintenance procedure lets the investigating agent read the repository and its Git history, authorizes no recovery action, and names Balka's owner to triage findings.
- **MAINTAIN-10.** Maintain is the agent's work: it observes, investigates, and records without the owner. Maintain has no acceptance of its own.
- **MAINTAIN-11.** Maintain starts for a change once Deploy ends, including a change that leaves the maintenance procedure as it is. When the procedure names nothing to observe after a delivery, Maintain has nothing to do for the change: it does not start, and nothing is recorded.
- **MAINTAIN-12.** After a delivery, the agent makes each observation the maintenance procedure names for a delivered change.
- **MAINTAIN-13.** The agent records what it saw in a commit `Observe: <change title>` that changes no files, and pushes it as LOOP-12 says. Its message names the delivered revision, each observation made and what it showed, and each observation that could not be made.
- **MAINTAIN-14.** A change is observed only when every observation the procedure names for it was made after the delivery and shows it working in use. A recorded delivery or a passing check does not make it observed.
- **MAINTAIN-15.** A change is not observed when an observation could not be made, or when the procedure names nothing to observe. The agent does not report it as observed, or state what a missing observation would have shown. It tells Maintain's owner of an observation it could not make.
- **MAINTAIN-16.** Maintain ends for a change once its `Observe` commit is pushed and each finding that came from its observations is written as MAINTAIN-25 says. No stage follows it: LOOP-10 and REFLECT-2 apply.
- **MAINTAIN-17.** Maintain also starts, without a change, when something the maintenance procedure names as starting an investigation happens, such as an alert, a report, or a schedule. It then ends once each finding of the investigation is written and announced as MAINTAIN-25 to MAINTAIN-28 say.
- **MAINTAIN-18.** When an observation is not what the maintenance procedure expects, or Maintain starts as MAINTAIN-17 says, the agent investigates. When every observation is what the procedure expects, it does not.
- **MAINTAIN-19.** While investigating, the agent reads and runs only what the maintenance procedure lets it.
- **MAINTAIN-20.** The agent's diagnosis keeps what it observed apart from what it suspects.
- **MAINTAIN-21.** A diagnosis is not permission to change anything. The agent fixes nothing: a fix is a new change that goes through the loop.
- **MAINTAIN-22.** The only action the agent takes that changes what is delivered is a recovery action the maintenance procedure names. When none fits what it sees, it takes none.
- **MAINTAIN-23.** Recovery is established only by an observation made after the recovery action, not by the action having run. When that observation does not show recovery, or cannot be made, the agent does not report a recovery and takes no further recovery action.
- **MAINTAIN-24.** The agent does not widen its own authority, whatever it finds and however urgent it is: it uses no command, route, or access that the maintenance procedure does not give it.
- **MAINTAIN-25.** The agent writes each finding as a draft intent in a new change directory, in the form PLAN-6 to PLAN-12 give. The draft holds the observation and its evidence, the diagnosis, and any recovery action taken with the observation that followed it.
- **MAINTAIN-26.** The draft names as its owner the owner of the intent of the change whose observation led to the finding, or the person who triages findings when Maintain started without a change. It names Maintain as its author. This is in place of what PLAN-9 and PLAN-10 say about who the owner and the author are.
- **MAINTAIN-27.** The agent commits the draft as `Finding: <change title>` and pushes it as LOOP-12 says.
- **MAINTAIN-28.** The agent tells the person who triages findings of each finding, and also Maintain's owner when the finding comes from observing a delivered change. Apart from that and what MAINTAIN-15 and MAINTAIN-31 say, Maintain sends its owner nothing; the suggestion REFLECT-2 names comes after Maintain has ended.
- **MAINTAIN-29.** The person who triages a finding accepts its draft intent, leaves it for later, or rejects it with the reason, in place of the owner PLAN-9 names. Once it is accepted, the draft's owner owns the change as with any intent. Accepting and rejecting are recorded as LOOP-12 and PLAN-18 say; the rejection commit changes no files, because the draft is already committed, and its message holds the reason.
- **MAINTAIN-30.** A draft intent left for later stays as committed: there is no commit for the decision, and Design does not start.
- **MAINTAIN-31.** Maintain changes no accepted clause or scenario. The agent reports an observation that contradicts one as KEEP-8 says, to the person who triages findings when Maintain started without a change.
- **MAINTAIN-32.** In Maintain the agent asks nobody before writing a draft intent, in place of what PLAN-4 says. What it could not settle goes into the draft's open questions, which the person who triages the draft answers, in place of the owner PLAN-17 names.

## Reflection

How the owner and the agent look back on how they worked together once a change is complete, and where its lessons go. Scenarios: [`features/reflection.md`](../features/reflection.md).

- **REFLECT-1.** A reader starting at root `AGENTS.md` reaches `balka/loop/reflection.md` for reflecting on a complete change.
- **REFLECT-2.** Once a change is complete, the agent that finished its last stage suggests a reflection to the intent's owner, in the same chat.
- **REFLECT-3.** Reflection is not a stage. The change is complete without it, and no other work waits for it.
- **REFLECT-4.** Before it suggests the reflection, the agent reads the change's chat history, from all its stages, by whatever means its harness gives it and with the access it already has.
- **REFLECT-5.** When the agent cannot read the chats of a stage, it still suggests the reflection. It names that stage in the suggestion and does not say what happened in its chats.
- **REFLECT-6.** The suggestion is one short message with the agent's own view of how the two worked together: what went well, what did not, and what the agent would do differently. It ends by asking for the owner's view.
- **REFLECT-7.** When the owner leaves the suggestion, by saying so or by not answering, the agent does not ask again. Nothing is recorded then, or when the discussion yields no lesson.
- **REFLECT-8.** When the owner takes it up, the agent works their corrections and additions into the lessons, and shows the owner each lesson as it would be written and where, before asking them to accept the reflection.
- **REFLECT-9.** A lesson is written as a general rule, not as an account of the conversation, in the project's own documents, where CORE-8 puts the project's rules.
- **REFLECT-10.** No lesson is kept in an agent's private memory in place of the repository.
- **REFLECT-11.** Reflection edits no clause and no scenario. A lesson that calls for such an edit goes into `changes/todo.md` as an item, to become a change of its own.
- **REFLECT-12.** Reflection edits nothing in the core. In Balka's own repository, a lesson that calls for an edit to the core goes into `changes/todo.md`, as REFLECT-11 says. In any other project it is written as the project's own rule, as CORE-8 says.
- **REFLECT-13.** The reflection is accepted by the intent's owner, as LOOP-8 and LOOP-13 say for a stage. The agent then commits the lessons as `Accept reflection: <change title>` and pushes them, as LOOP-12 says.

## Input data

How an agent handles data the owner hands over, without a change and its loop. Scenarios: [`features/input-data.md`](../features/input-data.md).

- **INPUT-1.** A reader starting at root `AGENTS.md` reaches `balka/input-data.md` for data the owner hands over.
- **INPUT-2.** The owner gives input data in any form. The agent asks for no intent, and does not make the owner sort the data or say where it goes.
- **INPUT-3.** Handling input data is not a change and has no stages. It gets no change directory, no spec, and no plan, and is accepted once, as INPUT-19 says.
- **INPUT-4.** The agent extracts the facts about the project that have a use now into the documents that hold them, as KNOW-5 and KNOW-6 say, and removes what they replace. It does not keep the original when nothing else in it may be of use; otherwise the original goes into `inbox/`, as INPUT-9 says.
- **INPUT-5.** Material that is useful as it is, such as a price list, goes whole into `docs/`, or where the project's documents say it is kept. The document for its topic links to it and says when to use it.
- **INPUT-6.** Input data for a change under way goes, as given, into `input/` in that change's directory. The change's accepted intent, spec, and plan stay as they are. Facts in it that are already true of the project are also extracted, as INPUT-4 says.
- **INPUT-7.** An agent working on a stage of a change reads the change's `input/` along with its accepted artifacts. Where the two disagree, the accepted artifacts and the contract apply. TEST-5 covers the verifier.
- **INPUT-8.** Data that the owner gives in a stage's chat for that stage's work is part of the stage and gets no acceptance of its own. What later stages need of it goes into the change's `input/` with the stage's accepted work.
- **INPUT-9.** Input data with no use yet goes, as given, into `inbox/`. Its entry in `inbox/README.md` says what it is, where it came from, and its date. The first item creates `inbox/`; a project without one has nothing waiting.
- **INPUT-10.** Nothing in `inbox/` is project knowledge. No agent presents it as true of the project until it is extracted as INPUT-4 or INPUT-5 says.
- **INPUT-11.** An agent starting Plan or Design reads `inbox/README.md` and opens the items that may help the change. An item the change needs goes into the change's `input/` with the stage's accepted work.
- **INPUT-12.** Outside a change, the agent uses something in `inbox/` only when the owner asks for it or agrees to the agent's proposal. It then handles it as input data the owner has just handed over.
- **INPUT-13.** An item stays whole in `inbox/` while something in it may still be of use, and its entry says what has been extracted. Otherwise the commit that uses it removes the item and its entry.
- **INPUT-14.** The agent asks about the data only when it is unclear, or when it contradicts what the repository says and does not make plain that it replaces it. It does not write that part before the owner answers. It asks neither about data that goes into `inbox/`. A contradiction with a clause or a scenario goes as INPUT-16 says instead.
- **INPUT-15.** Handling input data edits no clause, no scenario, and nothing in the core.
- **INPUT-16.** When part of the data would change accepted behavior or the core, or needs something built, the agent tells the owner which part, proposes a change for it, and leaves it out of the documents. The data waits in `inbox/` until that change takes it. The agent handles the rest as input data.
- **INPUT-17.** When such a part concerns a change under way, the agent proposes returning that change to Design or Plan, as LOOP-21 and LOOP-22 say, in place of a new change. The data goes into the change's `input/`, as INPUT-6 says.
- **INPUT-18.** Before asking for acceptance, the agent shows the owner what it changed and where.
- **INPUT-19.** The person who handed over the data accepts the result, as LOOP-8 and LOOP-11 say for a stage. For data INPUT-12 takes from `inbox/`, that is the person who asked for its use or agreed to it. The agent commits nothing before that.
- **INPUT-20.** The agent commits the accepted result as `Accept input: <what the data is about>`, authored as LOOP-13 says, and pushes it where LOOP-12 says accepted work goes. It reports a commit or a push that fails.
- **INPUT-21.** When the owner sends the result back, the agent revises it and asks again. When the owner no longer wants it, the agent undoes its edits and commits nothing.

## Project knowledge

Where a project's knowledge lives and how a reader finds it. Scenarios: [`features/project-knowledge.md`](../features/project-knowledge.md).

- **KNOW-1.** A reader starting at the repository root reaches the knowledge a task needs without reading every document.
- **KNOW-2.** The README is the front page: it says what the project is in a few lines and how to run and develop it, and it links into `docs/`. It keeps no second copy of what `docs/` says.
- **KNOW-3.** Root `AGENTS.md` is short. It says what the project is, how to find its documents, and where work on a change and the handling of input data start, which is the core entry, and it holds the few rules every task needs. Everything else is in the document for its topic, and root `AGENTS.md` copies none of it.
- **KNOW-4.** `docs/` holds the project's maintained knowledge: its purpose, users, vocabulary, boundaries, architecture, conventions, and procedures.
- **KNOW-5.** Each fact has one home in `docs/`, and other documents refer to it instead of copying it.
- **KNOW-6.** Conventions, working commands, and lessons from past mistakes are recorded in the document for the topic they inform.
- **KNOW-7.** Guidance names an existing build target or script and says when to use it. It does not copy the target's steps.
- **KNOW-8.** Procedures that agents repeat become reusable scripts or commands in the repository.
- **KNOW-9.** The change directories under `changes/` are records. They are not kept in sync as the project changes.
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

## Tools

How an agent sees a folder's documents and the tools it can run, and reads only the part of a large document its task needs. Scenarios: [`features/tools.md`](../features/tools.md).

- **TOOL-1.** The core holds two tools in `balka/tools/`: `tree.py`, which prints the tree of a folder, and `outline.py`, which prints the outline of a Markdown file.
- **TOOL-2.** Each tool in the core is a Python 3 script that uses only the standard library. It runs wherever Python 3 does, with nothing to install.
- **TOOL-3.** The first line of the module docstring of each tool in the core is its usage: its arguments and what it does.
- **TOOL-4.** A project keeps tools of its own in a top-level `tools/`.
- **TOOL-5.** `balka/tools/tree.py <folder>` prints the folder and everything under it as a tree: first the folder's path as given, then one entry per line, sorted by name and indented by two spaces for each level, with a `/` after each folder's name.
- **TOOL-16.** The tree leaves out hidden files and folders, whose names start with a dot, and Python's `__pycache__` folders.
- **TOOL-6.** In the tree, a Markdown file of 4 kB (4,096 bytes) or more shows its size after its name, as ` - <n> kB`, counting 1,024 bytes to the kB and rounding to the nearest whole kB, a half up. A smaller Markdown file shows its name alone.
- **TOOL-7.** In the tree, a Python script shows the first line of its module docstring after its name. A script without a docstring, and any other file, shows its name alone.
- **TOOL-8.** After the folder's tree, `tree.py` prints the trees of `balka/tools/` and of the project's `tools/`, in that order and each headed by its path from the project's root, whichever directory it runs from. It leaves out one that the folder's tree already shows, and a `tools/` the project does not have.
- **TOOL-9.** When `tree.py` gets no folder, or a path that is not a folder, it prints a message saying so to standard error, prints no tree, and exits with a non-zero status.
- **TOOL-10.** `balka/tools/outline.py <file>` prints each heading of the Markdown file in the order of the file, one per line: the heading as written, with its `#` marks, indented by two spaces for each level below the file's highest heading level, followed by its line range in parentheses, as `(<first>-<last>)`.
- **TOOL-11.** A heading's line range is inclusive and counts lines from 1. It starts at the heading's line and ends at the line before the next heading with the same number of `#` or fewer, or at the file's last line.
- **TOOL-12.** A heading is a line that starts with one to six `#` and a space. A line inside a fenced code block is not a heading. A fence opens with a line, indented or not, of three or more backticks or tildes followed by nothing or by an info string, such as `markdown`; after backticks the info string holds no backtick. It closes with a line of the same mark, at least as long, and nothing else.
- **TOOL-13.** When `outline.py` gets no file, or a path that is not a file, it prints a message saying so to standard error, prints no outline, and exits with a non-zero status.
- **TOOL-17.** For a Markdown file without headings, `outline.py` prints nothing and exits with status 0.
- **TOOL-14.** In every project, Balka's included, root `AGENTS.md` tells an agent to run `python3 balka/tools/tree.py docs` before other work, and to print the outline of a Markdown file the tree shows with a size before reading it, then read only the sections its task needs.
- **TOOL-15.** The core does not tell an agent to run the tree or the outline, or `tree docs`, except in the passage for root `AGENTS.md` that ADOPT-7 names.

## Core

What every project receives from Balka, how it reads in the project it is in, and where a project changes the loop for itself. Scenarios: [`features/core.md`](../features/core.md).

- **CORE-1.** The core is the directory `balka/`, and everything in it. A project receives it whole, and receives nothing else from Balka's repository.
- **CORE-2.** The core holds `balka/README.md`, which says what Balka is and what the directory holds, the core entry, the concepts every project uses in `balka/concepts.md`, the loop guidance with the verifier's definition, the guidance for input data, the rules for project knowledge and for designing for present needs, the adoption and update procedures, the tools in `balka/tools/`, and its version and release notes.
- **CORE-3.** The core entry is `balka/AGENTS.md`. It maps each kind of work on a change, and the handling of input data, to its guidance in the core and to the project's own document at its standard path, and it holds the rules for work on a change that root `AGENTS.md` does not.
- **CORE-4.** Where the core names a document or a directory of the project, it names a standard path and means the one of the project it is in. The standard paths are root `AGENTS.md`, `README.md`, `docs/product.md`, `docs/behavior.md`, `features/`, `docs/deploy.md`, `docs/maintain.md`, the numbered change directories under `changes/`, `changes/todo.md`, `inbox/`, and `tools/`.
- **CORE-5.** The core holds no fact about Balka's own project: not its scope, its clauses or their IDs, its scenarios, its delivery or maintenance procedure, or its change records. It links to no file outside the core except by a standard path.
- **CORE-6.** Balka's own repository is a project that uses the core as any project does: its root `AGENTS.md` is as KNOW-3 says, and its own product knowledge, behavior contract, scenarios, procedures, and records are at the standard paths, outside the core.
- **CORE-7.** Only a change in Balka's repository changes the core. In any other project nothing in the core is edited: it changes only by an update, as UPDATE-5 says.
- **CORE-8.** A project changes or extends the loop for itself in its own documents, where KNOW-3 and KNOW-4 put its rules: the few every task needs in root `AGENTS.md`, and the rest in the document in `docs/` for their topic. It needs no other file for them, and an update leaves them alone, as UPDATE-5 says.
- **CORE-9.** Where a project's own documents differ from the core, they apply in that project, and the core entry says so.
- **CORE-10.** A reader tells whose a rule is by where it is: in the core it is Balka's, and anywhere else it is the project's.
- **CORE-11.** Balka's own documents say that a term every project uses goes into `balka/concepts.md`, in place of the `docs/product.md` that DESIGN-2 names.
- **CORE-12.** Balka's own documents say that a change to the core follows RELEASE-2 and RELEASE-3.

## Adopting

How a project takes in the core and sets up the documents it writes itself. Scenarios: [`features/adopting.md`](../features/adopting.md).

- **ADOPT-1.** A project adopts Balka by one procedure, `balka/adopt.md`, which Balka's root README and `balka/README.md` link to. Following it needs only Git and the files of the two repositories: no plugin, marketplace, or client-specific installation.
- **ADOPT-2.** Adoption takes the core from a released version, as RELEASE-4 defines one: the newest. It does not take the core from a revision that is not released.
- **ADOPT-3.** Before writing anything, the agent reports to the project's owner what the project will receive, which of the project's existing documents it will reuse and where each will go, what the project has to write itself, and each conflict.
- **ADOPT-4.** A conflict is a file or directory of the project at a standard path that holds something other than what Balka keeps there, such as a `docs/behavior.md` that is not a behavior contract, a `changes/` that holds something other than change records and a todo list, or anything in `balka/` that is neither the core nor something ADOPT-12 moves. The project's own root `AGENTS.md` and README, its existing scenarios, its existing change records, and an existing `tools/`, whatever it holds, are not conflicts; ADOPT-7, ADOPT-11, ADOPT-12, and TOOL-4 cover them. The owner decides each conflict, and the agent writes nothing while one is undecided.
- **ADOPT-5.** The project receives the core exactly as the released version has it.
- **ADOPT-6.** The project writes its own documents at the standard paths: its root `AGENTS.md` and README, its product knowledge, its behavior contract and scenarios, its delivery and maintenance procedures, and `changes/todo.md`. Adoption copies nothing of Balka's own project into them.
- **ADOPT-7.** After adoption the project's root `AGENTS.md` is as KNOW-3 says. The adoption procedure gives the short passage that adoption adds to it: how to find the project's documents and tools and read a large document, as TOOL-14 says, where its product knowledge and its contract are, the core entry for work on a change and for input data, that the contract changes only in Design, and that a question is not permission to change files. Adoption keeps what the project wrote there, except as ADOPT-10 and ADOPT-17 say.
- **ADOPT-8.** Where the project already maintains a document that holds what a standard path holds, the agent moves that document, or that part of it, to the standard path. It does not write that knowledge a second time.
- **ADOPT-9.** After moving a document, the agent updates the links to it in the project's maintained documents and code.
- **ADOPT-10.** Where the project's existing documents say how its changes move and that differs from the core, the agent asks the owner, for each difference, whether the project keeps it as CORE-8 says or drops it. It decides neither on its own.
- **ADOPT-11.** Existing scenarios that are in a usable state, which means each is readable, has one consistent shape, and can be run or walked through as written, stay in their files and their format and remain the project's contract. `docs/behavior.md` names each such feature and links to its scenario file, and adoption writes no clauses for them: a feature gets its clauses when a change next designs it. This is in place of what DESIGN-4, DESIGN-10, and DESIGN-11 say, for those scenarios only.
- **ADOPT-16.** Where the project's scenarios are not in that state, or it has none, the agent says so in the report ADOPT-3 names. On the owner's decision it brings them into the shape DESIGN-11 gives or writes the project's scenarios from scratch, and the owner accepts them as a design, as DESIGN-26 says. It does not treat unusable scenarios as the contract.
- **ADOPT-17.** Where the project's root `AGENTS.md` holds more than KNOW-3 gives it, the agent proposes to the owner which parts move to the document in `docs/` for their topic, and moves them on the owner's decision. Nothing it moves is lost or written twice.
- **ADOPT-12.** The project's existing change records keep their numbers and their format. Where they are under `balka/`, the agent moves them to `changes/`, and a todo list there to `changes/todo.md`. It does not rewrite them or the links inside them, and the next change takes the next unused number, as PLAN-6 says.
- **ADOPT-13.** The agent writes a document the project lacks from the project's files and its owner's answers. What neither says it asks the owner, as LOOP-24 says, and does not fill in.
- **ADOPT-14.** Running the procedure again in a project that has adopted changes nothing that is in place: a core that matches its version, and each project document at its standard path, stay as they are. The agent reports what it found in place and does only what is missing.
- **ADOPT-15.** When it has finished, the agent tells the owner the version the project received, what it moved, what it wrote, and what is left for the project to write.

## Updating

How a project tells which version of the core it has and takes a newer one. Scenarios: [`features/updating.md`](../features/updating.md).

- **UPDATE-1.** The core entry sends an agent asked which Balka the project has, or to take a newer one, to `balka/update.md`. Following it needs only what ADOPT-1 names.
- **UPDATE-2.** The version of the core a project has is the one its `balka/VERSION` names, as RELEASE-1 says.
- **UPDATE-3.** The agent tells the owner which released versions are newer than the project's and, from the release notes of each, what it changes and what the project has to do when it takes it.
- **UPDATE-4.** An update goes to a released version, as RELEASE-4 defines one: the newest. The agent follows the update procedure of the version it is taking, not the one the project has.
- **UPDATE-5.** An update replaces the directory `balka/` whole with that of the version taken, including removing what that version no longer has. It changes nothing outside `balka/`.
- **UPDATE-6.** Before replacing anything, the agent compares the project's core with that of the released version its `VERSION` names. When they differ, or that version cannot be found, the update cannot be applied cleanly: the agent reports each difference to the owner and replaces nothing.
- **UPDATE-7.** The agent reports to the owner what the release notes say a project has to do, for each version between the project's and the one taken. It does none of it on its own: what the project wrote changes only by the project's own decision.
- **UPDATE-8.** When it has finished, the agent tells the owner the version the project had, the version it has now, and what it reported as UPDATE-6 and UPDATE-7 say.

## Release

How the core gets its versions and how a version becomes available to projects. Scenarios: [`features/release.md`](../features/release.md).

- **RELEASE-1.** The core's version is the one line of `balka/VERSION`, in the form `<major>.<minor>`. The first version is `1.0`.
- **RELEASE-2.** A change to Balka that changes anything in the core raises the version to the next minor one, in the same commit, unless the version there is not yet released. A change that leaves the core as it is leaves the version as it is.
- **RELEASE-3.** `balka/release-notes.md` has a section for each version, which says what the version changes for a project and what a project has to do when it takes it. A change to the core writes its part of the section for the version RELEASE-2 gives it.
- **RELEASE-4.** A released version is the tag `v<version>` at Balka's origin, on a revision of `main` whose `balka/VERSION` names that version. A version without that tag is not available to projects, whatever branch holds it.
- **RELEASE-5.** Balka's delivery procedure names the release as a target that needs a release authorization from Nikita Furletov, as DEPLOY-10 to DEPLOY-12 say. The agent brings a change to it only when the version in the change's revision is not yet released, and its request shows the release notes for that version. Otherwise the target has nothing for that change, and DEPLOY-15 counts only the other target.
- **RELEASE-6.** The agent delivers to the release by creating the tag RELEASE-4 names on the authorized revision and pushing it. The delivery worked when the origin shows that tag on that revision.
- **RELEASE-7.** A release tag at the origin is never moved or deleted. A released version that turns out wrong is corrected by a later version, and that is the release's rollback.

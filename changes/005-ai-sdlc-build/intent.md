# Intent: AI SDLC Build — accept an implementation plan and build the change

Author: Nikita Furletov. Owner: Nikita Furletov. Date: 2026-12-11.

## Problem

Balka's [AI SDLC loop](../002-ai-sdlc-loop/intent.md) puts Build after an accepted design and says Build is accepted twice, but gives no guidance for the stage itself. Agents start changing the system before anyone has reviewed how they will do it, and they can bend the agreed contract toward the easiest implementation. What they hand over does not always show which checks ran, which were checked by hand, and which did not run at all, so Test cannot tell what it is verifying. And only Design says that work which is not accepted is revised rather than rejected; the loop does not say it for every stage, and no stage asks the owner to say what is wrong and how to fix it.

## Proposed outcome

Balka provides the Build process described in [The AI-native SDLC playbook](https://claude.com/resources/articles/the-ai-native-sdlc-playbook). Build first agrees on how the change will be made, then makes it against the contract accepted in [Design](../004-ai-sdlc-design/intent.md) until the checks pass.

Writing the checks and passing them are kept apart, like a generator and a discriminator. Design writes the scenarios, Build tries to pass them and does not write or change them, and Test verifies independently that they pass. Build never grades its own work.

- **Reading the design.** The agent reads the accepted intent and spec, the clauses the change adds, changes, or retires in `docs/behavior.md`, and their scenarios in `features/`. It inspects the repository and loads the project knowledge the work needs.
- **The plan.** Before changing anything, the agent writes `plan.md` next to the intent and the spec. The plan links to them and names the clauses and scenarios the work proves, the files that change, the order of work, risks and how to roll back, alternatives considered, and the commands that verify the work. It also lists the documents whose facts the change affects and what changes in the project's deployment and maintenance procedures, or says why nothing does. The agent asks the owner about unresolved decisions and revises the plan until another agent could implement it without the conversation.
- **Accepting the plan.** The owner reads the plan and accepts it in chat. Where the project's documents name a reviewer that a plan needs, the owner consults them. The agent records the acceptance in Git, and implementation starts only after it.
- **No dead ends.** A plan or a built change is never rejected. When the owner does not accept it, the owner says what is wrong and how to fix it, the agent revises the work, and asks again. Only the intent can be rejected, because rejecting it drops the whole idea. This rule applies to every stage, not only Build, so it moves from the Design guidance into the loop, and Design refers to it.
- **With a runner.** Build starts from the new scenarios that Design showed failing because the behavior is missing. The agent implements the accepted plan until those scenarios and the project's applicable build, test, and lint checks pass. Removing the marker that let a scenario fail on purpose is its only edit to scenario files.
- **Without a runner.** The scenarios are a checklist the agent walks through by hand. It records which expectations it checked and what remains unchecked, and does not claim that the scenarios ran. A change that adds or changes no scenarios says so in the plan and keeps the existing ones as they are.
- **The contract stays fixed.** Build changes only the implementation. Unit tests belong to the implementation: the agent may add, rewrite, or remove them as the code changes, and they do not replace scenario evidence. When the work shows that a clause or a scenario is wrong, missing, or cannot reach the implementation, the agent stops and returns the finding to Design and its owner. A finding that changes the problem, the outcome, or the scope returns to Plan.
- **Documents and departures.** The agent updates the affected documents in the same commit as the implementation, and records in `plan.md` where and why the work departed from the plan.
- **Accepting the build.** The agent presents the built change with its evidence: the checks it ran and their results, the scenarios it walked through by hand, and the checks it could not run and why. The owner accepts the built change in chat, and the agent records the acceptance in Git. The change then passes to Test for independent verification; Build's own checks do not make it verified.

## Affected users and systems

Owners reviewing plans and built changes, agents planning and implementing changes, and people and agents verifying them in Test. Balka's Build guidance and the loop's rule on acceptance are affected, as are the projects that adopt Balka and the plans, implementation, and evidence they hold.

## Constraints

Do not implement before the plan is accepted. Keep the work within the accepted intent and spec. Build does not create or change clauses or scenarios. Report blocked or unrun checks as such; do not claim that the change passed them.

Keep the process independent of the app, model, harness, language, and runner. Choosing or building a runner, [verification setup](../todo.md#other-work), and [controls](../todo.md#agent-development) that enforce these rules are separate work. Independent verification belongs to [Test](../006-ai-sdlc-test/intent.md), and delivery to [Deploy](../007-ai-sdlc-deploy/intent.md).

## Open questions

None.

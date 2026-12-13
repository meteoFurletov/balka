# Intent: AI SDLC Test — independently verify the change and resolve findings

Author: Nikita Furletov. Owner: Nikita Furletov. Date: 2026-12-13.

## Problem

Balka's [AI SDLC loop](../002-ai-sdlc-loop/intent.md) puts Test after Build and says Build never grades its own work, but gives no guidance for Test itself. Build implements until its checks pass, but nothing makes sure it has the tools to check the work: a single command that runs all the scenarios, or a way to start the app and use it. Without them, the agent reads the code and reasons about it instead of seeing what the change does. Balka itself has no runner: its scenarios are checklists walked through by hand, and the loop keeps a separate path for projects without a runner, so a scenario can pass without ever running. Nothing checks either that changes to the guidance agents follow leave them doing the work as well as before. Nothing looks at the work from outside before the owner sees it either, so the verdict comes from the same assumptions that produced the code. The first design of this change made Test a separate stage that verified the built change in other chats, and the owner had to carry the rounds between Build, Test, and their acceptances. That needed extra rules to hold together and kept the owner in work that needs no decision from them. [The AI-native SDLC playbook](https://claude.com/resources/articles/the-ai-native-sdlc-playbook) instead gives the working session a way to check its own work before a person sees it, and a verifier subagent that runs in a fresh context once the session believes the work is done.

## Proposed outcome

Balka provides the Test process described in the playbook. Test runs inside [Build](../005-ai-sdlc-build/intent.md), without the owner, and what reaches the owner has already passed it.

- **Tools to verify the work.** The project gives the agent a way to check its own work, and its documents name each tool once, with an example of a healthy result:
  - `make specs`, which runs all the scenarios;
  - `make deploy`, which runs the app on the agent's machine or in a sandbox, so the agent can use it as a person would and see the changed behavior instead of inferring it;
  - `make lint`, which checks the code and the documents;
  - for a user interface, a browser or screenshot tool, so the agent can compare the result with the accepted design.

  When a tool is missing, the agent says what it could not check.
- **A runner for every project.** Scenarios always run; there is no path without a runner. Balka helps each project find a runner that suits it. Balka's own runner checks its scenarios with many small queries to cheap or free language models: each follows the guidance a step at a time, and the runner checks that it does what the scenario expects. This shows that the process works as written and that agents can follow it.
- **The feedback loop.** Build checks its own work as it goes, as many times as the work needs: it runs the checks, uses the app, and fixes what fails. Verification is part of "done": Build runs the checks before reporting the work complete and shows their output, so the evidence comes from the tools, not from the agent's account. When a check fails, Build fixes the code, not the check. For a user interface, Build implements, takes a screenshot, compares it with the design, and adjusts.
- **Protecting the checks.** An agent fixing code must not be able to weaken the check on that code. A change that touches a scenario or a check while fixing code is a finding, not a fix.
- **The verifier.** When Build believes the work is done, it runs a verifier in a fresh context, so the verdict is not colored by the assumptions that produced the code. This is required for every built change. The verifier does not see Build's conversation. It uses the same tools: it runs the app, exercises the changed behavior and the nearest neighboring flows, and reports what it ran, what it saw, and any behavior that does not match the plan. It fixes nothing; it reports only. Balka gives it no further scope; the verifier works out what to check from the change.
- **Fixing what it finds.** Build fixes what the verifier reports and runs a fresh verifier again on the fixed work, repeating until the verifier reports nothing open. If a fresh verifier reports a problem that Build has already fixed, more rounds will not help: something is wrong outside the change, for example the verifier itself. Build stops and tells the owner what was reported and what it fixed.
- **Without the owner.** The owner does not manage the verifier or the rounds between Build and the verifier. Build runs them on its own.
- **One definition.** The verifier is defined once in the repository, so every Build uses the same one, whatever runs the agents.
- **Continuous evals.** A project whose agents are steered by configuration, such as `AGENTS.md`, guidance, skills, or hooks, tests that configuration like code. A suite of real tasks with their accepted outcomes runs in CI on every change to the configuration and on a schedule, and a change that lowers the pass rate is reviewed before it merges. Each incident adds a task that stays in the suite. Balka has such a suite for its own guidance.
- **One acceptance.** The owner sees the final built change with Build's evidence, including the tools' output, and the verifier's last report, and accepts it once, in chat. There is no separate acceptance of Test. The change then passes to [Deploy](../007-ai-sdlc-deploy/intent.md). A verified change is not delivered, and verification says nothing about how it runs in use.

## Affected users and systems

Owners accepting built changes, and agents building them. Balka's loop, its acceptance rules, and the Build guidance are affected. The projects that adopt Balka gain a verifier in every Build and provide these commands, the runner, and the environment their agents use to check their work, and run evals of their agent configuration in CI. Balka gains a runner for its own scenarios and an eval suite for its own guidance. The Test design accepted earlier for this change, with its separate stage, change branch, and rounds between chats, is replaced.

## Constraints

Keep the process independent of the app, model, harness, and language. Balka says which commands a project gives its agents; the project chooses what runs behind them, including its runner. Balka's own runner and evals do not depend on one model provider, and keep their cost low enough to run on every change. The verifier runs as a subagent, a separate session, or a separate run, as the harness allows. The agent uses the app only on its own machine or in a sandbox, never in production; delivery belongs to Deploy. The verifier and Build do not change clauses or scenarios; a finding that one is wrong goes to Design, and a finding that changes the problem, the outcome, or the scope goes to Plan, as now. [Controls](../todo.md#agent-development) that enforce these rules, such as a hook that blocks edits to checks during a fix, are separate work.

## Open questions

None.

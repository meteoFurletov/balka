# Intent: AI SDLC Test — independently verify the change and resolve findings

Author: Nikita Furletov. Owner: Nikita Furletov. Date: 2026-12-13.

## Problem

Balka's [AI SDLC loop](../002-ai-sdlc-loop/intent.md) puts Test after Build and says Build never grades its own work, but gives no guidance for Test itself. Build implements until its checks pass, and nothing looks at the work from outside before the owner sees it, so the verdict comes from the same assumptions that produced the code. The first design of this change made Test a separate stage that verified the built change in other chats, and the owner had to carry the rounds between Build, Test, and their acceptances. That kept the owner in work that needs no decision from them. [The AI-native SDLC playbook](https://claude.com/resources/articles/the-ai-native-sdlc-playbook) instead has the working session check its own work before a person sees it, with a verifier subagent that runs in a fresh context once the session believes the work is done.

## Proposed outcome

Balka provides the verifier and feedback loop described in the playbook. Test runs inside [Build](../005-ai-sdlc-build/intent.md), without the owner, and what reaches the owner has already passed it.

- **The feedback loop.** Build checks its own work as it goes, as many times as the work needs. Verification is part of "done": Build runs the checks before reporting the work complete and shows their output. When a check fails, Build fixes the code, not the check.
- **The verifier.** When Build believes the work is done, it runs a verifier in a fresh context, so the verdict is not colored by the assumptions that produced the code. This is required for every built change. The verifier does not see Build's conversation. It exercises the changed behavior and the nearest neighboring flows with the checks the project has, and reports what it ran, what it saw, and any behavior that does not match the plan. It fixes nothing; it reports only. Balka gives it no further scope; the verifier works out what to check from the change.
- **Fixing what it finds.** Build fixes what the verifier reports and runs a fresh verifier again on the fixed work, repeating until the verifier reports nothing open. If a fresh verifier reports a problem that Build has already fixed, more rounds will not help: something is wrong outside the change, for example the verifier itself. Build stops and tells the owner what was reported and what it fixed.
- **Without the owner.** The owner does not manage the verifier or the rounds between Build and the verifier. Build runs them on its own.
- **One definition.** The verifier is defined once in the repository, so every Build uses the same one, whatever runs the agents.
- **One acceptance.** The owner sees the final built change with Build's evidence and the verifier's last report, and accepts it once, in chat. There is no separate acceptance of Test. The change then passes to [Deploy](../007-ai-sdlc-deploy/intent.md). A verified change is not delivered, and verification says nothing about how it runs in use.

## Affected users and systems

Owners accepting built changes, and agents building them. Balka's loop, its acceptance rules, and the Build guidance are affected, and the projects that adopt Balka gain a verifier in every Build.

## Constraints

Keep the verifier independent of the app, model, and harness: it runs as a subagent, a separate session, or a separate run, as the harness allows. The verifier and Build do not change clauses or scenarios; a finding that one is wrong goes to Design, and a finding that changes the problem, the outcome, or the scope goes to Plan, as now. The [verification tools](../todo.md#other-work) the verifier would use, a [scenario runner](../todo.md#other-work) for every project, [continuous evals](../todo.md#other-work), and [controls](../todo.md#agent-development) that enforce these rules are separate work.

## Open questions

None.

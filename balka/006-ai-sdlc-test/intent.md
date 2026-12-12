# Intent: AI SDLC Test — independently verify the change and resolve findings

Author: Nikita Furletov. Owner: Nikita Furletov. Date: 2026-12-12.

## Problem

Balka's [AI SDLC loop](../002-ai-sdlc-loop/intent.md) puts Test after Build and says Build never grades its own work, but gives no guidance for Test itself. Build's passing checks do not show that the change meets the accepted contract, or that the checks still prove what was agreed. Without guidance, each verifier decides for itself what to check, how to tell a finding from a pass, where to record the result, and when an earlier result no longer holds after a fix. Verifying [the Build change](../005-ai-sdlc-build/intent.md) worked out these answers in chat, and nothing in the repository keeps them for the next verifier. It also showed that the owner carries every round between Build and Test by hand: accepting the built change, starting Test, sending each finding back, accepting the fixed build again, and restarting Test. Most of these rounds need no decision from the owner.

## Proposed outcome

Balka provides the Test process described in [The AI-native SDLC playbook](https://claude.com/resources/articles/the-ai-native-sdlc-playbook). Test checks the built change independently against the contract accepted in [Design](../004-ai-sdlc-design/intent.md), records what it found, and sends findings to the stage that fixes them. Build and Test work through implementation findings between themselves, and the owner accepts the result once, when both agree the work is complete.

- **Build hands over to Test.** Once the owner has accepted the plan and Build's own checks pass against the scenarios, Build does not ask the owner to accept the built change. It starts Test itself, in a new chat, session, or agent run, as the harness allows.
- **Independence.** The verifier is not the agent that built the change and works without Build's conversation. It reads the accepted intent, spec, and plan, the clauses the change adds, changes, or retires in `docs/behavior.md` and their scenarios in `features/`, the project knowledge the change touches, the change itself, and the evidence Build recorded.
- **What it checks.** That every clause and scenario the change covers holds in the implementation. That the contract is unchanged since Design accepted it, and that no check passes because it was weakened, skipped, or removed. Unit tests may change with the code; the verifier checks that such changes follow the reworked code rather than hide a failure. That the departures recorded in the plan are all the departures there are, and stay within the accepted intent and spec. That the affected documents are current. The verifier runs the project's applicable scenario, build, test, and lint checks, and exercises the changed behavior and the flows next to it. A change to a user interface is compared with the accepted design where one exists.
- **Without a runner.** The scenarios are a checklist the verifier walks through by hand. It says which expectations it checked and what remains unverified, and does not claim that the scenarios ran.
- **Changes to agent guidance.** A change to guidance or controls for agents is also tried on agents with tasks that exercise it, because passing scripts and a careful reading do not show what agents do.
- **Findings, not fixes.** The verifier records findings with their evidence and does not fix them during Test.
- **Implementation findings go straight to Build.** Findings in the implementation or the documents go back to Build without the owner. Build fixes them, and Test verifies the fixes and the behavior they affect. They repeat this until Test finds nothing open. When they cannot agree, for example the same finding keeps coming back, they stop and ask the owner.
- **Contract and intent findings go to the owner.** A finding that a clause or a scenario is wrong, missing, or cannot reach the implementation stops the work and goes to the owner and Design. A finding that changes the problem, the outcome, or the scope goes to the owner and Plan.
- **The result.** The result names the revision it verified, what was checked and how, the outcomes, the findings still open, and the checks that could not run and why. It tells checks that ran, manual review, and agent exercises apart. There is one current result for a change, and it applies only to the revision it names; after further changes, the affected checks run again.
- **One acceptance for Build and Test.** When Test passes with no finding open, it tells Build that the work is complete. Only then does the agent present the built change with Build's evidence and Test's result to the owner. The owner accepts Build and Test together in chat, and one commit records the implementation, the documents, the evidence, and the acceptance. This replaces the separate acceptances of the built change and of Test. The plan is still accepted before implementation. The change then passes to [Deploy](../007-ai-sdlc-deploy/intent.md). A verified change is not delivered, and verification says nothing about how it runs in use.

## Affected users and systems

Agents building and verifying changes, owners resolving findings that reach Design or Plan, owners accepting Build and Test together, and people reviewing the change for delivery. Balka's loop, its acceptance rules, and the Build guidance are affected, as are the projects that adopt Balka and the evidence they keep.

## Constraints

Verify within the accepted intent, spec, and plan. Test does not change clauses or scenarios to make the change pass. Report failed, blocked, and unrun checks as such; do not claim that the change passed them.

Keep the process independent of the app, model, harness, language, and runner. [Verification setup](../todo.md#other-work), [controls](../todo.md#agent-development) that enforce these rules, [verifying Balka itself](../todo.md#other-work), and [continuous evals](../todo.md#other-work) are separate work. Defining the contract belongs to Design, and delivery and release authority to Deploy.

## Open questions

None.

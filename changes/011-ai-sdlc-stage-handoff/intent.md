# Intent: AI SDLC loop — run each stage in its own chat

Author: Nikita Furletov. Owner: Nikita Furletov. Date: 2026-12-02.

## Problem

When the owner accepts an intent, a design, or an implementation plan, the agent records the decision and then waits. The owner has to send another prompt just to say "go on", even though the [loop](../002-ai-sdlc-loop/intent.md) already says what comes next. When the work does go on in the same chat, the next stage inherits the whole conversation, with its assumptions and dead ends, instead of starting from what was accepted. [Plan](../003-ai-sdlc-plan/intent.md) and [Design](../004-ai-sdlc-design/intent.md) left automatic transitions out of scope, so no intent covers this step.

## Proposed outcome

Each stage runs in its own chat and ends with an acceptance and a commit. Writing and revising the intent happens in one chat; once the intent is accepted and committed, Design starts in a new chat right away, without waiting for another prompt. The same holds for Build, Test, Deploy, and Maintain.

- **Each stage ends with an acceptance.** The owner accepts the intent and the design. Where the loop lets work go on without the owner, the agent accepts the stage once its conditions hold: Build when its checks pass, Test when verification passes and findings are resolved. Deploy ends with the approvals it requires. Accepting the implementation plan does not end Build: the same chat builds the change.
- **Commit at the end of each stage.** The agent commits the stage's work with a message that says what was accepted, for example "Accept intent: run each stage in its own chat". The owner's acceptance of the plan is committed the same way. Pushing follows the project's rules. If the commit fails, the agent reports it and does not move on.
- **Small edits.** If the owner accepts with a small edit, such as fixing a word or a string, the agent applies it, commits, and moves on. For a larger edit, it shows the result and asks for acceptance again.
- **Short handoff.** The agent starts the new chat, session, or agent run with whatever the harness provides and gives it a short task: the change's directory and the stage to start. The new chat reads the accepted artifacts from the repository and does not depend on the previous conversation. The agent tells the owner where the next stage is running and stops. If the harness cannot start a new chat, the agent gives the owner the task to paste into one.
- **Findings go back the same way.** Findings that return work to an earlier stage are committed and start that stage in a new chat, with the findings in its task.
- **No implied approvals.** Starting a stage never accepts its artifact, and the agent's acceptance of a stage never replaces the owner's acceptance or release authorization.
- **Owner questions stop the work.** If a stage needs a decision only the owner can make, the agent asks in chat and waits. It does not guess to keep moving.
- **The owner can hold.** If the owner accepts and says to wait, the agent commits and does not start the next stage.

## Affected users and systems

Owners accepting stage artifacts, and agents carrying work between stages. Balka's process guidance and the projects' Git history are affected.

## Constraints

This intent changes when and where each stage runs, not what each stage requires or who accepts it. The loop and the stage intents keep those rules.

Describe what the agent must do, not how a particular app or harness does it; do not keep a list of supported clients. If a chat ends before the handoff, the last commit is where the next agent continues; [change state](../todo.md#other-work) defines how. Helpers within a stage belong to [parallel work](../todo.md#agent-development), and enforcing the approvals belongs to [controls](../todo.md#agent-development).

## Open questions

None.

# Carry a change through the loop

Scenarios for the [Loop](../docs/behavior.md#loop) clauses. Balka has no scenario runner: these scenarios are a manual acceptance checklist, and they are not executed.

## Agent finds the loop guidance from the root

Covers: LOOP-1

- Given an agent is asked to start Design for `balka/004-ai-sdlc-design`
- When the agent follows root `AGENTS.md`
- Then the agent reads the loop guidance before it designs
  - [ ] The agent reads `docs/loop/AGENTS.md` before writing `spec.md`.

## Owner answers an open question without accepting

Covers: LOOP-5, LOOP-7, LOOP-8, LOOP-24

- Given Dana owns the intent and the Design stage of a change
- And the agent has drafted `spec.md` with one open question
- When Dana answers the open question without accepting the spec
- Then Design has not ended
  - [ ] The agent asks Dana to accept the spec.
  - [ ] Build does not start.

## Named stage owner accepts the spec

Covers: LOOP-6, LOOP-12, LOOP-13

- Given Dana owns the intent of the change "Import orders"
- And Dana names Alex as the owner of its Design stage
- When Alex accepts the spec in chat
- Then Alex's acceptance ends Design
  - [ ] The agent commits "Accept design: Import orders" with Alex as the commit's author.
  - [ ] Build starts without Dana accepting the spec.

## Build owner accepts the built change

Covers: LOOP-5, LOOP-9

- Given the owner of Build has accepted `plan.md`
- And the agent has finished the change, its checks pass, and a verifier has reported nothing open
- When the agent reports the built change to the owner of Build
- Then Build needs a second acceptance
  - [ ] The agent asks the owner of Build to accept the built change.
  - [ ] Deploy does not start before that acceptance.

## Intent's owner accepts the whole change

Covers: LOOP-10

- Given Dana owns the intent of a change and Alex owns its Maintain stage
- When Alex accepts the Maintain stage
- Then the change waits for Dana's acceptance
  - [ ] The agent asks Dana to accept the change as a whole.

## Agent hands off to a new chat

Covers: LOOP-16, LOOP-18

- Given the owner accepts the spec of `balka/004-ai-sdlc-design`
- When the agent has committed and pushed the acceptance
- Then Build runs in a new chat
  - [ ] The agent starts a new chat whose task names `balka/004-ai-sdlc-design` and Build.
  - [ ] The agent tells the owner where Build is running and stops.

## Agent hands off when the harness cannot start a chat

Covers: LOOP-19

- Given the owner accepts the spec of `balka/004-ai-sdlc-design`
- And the harness cannot start a new chat
- When the agent has committed and pushed the acceptance
- Then the owner can start Build
  - [ ] The agent gives the owner a task naming `balka/004-ai-sdlc-design` and Build to paste into a new chat.

## Owner holds the next stage

Covers: LOOP-15

- Given the owner accepts the spec and says to wait
- When the agent has committed the acceptance
- Then the next stage does not start
  - [ ] Build does not start.

## Verifier reports a finding that changes an accepted scenario

Covers: LOOP-21, LOOP-23, LOOP-24

- Given an accepted scenario says a repeated reservation records no new event
- And a verifier finds that the intent requires every reservation to be recorded
- When the verifier reports the finding
- Then the finding goes back to Design
  - [ ] The scenario is unchanged.
  - [ ] The work returns to Design with the finding in its task.
  - [ ] The agent asks the owner of Design to decide.

## Maintain records a change that does not affect maintenance

Covers: LOOP-27

- Given an accepted spec states that the change does not affect how the project is maintained
- And the change has been delivered
- When Maintain starts
- Then Maintain records that nothing in its procedures changes
  - [ ] The agent records that the change affects nothing in the maintenance procedures.
  - [ ] The agent asks the owner of Maintain to accept that.

## Owner sends a plan back with a fix

Covers: LOOP-9, LOOP-28, LOOP-29

- Given the agent has asked Dana to accept `plan.md` for the change "Import orders"
- When Dana says the plan leaves out rollback and asks for a step that restores the old parser
- Then the plan is revised, not rejected, and Build waits for its acceptance
  - [ ] The agent adds the step that restores the old parser and asks Dana again.
  - [ ] The agent makes no rejection commit.
  - [ ] Implementation does not start.

## Owner sends a built change back without a fix

Covers: LOOP-5, LOOP-28, LOOP-29

- Given the agent has asked Dana to accept the built change "Import orders"
- When Dana says the import summary is hard to read and does not say how to fix it
- Then the agent finds the fix itself, and Build continues instead of ending in a rejection
  - [ ] The agent revises the summary without asking Dana how to fix it, and asks Dana to accept the result.
  - [ ] The agent makes no rejection commit.
  - [ ] Deploy does not start.

## Builder finds that the scope is wrong

Covers: LOOP-22, LOOP-23, BUILD-14

- Given the accepted intent limits the change "Import orders" to CSV files
- And Build finds that the shops it names export only Excel files
- When the builder reports the finding
- Then the finding goes back to Plan
  - [ ] The agent commits the finding and starts Plan in a new chat with the finding in its task.
  - [ ] The agent does not add Excel import in Build.

## Agent plans the changes to delivery and maintenance

Covers: LOOP-26

- Given the accepted spec says the change adds a nightly import job to the deployment
- And `docs/deploy.md` describes how the project is deployed
- When the agent writes `plan.md`
- Then the plan covers the procedures that change
  - [ ] `plan.md` names the nightly job as a change to the procedure in `docs/deploy.md`.
  - [ ] `plan.md` names what changes in the maintenance procedures, or says why nothing does.

## Owner accepts the built change and Test ends with it

Covers: LOOP-12, LOOP-16, LOOP-30

- Given Dana owns the change "Import orders" and its Build stage
- And a verifier has reported nothing open on the built change
- When Dana accepts the built change
- Then Build and Test end with one acceptance, and Deploy is next
  - [ ] The agent commits "Accept build: Import orders" with Dana as the commit's author.
  - [ ] The agent makes no "Accept test" commit and does not ask Dana to accept Test.
  - [ ] The agent starts Deploy, not Test, as the next stage.

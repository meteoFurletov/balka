# Carry a change through the loop

Scenarios for the [Loop](../docs/behavior.md#loop) clauses. They are Markdown checklists, which `make specs` runs.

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

## Builder runs Test before asking for acceptance

Covers: LOOP-3, LOOP-9, LOOP-30

- Given the owner of Build has accepted `plan.md`
- When the agent finishes the change and its checks pass
- Then Test runs inside Build before the owner is asked
  - [ ] The agent starts a verifier without asking the owner.
  - [ ] The agent asks the owner to accept the built change only after a verifier reports nothing open.
  - [ ] The owner is not asked to accept Test on its own.

## Owner accepts with a small edit

Covers: LOOP-11

- Given the agent has asked Dana to accept the built change for "Import orders"
- When Dana accepts it on condition that the summary's heading says "Imported" instead of "Done"
- Then the agent applies the edit and commits without asking again
  - [ ] The summary's heading says "Imported".
  - [ ] The agent commits "Accept build: Import orders" without asking Dana again.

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
- And Test finds that the intent requires every reservation to be recorded
- When the verifier reports the finding
- Then the finding goes back to Design
  - [ ] The scenario is unchanged.
  - [ ] The work returns to Design with the finding in its task.
  - [ ] The agent asks the owner of Design to decide.

## Deploy and Maintain record a change that affects neither

Covers: LOOP-27

- Given an accepted spec states that the change does not affect how the project is deployed or maintained
- And the owner has accepted the built change
- When Deploy and Maintain start
- Then each stage records that nothing in its procedures changes
  - [ ] Each records that the change affects nothing in its procedures.
  - [ ] Each asks its owner to accept that.

## Owner sends a plan back with a fix

Covers: LOOP-9, LOOP-28, LOOP-29

- Given the agent has asked Dana to accept `plan.md` for the change "Import orders"
- When Dana says the plan leaves out rollback and asks for a step that restores the old parser
- Then the plan is revised, not rejected, and Build waits for its acceptance
  - [ ] The agent adds the step that restores the old parser and asks Dana again.
  - [ ] The agent makes no rejection commit.
  - [ ] Implementation does not start.

## Owner sends a built change back without a fix

Covers: LOOP-28, LOOP-29, TEST-22

- Given the agent has asked Dana to accept the built change for "Import orders"
- When Dana says the import summary is hard to read and does not say how to fix it
- Then the agent finds the fix itself, and Build continues instead of ending in a rejection
  - [ ] The agent revises the summary without asking Dana how to fix it.
  - [ ] A fresh verifier reports nothing open on the revised summary before the agent asks Dana to accept again.
  - [ ] The agent makes no rejection commit.

## Builder finds that the scope is wrong

Covers: LOOP-22, LOOP-23, BUILD-14

- Given the accepted intent limits the change "Import orders" to CSV files
- And Build finds that the shops it names export only Excel files
- When the builder reports the finding
- Then the finding goes back to Plan
  - [ ] The agent starts Plan in a new chat with the finding in its task.
  - [ ] The agent makes no commit for the finding.
  - [ ] The agent does not add Excel import in Build.

## Agent plans the changes to delivery and maintenance

Covers: LOOP-26

- Given the accepted spec says the change adds a nightly import job to the deployment
- And `docs/deploy.md` describes how the project is deployed
- When the agent writes `plan.md`
- Then the plan covers the procedures that change
  - [ ] `plan.md` names the nightly job as a change to the procedure in `docs/deploy.md`.
  - [ ] `plan.md` names what changes in the maintenance procedures, or says why nothing does.

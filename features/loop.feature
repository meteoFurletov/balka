# From balka/002-ai-sdlc-loop/spec.md. Tags name the requirements each scenario checks.
# No runner: the verifier uses these scenarios as a manual acceptance checklist.

Feature: Carry a change through the loop

  @R1
  Scenario: Find the loop guidance from the root
    Given an agent is asked to start Design for balka/004-ai-sdlc-design
    When the agent follows root AGENTS.md
    Then the agent reads docs/loop/AGENTS.md before writing spec.md

  @R4 @R8
  Scenario: An answer is not acceptance
    Given Dana owns the intent and the Design stage of a change
    And the agent has drafted spec.md with one open question
    When Dana answers the open question without accepting the spec
    Then the agent asks Dana to accept or reject the spec
    And Build does not start

  @R3 @R4 @R5
  Scenario: A stage owned by someone else
    Given Dana owns the intent of the change "Import orders"
    And Dana names Alex as the owner of its Design stage
    When Alex accepts the spec in chat
    Then the agent commits "Accept design: Import orders" with Alex as the commit's author
    And Build starts without Dana accepting the spec

  @R4
  Scenario: Build is accepted twice
    Given the owner of Build has accepted plan.md
    When the agent finishes the change and its checks pass
    Then the agent asks the owner of Build to accept the built change
    And Test does not start before that acceptance

  @R4
  Scenario: The intent's owner accepts the whole change
    Given Dana owns the intent of a change and Alex owns its Maintain stage
    When Alex accepts the Maintain stage
    Then the agent asks Dana to accept the change as a whole

  @R6
  Scenario: Hand off to a new chat
    Given the owner accepts the spec of balka/004-ai-sdlc-design
    When the agent has committed and pushed the acceptance
    Then the agent starts a new chat whose task names balka/004-ai-sdlc-design and Build
    And the agent tells the owner where Build is running and stops

  @R6
  Scenario: The harness cannot start a new chat
    Given the owner accepts the spec of balka/004-ai-sdlc-design
    And the harness cannot start a new chat
    When the agent has committed and pushed the acceptance
    Then the agent gives the owner a task naming balka/004-ai-sdlc-design and Build to paste into a new chat

  @R5
  Scenario: The owner holds the next stage
    Given the owner accepts the spec and says to wait
    When the agent has committed the acceptance
    Then Build does not start

  @R7
  Scenario: A finding that changes an accepted scenario
    Given an accepted scenario says a repeated reservation records no new event
    And Test finds that the intent requires every reservation to be recorded
    When the verifier reports the finding
    Then the scenario is unchanged
    And the work returns to Design with the finding in its task
    And the agent asks the owner of Design to decide

  @R9
  Scenario: A change that does not affect delivery or maintenance
    Given an accepted spec states that the change does not affect how the project is deployed or maintained
    And the owner has accepted Test
    When Deploy and Maintain start
    Then each records that the change affects nothing in its procedures
    And each asks its owner to accept that

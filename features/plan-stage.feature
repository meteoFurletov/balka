# From balka/003-ai-sdlc-plan/spec.md. Tags name the requirements each scenario checks.
# No runner: the verifier uses these scenarios as a manual acceptance checklist.

Feature: Capture and accept a change's intent

  @R1
  Scenario: Find the Plan guidance from the root
    Given Dana asks an agent to draft an intent for importing orders from CSV
    When the agent follows root AGENTS.md
    Then the agent reads docs/loop/plan-stage.md before writing intent.md

  @R2
  Scenario: Clarify an idea before writing it down
    Given Dana says only "orders should be importable from CSV"
    When the agent starts Plan
    Then the agent asks Dana who imports the orders and what is out of scope
    And the agent has not written intent.md

  @R3 @R4
  Scenario: Write a new intent
    Given the highest change number under balka/ is 012
    And Dana requests that orders be importable from CSV
    And Sam writes the intent with the agent
    When the agent writes the intent
    Then the intent is balka/013-import-orders/intent.md
    And it starts with "# Intent: Import orders"
    And the next line names Sam as the author and Dana as the owner, with the date
    And its sections are Problem, Proposed outcome, Affected users and systems, Constraints, and Open questions

  @R4 @R7
  Scenario: The owner accepts, not the author
    Given the intent for "Import orders" names Sam as the author and Dana as the owner
    When Sam says the intent looks right
    Then the agent asks Dana to accept or reject the intent
    And the agent does not commit "Accept intent: Import orders"

  @R6
  Scenario: Ask an open question in chat
    Given the draft intent for "Import orders" leaves open whether duplicate orders are skipped
    When the agent shows Dana the draft
    Then the agent asks Dana in chat whether duplicate orders are skipped
    And after Dana answers, the intent records the answer
    And the agent asks Dana to accept or reject the intent

  @R5 @R7
  Scenario: Accept an intent that promotes a todo item
    Given balka/todo.md has an item "CSV order import"
    And the draft intent for "Import orders" covers that work
    When Dana accepts the intent in chat
    Then the agent commits "Accept intent: Import orders" with Dana as the commit's author
    And the same commit removes "CSV order import" from balka/todo.md

  @R7
  Scenario: Record a rejected intent
    Given balka/todo.md has an item "CSV order import"
    And the draft intent for "Import orders" covers that work
    When Dana rejects the intent in chat
    Then the agent commits the draft as "Reject intent: Import orders" with Dana as the commit's author
    And balka/todo.md still has the item "CSV order import"
    And Design does not start

  @R5
  Scenario: Leave an unrequested integration out of the intent
    Given Dana asked for orders to be importable from CSV
    And Dana has not asked for a connection to the shop's order API
    When the agent writes the intent
    Then neither the intent nor its open questions mention the shop's order API

  @R8
  Scenario: Revise an accepted intent in place
    Given the intent in balka/013-import-orders is accepted
    And Design finds that the intent leaves out returned orders
    When Dana decides that returned orders are in scope
    Then the agent edits balka/013-import-orders/intent.md
    And no new change directory is created
    And the agent asks Dana to accept the revised intent

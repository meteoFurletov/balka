# From balka/012-project-knowledge/spec.md. Tags name the requirements each scenario checks.
# No runner: the verifier uses these scenarios as a manual acceptance checklist.

Feature: Find project knowledge from the repository root

  @R1 @R2 @R10
  Scenario: Reach the vocabulary from AGENTS.md
    Given docs/product.md defines "owner" in Balka's vocabulary
    When a fresh agent is asked what "owner" means in Balka
    Then the agent starts from AGENTS.md
    And AGENTS.md leads it to docs/product.md
    And the agent answers from the definition in docs/product.md
    And the agent has not opened the change directories under balka/

  @R1 @R10
  Scenario: AGENTS.md points to guidance instead of copying it
    Given docs/project-knowledge.md holds the documentation-writing rules
    When a reader opens AGENTS.md
    Then AGENTS.md links to docs/project-knowledge.md for writing documentation
    And AGENTS.md does not repeat those writing rules

  @R1 @R2 @R10
  Scenario: The README is the front page
    Given docs/product.md defines Balka's vocabulary
    When a reader opens the README
    Then the README says what Balka is in a few lines
    And the README says to start from AGENTS.md
    And the README links to docs/product.md
    And the README does not define the vocabulary terms

  @R3
  Scenario: Name a build target instead of copying its steps
    Given the project's Makefile has a "check" target that runs the tests and the linter
    When an agent documents how to check a change
    Then the guidance says to run "make check" before handing a change to Test
    And the guidance does not list the commands the target runs

  @R4
  Scenario: Open a change's records when working on it
    Given change 012 is in Design
    When an agent is asked to revise the spec for change 012
    Then the agent reads balka/012-project-knowledge/intent.md
    And the agent does not open the other change directories under balka/

  @R4 @R10
  Scenario: Tell an accepted intent from built guidance
    Given intent 007 for Deploy is accepted
    And docs/ describes no Deploy guidance
    When a fresh agent is asked what Balka's Deploy stage does today
    Then the agent answers that Deploy is planned in a record but not built
    And the agent does not describe intent 007 as current behavior

  @R4
  Scenario: A record is not evidence
    Given balka/capability-review.md says the old watcher detected CI drift
    And no current guidance or check covers CI drift
    When an agent is asked whether Balka detects CI drift
    Then the agent answers that nothing current detects it
    And the agent cites the review only as a record

  @R5 @R10
  Scenario: Link to the scenarios for exact behavior
    Given features/project-knowledge.feature holds the accepted scenarios for finding knowledge
    When a reader looks up how Balka handles project knowledge
    Then docs/project-knowledge.md links to the feature file for the exact behavior
    And docs/project-knowledge.md does not restate the scenarios' steps

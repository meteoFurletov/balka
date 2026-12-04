# From balka/012-project-knowledge/spec.md. Tags name the requirements each scenario checks.
# No runner: the verifier uses these scenarios as a manual acceptance checklist.

Feature: Keep project knowledge current through a change

  @R6
  Scenario: List the documents a change affects
    Given docs/product.md defines "owner"
    And an accepted spec renames "owner" to "product owner"
    When the agent writes plan.md
    Then plan.md lists docs/product.md as affected

  @R6
  Scenario: Say why no document is affected
    Given an accepted spec fixes how dates are parsed in an import script
    And no document describes date parsing
    When the agent writes plan.md
    Then plan.md states that no document describes date parsing

  @R7
  Scenario: Update affected documents with the implementation
    Given plan.md lists docs/product.md as affected by renaming "owner"
    When the agent builds the change
    Then the commit that renames "owner" in the guidance also updates docs/product.md
    And docs/product.md defines "product owner"

  @R8
  Scenario: Catch a claim that contradicts its source
    Given the change updated a document under docs/ to say "make check" runs the linter
    And the Makefile's check target does not run the linter
    When the verifier reviews the change
    Then the verifier reaches the claim from AGENTS.md
    And the verifier reports that the claim contradicts the Makefile

  @R8
  Scenario: Report a check that could not be run
    Given the guidance says the service starts with "make run"
    And the verifier's environment cannot start the service
    When the verifier reviews the change
    Then the verification result lists "make run" as unverified
    And the verification result does not say the service starts

  @R9
  Scenario: Report a contradiction with an accepted scenario
    Given an accepted scenario says repeating a reservation records no new event
    And the implementation records a second event when a reservation is repeated
    When the agent updates the guidance for that feature
    Then the agent reports the discrepancy to the owner
    And the scenario is unchanged
    And the guidance does not describe the second event as intended

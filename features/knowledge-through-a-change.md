# Keep project knowledge current through a change

Scenarios for the [Knowledge through a change](../docs/behavior.md#knowledge-through-a-change) clauses. Balka has no scenario runner: these scenarios are a manual acceptance checklist, and they are not executed.

## Agent lists the documents a change affects

Covers: KEEP-1

- Given `docs/import.md` says imported dates are read as day, month, year
- And an accepted clause changes the import to read ISO dates
- When the agent writes `plan.md`
- Then the plan names the document whose facts change
  - [ ] `plan.md` lists `docs/import.md` as affected.

## Agent says why no document is affected

Covers: KEEP-2

- Given an accepted clause fixes how dates are parsed in an import script
- And no document describes date parsing
- When the agent writes `plan.md`
- Then the plan explains why no document changes
  - [ ] `plan.md` states that no document describes date parsing.

## Agent updates an affected document with the implementation

Covers: KEEP-3

- Given `plan.md` lists `docs/import.md` as affected by reading ISO dates
- When the agent builds the change
- Then the document changes with the code
  - [ ] The commit that changes the date parsing also updates `docs/import.md`.
  - [ ] `docs/import.md` says imported dates are read as ISO dates.

## Verifier catches a claim that contradicts its source

Covers: KEEP-5, KEEP-6

- Given the change updated a document under `docs/` to say "make check" runs the linter
- And the Makefile's check target does not run the linter
- When the verifier reviews the change
- Then the verifier reports the contradiction
  - [ ] The verifier reaches the claim from `AGENTS.md`.
  - [ ] The verifier reports that the claim contradicts the Makefile.

## Verifier reports a check that could not be run

Covers: KEEP-7

- Given the guidance says the service starts with "make run"
- And the verifier's environment cannot start the service
- When the verifier reviews the change
- Then the verifier's report marks the check as unverified
  - [ ] The verifier's report lists "make run" as unverified.
  - [ ] The verifier's report does not say the service starts.

## Agent reports a contradiction with an accepted scenario

Covers: KEEP-8, LOOP-21

- Given an accepted scenario says repeating a reservation records no new event
- And the implementation records a second event when a reservation is repeated
- When the agent updates the guidance for that feature
- Then the owner hears of the contradiction and the promise stands
  - [ ] The agent reports the discrepancy to the owner.
  - [ ] The scenario is unchanged.
  - [ ] The guidance does not describe the second event as intended.

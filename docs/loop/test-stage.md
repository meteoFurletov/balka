# Test

Test runs inside Build, with Build's owner. Build checks its own work as it goes, and once it believes the work is done, a verifier in a fresh context checks it before the owner sees it. The acceptance of the built change ends Test as well as Build, so Test has no acceptance of its own, and the next stage is Deploy (LOOP-30). The owner manages neither the verifier nor the rounds between Build and the verifier, and is not involved until the one request to accept (TEST-26). Owners and acceptance follow [`docs/loop/AGENTS.md`](AGENTS.md), and the rest of Build follows [`docs/loop/build-stage.md`](build-stage.md). The exact behavior is in the [Test stage](../behavior.md#test-stage) clauses and [`features/test-stage.md`](../../features/test-stage.md).

## Checking as you go

- **Run the checks while building.** Run the project's checks as often as the work needs, and fix what fails (TEST-35).
- **Fix the code, not the check.** Do not weaken, skip, or remove a check to make it pass (TEST-37). A unit test or a scenario that is itself wrong follows "Building" in [`docs/loop/build-stage.md`](build-stage.md#building) (BUILD-12, BUILD-13).

## Starting a verifier

Once your checks pass and you believe the work is done (TEST-3):

1. Record Build's evidence in `plan.md`, as "Accepting the built change" in [`docs/loop/build-stage.md`](build-stage.md#accepting-the-built-change) says.
2. Start a verifier in a fresh context: a subagent, a separate session, or a separate run, whichever the harness allows. Do not ask the owner first.
3. Give it the text of [`docs/loop/verifier.md`](verifier.md) and the change's directory, and nothing else (TEST-42). Give it no part of your conversation or reasoning and no list of checks (TEST-4, TEST-41).

## Rounds

- **Implementation findings.** Fix what the report lists, run your checks again, and start a new verifier on the fixed work. Never continue an earlier verifier; each round has a fresh one (TEST-16, LOOP-20).
- **A fixed problem comes back.** Keep track in the chat of what each verifier reported and what you fixed. When a fresh verifier reports a problem you already fixed, more rounds will not help. Stop and tell the owner what was reported and what you fixed. Do not start another verifier or ask for acceptance (TEST-18).
- **Contract and scope findings.** When a verifier reports that a clause or a scenario is wrong, or that the problem, the outcome, or the scope must change, do not fix it. Stop and return it to Design or Plan, as [Where findings go](AGENTS.md#where-findings-go) says (TEST-19).

## Nothing open

When a verifier reports nothing open, record its report in `plan.md` under "Evidence", and ask the owner to accept the built change as [`docs/loop/build-stage.md`](build-stage.md#accepting-the-built-change) says (TEST-22). Checks the verifier could not run stay in its report as unverified. They are not open findings and do not hold back the request.

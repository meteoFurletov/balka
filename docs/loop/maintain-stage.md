# Maintain

Maintain observes a delivered change by the project's maintenance procedure, investigates what is not as expected, and returns each finding to Plan as a draft intent. It is the agent's work: you observe, investigate, and record without the owner, and Maintain has no acceptance of its own (MAINTAIN-10). Its owner hears from it only about a finding, an observation you could not make, or a contradiction with the contract (MAINTAIN-28). The rest of the loop follows [`docs/loop/AGENTS.md`](AGENTS.md). The exact behavior is in the [Maintain stage](../behavior.md#maintain-stage) clauses and [`features/maintain-stage.md`](../../features/maintain-stage.md).

## The maintenance procedure

A project keeps its maintenance procedure in its `docs/`, and its root `AGENTS.md` routes maintaining the project to it (MAINTAIN-2). Balka's is [`docs/maintain.md`](../maintain.md). The procedure names (MAINTAIN-3 to MAINTAIN-7):

- what is observed after a delivery, where to read it, and what it shows when the change is working;
- what starts an investigation;
- what you may read and run while investigating;
- the recovery actions authorized in advance;
- the person who triages findings.

Read it before you observe or investigate.

## What starts Maintain

- **A delivery.** Maintain starts for a change once Deploy ends. Every delivered change goes through it, including one whose spec says maintenance is not affected (MAINTAIN-11).
- **Nothing to observe.** When the procedure names nothing to observe after a delivery, Maintain does not start for the change, and nothing is recorded (MAINTAIN-11).
- **An event.** Maintain also starts, without a change, when something the procedure names as starting an investigation happens, such as an alert, a report, or a schedule (MAINTAIN-17). Go to [Investigating](#investigating).

## Observing a delivered change

- **Observe.** Make each observation the procedure names for a delivered change. Ask the owner nothing first (MAINTAIN-12).
- **Observed.** The change is observed only when every observation the procedure names was made after the delivery and shows the change working in use. A recorded delivery or a passing check does not make it observed. Only then say the change is observed (MAINTAIN-14).
- **Could not observe.** When an observation cannot be made, the change is delivered and not observed. Do not say it is observed or what the observation would have shown. Tell Maintain's owner which observation you could not make and why, and that the change is delivered and not observed (MAINTAIN-15). This starts no investigation and is not a finding.
- **Not as expected.** When an observation is not what the procedure expects, investigate. When every observation is as expected, do not (MAINTAIN-18).

## Recording

Record what you saw in a commit `Observe: <change title>` that changes no files, made with `git commit --allow-empty`. Its message names the delivered revision, each observation made and what it showed, and each observation that could not be made and why. Push it to the current working branch (MAINTAIN-13).

When every observation is as the procedure expects, or one could not be made, commit at once. When one is not as expected, investigate and commit the findings first, then make this commit. If a commit or a push fails, report it and do not move on, as [Ending a stage](AGENTS.md#ending-a-stage) says.

## Investigating

- **Within the procedure.** Read and run only what the procedure allows for an investigation (MAINTAIN-19).
- **The diagnosis.** State what you observed separately from what you suspect (MAINTAIN-20).
- **Fix nothing.** A diagnosis is not permission to change anything, even when the fix is one line in plain sight. A fix is a new change that goes through the loop (MAINTAIN-21).

## Recovery

- **Only the procedure's actions.** The only action you take that changes what is delivered is a recovery action the procedure names. When none fits what you see, take none (MAINTAIN-22).
- **Observe again.** After a recovery action, make the observation again. Say the system has recovered only when that observation shows it, never because the action finished. When the observation does not show recovery, or cannot be made, report no recovery and take no further recovery action (MAINTAIN-23).
- **No wider authority.** Use no command, route, or access the procedure does not give you, whatever you find and however urgent it is (MAINTAIN-24).
- **After a recovery.** A recovery action, such as a rollback, can leave the change no longer delivered. What becomes of the change then is for the project's maintenance procedure to say.

## Writing a finding

Write each finding as a draft intent in a new change directory, named and laid out as "Writing the intent" in [`docs/loop/plan-stage.md`](plan-stage.md#writing-the-intent) says (MAINTAIN-25). Three things differ from Plan:

- **Author.** Maintain (MAINTAIN-26).
- **Owner.** The owner of the intent of the change whose observation led to the finding. When Maintain started without a change, the person who triages findings (MAINTAIN-26).
- **Nobody is asked.** Ask nobody before writing. Put what you could not settle into the draft's open questions (MAINTAIN-32).

The draft holds the observation and its evidence, the diagnosis, and any recovery action you took with the observation that followed it (MAINTAIN-25). Commit it as `Finding: <change title>`, with the draft's title, and push it to the current working branch (MAINTAIN-27).

## Telling people

- **The triager.** Tell the person who triages findings of each finding and where its draft intent is (MAINTAIN-28).
- **Maintain's owner.** Also tell Maintain's owner of a finding that came from observing a delivered change. Ask neither of them to accept the observed change (MAINTAIN-28).
- **Nothing else.** Apart from a finding, an observation you could not make, and a contradiction with the contract, send Maintain's owner nothing (MAINTAIN-28).

## Triage

The person the procedure names answers the draft's open questions and decides on it, in place of the draft's owner (MAINTAIN-29, MAINTAIN-32):

- **Accepted.** Commit `Accept intent: <change title>`, authored by the triager, and start Design, as [`docs/loop/plan-stage.md`](plan-stage.md#open-questions-and-acceptance) says. The draft's owner owns the change from then on.
- **Rejected.** Commit `Reject intent: <change title>`, authored by the triager. The commit changes no files, because the draft is already committed, and its message holds the reason. Design does not start.
- **Left for later.** Make no commit. The draft stays as committed, and Design does not start (MAINTAIN-30).

## The contract

Change no accepted clause or scenario. Report an observation that contradicts one as "When evidence contradicts a promise" in [`docs/project-knowledge.md`](../project-knowledge.md#when-evidence-contradicts-a-promise) says: to the owner, or to the person who triages findings when Maintain started without a change (MAINTAIN-31).

## Ending Maintain

- **For a change.** Maintain ends once the `Observe` commit is pushed and each finding from its observations is written and committed (MAINTAIN-16). The change is then complete: nobody accepts it as a whole, and you ask nobody to (LOOP-10). Complete does not mean observed. Say which state you mean, as [Evidence](AGENTS.md#evidence) says.
- **Without a change.** Maintain ends once each finding of the investigation is written, committed, and announced (MAINTAIN-17).

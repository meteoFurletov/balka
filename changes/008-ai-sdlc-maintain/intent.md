# Intent: AI SDLC Maintain — observe, diagnose, and feed findings back into the loop

Author: Nikita Furletov. Owner: Nikita Furletov. Date: 2026-12-14.

## Problem

Balka's [AI SDLC loop](../002-ai-sdlc-loop/intent.md) ends with Maintain, and says only that Maintain watches the change in use and turns what is observed into a new intent. The one case it describes is a change that does not affect maintenance, which Maintain records in an acceptance commit that changes no files. Nothing says what the agent observes, what starts it, what it may do about what it sees, or how a finding returns to Plan. An agent can take a diagnosis as permission to change the system, and can take a recorded delivery or a passing check as evidence that the change works in use.

The loop also has the owner accept Maintain for every change, and then accept the change as a whole. Nobody wants to confirm for each change that nothing happened; the owner needs to hear from Maintain only when it finds something.

Balka's own maintenance procedure is not written in its `docs/`.

The rule for this stage in the playbook, [`docs/ai-native-sdlc-playbook.md`](../../docs/ai-native-sdlc-playbook.md#maintain), is that something other than a person starts the agent, the agent diagnoses and acts only through routes approved in advance, and what it finds re-enters the loop as an intent that people triage.

## Proposed outcome

Balka provides guidance for Maintain that follows that rule. The agent observes the delivered change by the project's written procedure, diagnoses what it sees, and returns each finding to Plan as a draft intent.

- **The procedure.** Each project keeps its maintenance procedure in its `docs/`: what is observed and where to read it, what starts an investigation, what the agent may read and run while investigating, the recovery actions authorized in advance, and who triages findings. Balka writes its own: nothing of Balka's runs, so it names nothing to observe after a delivery and Maintain has nothing to do for a change to Balka, and an investigation starts when a person or an agent reports that Balka's guidance failed in use.
- **Without the owner.** Maintain is the agent's work and has no acceptance of its own. It starts when [Deploy](../007-ai-sdlc-deploy/intent.md) ends, or when something the procedure names happens, such as an alert, a report, or a schedule. The owner hears from it only when it has a finding or could not make an observation. Nobody accepts the change as a whole either: the change is complete when Maintain ends.
- **After a delivery.** The agent makes the observations the procedure names for a delivered change and records what it saw in Git. The change is observed only when a fresh observation shows it working in use. A recorded delivery, a passing check, or an observation the agent could not make does not establish that. Maintain then ends for that change, and the change is complete without a further acceptance.
- **Diagnosis.** When an observation is not what the procedure expects, the agent investigates with the access the procedure gives it, and keeps what it observed apart from what it suspects. A diagnosis is not permission to change anything: a fix is a new change that goes through the loop.
- **Recovery.** The only action the agent takes on its own is a recovery the procedure authorizes in advance, such as the delivery procedure's rollback. Recovery is established by a fresh observation, not by the action having run. What becomes of a change after a recovery is for the project to decide.
- **Findings.** The agent writes each finding as a draft intent in a new change directory, as [Plan](../003-ai-sdlc-plan/intent.md) says, with the observation and its evidence. The draft names as its owner the owner of the change whose observation led to it. The person the procedure names triages it: they accept it, leave it for later, or reject it with the reason.

## Affected users and systems

Owners, who hear from Maintain only when it has a finding; the people a project names to triage findings; agents observing delivered changes; and the people who use what is delivered. Balka's loop guidance gains a Maintain document and loses Maintain's acceptance and the acceptance of the change as a whole, and its `docs/` gain Balka's own maintenance procedure. The projects that adopt Balka write theirs.

## Constraints

Keep the guidance independent of the app, model, and harness, and of the monitoring, alerting, and ticketing tools: the project supplies its procedure and its signals. Balka says what starts Maintain; running an agent on that trigger with no person present is the project's setup, and belongs with [agents in CI/CD](../todo.md#other-work). The agent does not widen its own authority, whatever it finds and however urgent it is. Balka has no controls, so these limits are instructions until [controls](../todo.md#agent-development) enforce them. Maintain does not change the accepted clauses or scenarios; an observation that contradicts one goes to the owner.

The rest of the playbook's Maintain stage is separate work: [detection and response tiers](../todo.md#other-work), [recurring scans](../todo.md#other-work), and [incident response](../todo.md#other-work). Adding a regression task after an incident belongs to [continuous evals in CI](../todo.md#other-work), and looking back on how a change went belongs to the [reflection step](../todo.md#other-work).

## Open questions

None.

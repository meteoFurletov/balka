# Spec: AI SDLC Maintain — observe, diagnose, and feed findings back into the loop

Author: Nikita Furletov. Date: 2026-12-14.

The problem and outcome are in [intent.md](intent.md). Maintain becomes the agent's work: it observes each delivered change by the project's maintenance procedure, records what it saw in Git, investigates what is not as expected, acts only by a recovery action the procedure authorizes in advance, and writes each finding as a draft intent for the person the procedure names to triage. Maintain loses its acceptance, and nobody accepts the change as a whole: it is complete when its last stage ends. Balka gets its own maintenance procedure, under which Maintain has nothing to do for a change to Balka. Detection and response tiers, recurring scans, incident response, agents started with no person present, and controls stay out, as the intent's constraints say.

## Vocabulary

In [`docs/product.md`](../../docs/product.md):

- **Maintenance procedure**, **observation**, **investigation**, **recovery action**, **finding** (in Maintain), **triage**, and **complete** are new.
- **Owner** changes: the intent's owner no longer accepts the change as a whole.
- **Stage** changes: Maintain, like Deploy, is the agent's work and has no acceptance.
- **Evidence** changes: a change is observed when an observation made after the delivery, as the maintenance procedure says, shows it working in use. It said "when it is seen working in use", which a recorded delivery or an earlier reading could be taken to satisfy.

## Clauses

All are in [`docs/behavior.md`](../../docs/behavior.md).

### Added

[Maintain stage](../../docs/behavior.md#maintain-stage), a new feature:

- MAINTAIN-1: the route from root `AGENTS.md` to `docs/loop/maintain-stage.md`.
- MAINTAIN-2 to MAINTAIN-7: the maintenance procedure, where it lives, and what it names.
- MAINTAIN-8 and MAINTAIN-9: Balka's own procedure.
- MAINTAIN-10 and MAINTAIN-11: Maintain is the agent's work, has no acceptance, and takes every delivered change, unless the procedure names nothing to observe.
- MAINTAIN-12 to MAINTAIN-16: the observations after a delivery, their record, when a change is observed, and the end of the stage.
- MAINTAIN-17 to MAINTAIN-21: what else starts Maintain, the investigation, and the diagnosis.
- MAINTAIN-22 to MAINTAIN-24: recovery and the limits on the agent's authority.
- MAINTAIN-25 to MAINTAIN-30: the finding as a draft intent, who hears of it, and triage.
- MAINTAIN-31: Maintain and the accepted contract.
- MAINTAIN-32: the agent asks nobody before writing a draft intent.

No `MAINTAIN` ID was used before.

### Changed

- [LOOP-2](../../docs/behavior.md#loop): `docs/loop/AGENTS.md` links to the document of each stage. The rule for a stage without a document goes, because every stage has one once this change is built.
- LOOP-7: Maintain, like Deploy, ends without an acceptance, as MAINTAIN-16 says. LOOP-5 stays as it is, because no stage follows Maintain.
- LOOP-10: a change is complete once its last stage has ended, and nobody accepts it as a whole. It said the intent's owner accepts the change as a whole; the owner decided on 2026-12-14 that this should be automatic.
- LOOP-12: the `maintain` and `change` steps are removed, because neither has an acceptance commit. Maintain's record is MAINTAIN-13's `Observe` commit.
- [DEPLOY-15](../../docs/behavior.md#deploy-stage): the agent starts Maintain after Deploy only when MAINTAIN-11 gives Maintain something to do. It said the agent always starts Maintain.

### Retired

- LOOP-27, "When a change does not affect maintenance, Maintain records that, and its owner accepts it. Deploy delivers every change, as DEPLOY-6 says." The intent removes Maintain's acceptance, and a change that leaves the procedure as it is now goes through Maintain like any other (MAINTAIN-11). Its second sentence only pointed to DEPLOY-6, which stays.

### Relied on, unchanged

LOOP-5, LOOP-6 (Maintain still has an owner, who hears of findings), LOOP-13, LOOP-14, LOOP-21, LOOP-25, LOOP-26, PLAN-3, PLAN-6 to PLAN-12, PLAN-16 to PLAN-19, DEPLOY-15, DEPLOY-17, and KEEP-8.

## Scenarios

Balka has no scenario runner: **these scenarios have not been run**. They are Markdown checklists, walked through by hand.

### Added

[`features/maintain-stage.md`](../../features/maintain-stage.md), a new file with 21 scenarios covering every Maintain clause.

### Changed

- In [`features/deploy-stage.md`](../../features/deploy-stage.md), "Agent ends Deploy and starts Maintain" gains a Given, that the project's maintenance procedure names something to observe, because DEPLOY-15 now starts Maintain only then. Its promise is unchanged.
- In [`features/project-knowledge.md`](../../features/project-knowledge.md), "Fresh agent tells an accepted intent from built guidance" uses intent 009 and its layout check as its example instead of Maintain and intent 008, because its Given, that `docs/` describes no Maintain guidance, stops holding once this change is built. Its promise is unchanged.

### Retired

- In [`features/loop.md`](../../features/loop.md), "Maintain records a change that does not affect maintenance", with LOOP-27. "Agent observes a change that leaves the procedure as it is" in `features/maintain-stage.md` covers what replaces it.
- In `features/loop.md`, "Intent's owner accepts the whole change", because LOOP-10 no longer has anyone accept it. "Agent ends Maintain with nothing found" and "Agent finishes a change to Balka at its delivery" in `features/maintain-stage.md` cover the new LOOP-10.

### Kept behavior

In `features/deploy-stage.md`: "Agent's delivery fails" (Maintain does not start, DEPLOY-17). In `features/plan-stage.md`: "Agent writes a new intent", "Owner rejects an intent", and "Owner accepts an intent that promotes a todo item", which a finding's draft intent and its triage rely on. In `features/knowledge-through-a-change.md`: the scenario for KEEP-8, which MAINTAIN-31 relies on. In `features/loop.md`: "Agent plans the changes to delivery and maintenance" (LOOP-26).

No scenario covers LOOP-2, LOOP-14 (a failed commit or push, which a failed push of an `Observe` or `Finding` commit relies on), LOOP-25, or PLAN-12. They were uncovered before this change.

### What the scenarios freeze

- The paths `docs/loop/maintain-stage.md` and, for Balka, `docs/maintain.md`.
- That the agent observes and records without asking the owner, and that there is no `Accept maintain` commit.
- The records: a commit `Observe: <change title>` that changes no files, and a commit `Finding: <change title>` that holds the draft intent.
- That nobody is asked to accept the change as a whole, and there is no `Accept change` commit.
- That a change to Balka is complete at its `Deliver` commit, delivered and not observed, with no Maintain chat and no `Observe` commit.
- That the owner hears of an observation the agent could not make.
- That the agent neither fixes what it diagnoses nor acts outside the procedure, and that it reports a recovery only after a new observation.
- That a draft intent from Maintain names Maintain as its author and the triggering change's owner as its owner, that the triager decides on it, and that a draft left for later gets no commit.

They do not freeze the wording of the guidance, the layout of a maintenance procedure, how an alert or a schedule starts an agent, how the agent reaches the triager, or the layout of a diagnosis beyond keeping observed and suspected apart.

## Design

What Build plans against. All of it is guidance in Markdown.

- **`docs/loop/maintain-stage.md` (new).** Maintain for the agent: what a project's maintenance procedure names (MAINTAIN-2 to MAINTAIN-7); after a delivery, make the observations and the `Observe` commit with `git commit --allow-empty`, after which the change is complete (MAINTAIN-10 to MAINTAIN-16, LOOP-10); what else starts Maintain (MAINTAIN-17); investigating and diagnosing (MAINTAIN-18 to MAINTAIN-21); recovery and its limits (MAINTAIN-22 to MAINTAIN-24); writing, committing, and announcing a finding, and triage (MAINTAIN-25 to MAINTAIN-30); and the contract (MAINTAIN-31). It also says that a recovery action can leave a change no longer delivered, and that what becomes of the change then is for the project's maintenance procedure to say.
- **`docs/maintain.md` (new).** Balka's maintenance procedure (MAINTAIN-8, MAINTAIN-9). Nothing to observe after a delivery, so Maintain has nothing to do for a change to Balka: the change is complete at its `Deliver` commit, delivered and not observed. An investigation starts when a person or an agent reports that Balka's guidance failed in use. The agent may read the repository and its Git history, and runs nothing else. No recovery action: reverting a change to Balka would change accepted clauses, which Maintain does not do (MAINTAIN-31). Nikita Furletov triages findings.
- **`docs/loop/AGENTS.md`.** The Maintain line says what the stage produces and links to `docs/loop/maintain-stage.md`; the paragraph about stages without a document goes. "Owners and acceptance" says Maintain has no acceptance and replaces "Accepting the change" with when a change is complete. The commit steps drop `maintain` and `change` and name the `Observe` commit. "Starting the next stage" says Deploy starts Maintain only when the procedure names something to observe. "Delivery and maintenance" drops the acceptance of an unaffected change and says Maintain takes every delivered change.
- **`docs/loop/plan-stage.md`.** Says that a finding from Maintain arrives as a draft intent already written, and that triage accepts, leaves, or rejects it.
- **Root `AGENTS.md`.** A route for maintaining: `docs/loop/maintain-stage.md`, then `docs/maintain.md`. The rule that each stage's owner accepts it names Maintain with Deploy as the agent's work.
- **`docs/product.md`, "Current scope".** Lists Maintain's guidance and Balka's maintenance procedure, and drops the sentences about stages without guidance.
- **`docs/loop/deploy-stage.md`.** "Ending Deploy" follows the new DEPLOY-15 and links to Maintain's guidance for what makes a change observed.
- **`docs/deploy.md`.** Says a change to Balka is complete once its delivery is recorded.
- **`README.md`.** Links `docs/maintain.md` if Build finds it belongs on the front page.

## Delivery and maintenance

Delivery is not affected. The change defines how Balka is maintained: it writes the procedure down in `docs/maintain.md`, under which Maintain does nothing for a change to Balka, and it ends the `Accept maintain` and `Accept change` commits. A change to Balka is complete when its delivery is recorded.

## Out of scope

- [Detection and response tiers](../todo.md#other-work), [recurring scans](../todo.md#other-work), and [incident response](../todo.md#other-work).
- Starting an agent on a trigger with no person present, in [agents in CI/CD](../todo.md#other-work).
- [Controls](../todo.md#agent-development) that enforce the limits on the agent. Until they exist they are instructions.
- A regression task after an incident, in [continuous evals in CI](../todo.md#other-work), and the [reflection step](../todo.md#other-work).
- What becomes of a change after a recovery action, such as a rollback: the project decides, and the guidance says so.
- An investigation that finds nothing to change, a second observation of a change that was not observed, and a finding the triager leaves for later and never returns to. Nobody has met these cases.

## Verification

- Walk through every scenario in `features/maintain-stage.md` and the changed ones in `features/loop.md` and `features/project-knowledge.md` by hand. Record the expectations checked and those left unchecked; none have been run.
- Check that every clause ID in a `Covers` line exists in `docs/behavior.md`, that each added or changed clause is covered, and that nothing in `docs/`, `features/`, or root `AGENTS.md` still refers to LOOP-27 an `Accept maintain` commit, or an `Accept change` commit.
- Run `git diff --check`, and check that relative links in the changed Markdown resolve.
- Follow the route from root `AGENTS.md` to `docs/loop/maintain-stage.md` and `docs/maintain.md`, as an agent starting Maintain would.
- This change is the first to follow the new clauses: it is complete at its `Deliver` commit, with no Maintain chat, no `Observe` commit, and no acceptance of the change.

## Fresh-eyes check

An agent with no prior context compared the intent with the diff of `docs/product.md`, `docs/behavior.md`, and `features/`. The design now addresses these findings:

- **Plan clauses overridden silently.** MAINTAIN-26 and the new MAINTAIN-32 name the clauses they replace for a draft from Maintain: PLAN-9, PLAN-10, and PLAN-4.
- **The rejection commit.** MAINTAIN-29 says it changes no files, because the `Finding` commit already holds the draft.
- **"On its own".** MAINTAIN-22 said a recovery action is the only action the agent takes on its own, which its commits and drafts contradict. It now says the only action that changes what is delivered.
- **A recovery that does not recover.** MAINTAIN-23 says the agent reports no recovery and acts no further, with a scenario.
- **No change, no owner.** MAINTAIN-31 sends a contradiction to the triager when Maintain started without a change.
- **No investigation without cause.** MAINTAIN-18 says so.
- **LOOP-5.** Left unchanged: no stage follows Maintain.
- **After the owner's answers.** A second agent with no prior context read the design as revised. Fixed from its report: Maintain started without a change now has an end (MAINTAIN-17); MAINTAIN-28 allows the report MAINTAIN-31 requires; MAINTAIN-23 forbids only a further recovery action; the triager answers a draft's open questions (MAINTAIN-32); and the Deploy scenario states the Given that DEPLOY-15 now depends on.
- **Scenario shape.** Covers lines and Thens now match what the expectations check; an expectation that put a suspected fix into the intent, against PLAN-12, is gone; the fixture's error rate is counted since the delivery, not over the last hour.

Not changed, for the owner to judge:

- **Additions beyond the intent's words.** The `Observe` and `Finding` commits (MAINTAIN-13, MAINTAIN-27); "what it shows when the change is working" in the procedure (MAINTAIN-3); the diagnosis and recovery in the draft (MAINTAIN-25); who is told of a finding (MAINTAIN-28); the reason in the rejection commit and no commit for "later" (MAINTAIN-29, MAINTAIN-30); Balka's access and absence of recovery (MAINTAIN-9); and the open questions below.
- **An observation that could not be made.** It leaves the change not observed, and Maintain's owner is told (MAINTAIN-15). It starts no investigation and is not a finding.
- **Cases nobody has met.** An investigation that finds nothing to change, an event the procedure does not name, and which recovery action "fits": the procedure is not required to say when each applies.
- **Compound clauses.** MAINTAIN-8, MAINTAIN-11, MAINTAIN-13, MAINTAIN-26, and MAINTAIN-29 each hold more than one sentence of requirement, as DEPLOY-5 and DEPLOY-14 do.
- **No clause after a recovery.** The intent leaves what becomes of a recovered change to the project, and no clause says so: the guidance will. LOOP-10 calls such a change complete like any other.
- **Thin coverage.** No scenario shows the observation after a recovery action failing to be made (MAINTAIN-23), or a contradiction reported to the triager (MAINTAIN-31). Dana owns every stage in the scenarios, so none separates Maintain's owner from the intent's owner in MAINTAIN-28. Only an alert and a report start Maintain in a scenario, never a schedule. LOOP-2 changes and has no scenario.

## Open questions

The owner answered these in chat on 2026-12-14:

1. **Accepting the change as a whole.** Nobody does: it should be automatic. A change is complete when its last stage ends (LOOP-10), and the agent asks nobody to accept it. The intent is revised to say so.
2. **Maintain for Balka.** There is nothing for Maintain to do: no chat and no `Observe` commit for a change to Balka (MAINTAIN-11).
3. **The records.** `Observe: <change title>`, a commit that changes no files (MAINTAIN-13), and `Finding: <change title>`, the commit that holds a draft intent (MAINTAIN-27).
4. **Owner of a draft intent.** The owner of the intent whose change led to the finding (MAINTAIN-26).
5. **Balka's procedure.** No recovery action, the agent reads only the repository and its Git history, and Balka's owner triages findings (MAINTAIN-9).
6. **After a rollback.** This belongs to the project that uses Balka. Balka's guidance mentions that the case can arise and adds no rule.

Decided by the agent while applying those answers, and confirmed by the owner when accepting the design on 2026-12-14:

- A draft intent names Maintain as its author (MAINTAIN-26), and the triager as its owner when Maintain started without a change.
- The triager, not the draft's owner, answers the draft's open questions and accepts, leaves, or rejects it; the draft's owner owns the change from then on (MAINTAIN-29, MAINTAIN-32).
- Maintain's owner is told of an observation the agent could not make (MAINTAIN-15), since no request for acceptance now carries that news.

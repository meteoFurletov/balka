# Plan: AI SDLC Maintain — observe, diagnose, and feed findings back into the loop

Author: Nikita Furletov. Date: 2026-12-14.

Implements the "Design" section of [spec.md](spec.md) for [intent.md](intent.md). Design already changed `docs/behavior.md`, `features/`, and the concepts in `docs/product.md`. Build writes the guidance, `docs/loop/maintain-stage.md`, and Balka's maintenance procedure, `docs/maintain.md`, and brings the existing loop guidance in line with the contract. It does not edit clauses or scenarios.

## What the work proves

- **Clauses:** every clause in the [Maintain stage](../../docs/behavior.md#maintain-stage) feature (MAINTAIN-1 to MAINTAIN-32), the changed LOOP-2, LOOP-7, LOOP-10, LOOP-12, and DEPLOY-15, and the retirement of LOOP-27, in [`docs/behavior.md`](../../docs/behavior.md).
- **New scenarios:** all 21 in [`features/maintain-stage.md`](../../features/maintain-stage.md).
- **Changed scenarios:** "Agent ends Deploy and starts Maintain" in [`features/deploy-stage.md`](../../features/deploy-stage.md), and "Fresh agent tells an accepted intent from built guidance" in [`features/project-knowledge.md`](../../features/project-knowledge.md).
- **Retired scenarios:** "Maintain records a change that does not affect maintenance" and "Intent's owner accepts the whole change", already removed from [`features/loop.md`](../../features/loop.md) by Design. The work proves that no guidance still describes them.

Balka has no scenario runner, so the scenarios are walked through by hand and none are run.

## Files that change

- `docs/loop/maintain-stage.md` (new). Maintain, addressed to the agent. It opens by saying that Maintain is the agent's work, has no acceptance, and tells its owner only of a finding, an observation it could not make, or a contradiction with the contract (MAINTAIN-10, MAINTAIN-28), and links to `docs/loop/AGENTS.md`, the Maintain stage clauses, and `features/maintain-stage.md`. Its parts:
  - **The maintenance procedure** (MAINTAIN-2 to MAINTAIN-7). The project keeps it in its `docs/`, and its root `AGENTS.md` routes maintaining the project to it. It names what is observed after a delivery, where to read it, and what it shows when the change is working; what starts an investigation; what the agent may read and run while investigating; the recovery actions authorized in advance; and who triages findings. Read it before observing or investigating. Balka's is `docs/maintain.md`.
  - **What starts Maintain** (MAINTAIN-11, MAINTAIN-17). For a change, the end of Deploy, including a change whose spec says maintenance is not affected. When the procedure names nothing to observe after a delivery, Maintain does not start for the change and nothing is recorded. Without a change, an event the procedure names as starting an investigation, such as an alert, a report, or a schedule.
  - **Observing a delivered change** (MAINTAIN-12 to MAINTAIN-15). Make each observation the procedure names, asking the owner nothing first. The change is observed only when every one was made after the delivery and shows it working; a recorded delivery or a passing check does not make it observed. When an observation cannot be made, the change is delivered and not observed: do not say what the observation would have shown, and tell Maintain's owner which observation could not be made and why. That starts no investigation and is not a finding.
  - **Recording** (MAINTAIN-13). A commit `Observe: <change title>` that changes no files, made with `git commit --allow-empty`, pushed to the current working branch. Its message names the delivered revision, each observation made and what it showed, and each observation that could not be made and why. When every observation is as the procedure expects, commit at once. When one is not, investigate and write the findings first, then make this commit. A failed commit or push follows [Ending a stage](../../docs/loop/AGENTS.md#ending-a-stage).
  - **Investigating** (MAINTAIN-18 to MAINTAIN-21). Investigate when an observation is not what the procedure expects, or when Maintain started from an event; not otherwise. Read and run only what the procedure allows. The diagnosis lists what was observed separately from what is suspected. A diagnosis is not permission to change anything: fix nothing, even a one-line fault in plain sight. A fix is a new change that goes through the loop.
  - **Recovery** (MAINTAIN-22 to MAINTAIN-24). The only action that changes what is delivered is a recovery action the procedure names. When none fits, take none. After a recovery action, make the observation again: say the system recovered only when that observation shows it. When it does not, or cannot be made, report no recovery and take no further recovery action. Use no command, route, or access the procedure does not give, however urgent the fault. A recovery action, such as a rollback, can leave the change no longer delivered; what becomes of the change then is for the project's maintenance procedure to say, and Balka adds no rule.
  - **Writing a finding** (MAINTAIN-25 to MAINTAIN-27, MAINTAIN-32). Each finding is a draft intent in a new change directory, named and laid out as [`docs/loop/plan-stage.md`](../../docs/loop/plan-stage.md#writing-the-intent) says. Three things differ from Plan: the author is Maintain; the owner is the owner of the intent of the change whose observation led to the finding, or the person who triages findings when Maintain started without a change; and the agent asks nobody before writing, putting what it could not settle into the open questions. The draft holds the observation and its evidence, the diagnosis, and any recovery action with the observation that followed it. Commit it as `Finding: <draft's title>` and push.
  - **Telling people** (MAINTAIN-15, MAINTAIN-28, MAINTAIN-31). Tell the person who triages findings of each finding and where its draft is. Also tell Maintain's owner when the finding came from observing a delivered change. Ask neither to accept the observed change. Otherwise Maintain sends its owner nothing.
  - **Triage** (MAINTAIN-29, MAINTAIN-30, MAINTAIN-32). The person the procedure names answers the draft's open questions and decides. Accepted: `Accept intent: <draft's title>`, authored by the triager, and Design starts with the draft's owner as the change's owner, as `docs/loop/plan-stage.md` says. Rejected: `Reject intent: <draft's title>`, authored by the triager, changing no files, with the reason in its message. Left for later: no commit, the draft stays as committed, and Design does not start.
  - **The contract** (MAINTAIN-31). Change no clause or scenario. Report an observation that contradicts one as "When evidence contradicts a promise" in [`docs/project-knowledge.md`](../../docs/project-knowledge.md#when-evidence-contradicts-a-promise) says: to the owner, or to the person who triages findings when Maintain started without a change.
  - **Ending Maintain** (MAINTAIN-16, MAINTAIN-17, LOOP-10). For a change, Maintain ends once the `Observe` commit is pushed and each finding from its observations is written and committed. The change is then complete: nobody accepts it, and the agent asks nobody to. Complete does not mean observed; say which state you mean, as [Evidence](../../docs/loop/AGENTS.md#evidence) says. Started without a change, Maintain ends once each finding is written, committed, and announced.
- `docs/maintain.md` (new). Balka's maintenance procedure (MAINTAIN-8, MAINTAIN-9), short, in the shape of `docs/deploy.md`:
  - **After a delivery.** Nothing to observe: nothing of Balka's runs. Maintain does not start for a change to Balka, and the change is complete at its `Deliver` commit, delivered and not observed.
  - **What starts an investigation.** A person or an agent reports that Balka's guidance failed in use. The agent that receives the report follows `docs/loop/maintain-stage.md`.
  - **While investigating.** Read the repository and its Git history. Run nothing else.
  - **Recovery actions.** None. Reverting a change to Balka would change accepted clauses, which Maintain does not do.
  - **Triage.** Nikita Furletov, Balka's owner.
- `docs/loop/AGENTS.md`:
  - **Stages.** Maintain's line becomes: Maintain observes the delivered change by the project's maintenance procedure, records what it saw, and writes each finding as a draft intent, as `docs/loop/maintain-stage.md` describes (LOOP-2, LOOP-4). The sentence on moving to the next stage is unchanged (LOOP-5). The paragraph that lists the stages with documents and says Maintain has none is removed whole, including its sentence about the `ai-sdlc-<stage>` intents: every stage has a document, and `docs/project-knowledge.md` already says records are not current behavior.
  - **Owners and acceptance.** "Accepting a stage" excepts Deploy and Maintain (LOOP-7). The Deploy bullet is joined by one for Maintain: it is the agent's work, has no acceptance, ends as `docs/loop/maintain-stage.md` says, and its owner hears from it only as that document says. "Accepting the change" is replaced by "A complete change": a change is complete once Maintain has ended for it, or once Deploy has ended when the maintenance procedure names nothing to observe; nobody accepts the change as a whole, and the agent asks nobody to (LOOP-10).
  - **Ending a stage.** The commit steps drop `maintain` and `change`, and say that Deploy and Maintain have no acceptance commit: Deploy records each delivery in a `Deliver` commit and Maintain its observations in an `Observe` commit, each linked to its stage document (LOOP-12).
  - **Starting the next stage.** After Deploy, start Maintain only when the project's maintenance procedure names something to observe after a delivery; otherwise start nothing. The owner is still told nothing about a delivery that worked (DEPLOY-15, MAINTAIN-11).
  - **Where findings go.** One added line: a finding from Maintain goes to Plan as a draft intent, as `docs/loop/maintain-stage.md` says.
  - **Delivery and maintenance.** The last bullet becomes: Maintain takes every delivered change, including one that leaves the maintenance procedure as it is (MAINTAIN-11). The acceptance of an unaffected change goes (LOOP-27 retired).
- `docs/loop/plan-stage.md`. A short section, "A finding from Maintain": the finding arrives as a draft intent already written and committed by Maintain, with Maintain as its author; the person the maintenance procedure names answers its open questions and accepts it, leaves it for later, or rejects it with the reason, in place of the owner; the draft's owner owns the change once it is accepted. It links to `docs/loop/maintain-stage.md` for the detail and does not repeat it.
- `docs/loop/deploy-stage.md`, "Ending Deploy": start Maintain in a new chat only when the maintenance procedure names something to observe after a delivery; when it names nothing, Deploy is the change's last stage and the change is complete (DEPLOY-15, LOOP-10). The closing paragraph links to `docs/loop/maintain-stage.md` for what makes a change observed.
- `docs/deploy.md`. The sentence "Until the whole loop is built, a change is delivered when its accepted commits are on that branch" loses its opening condition, which stops being true with this change, and gains: a change to Balka is complete once its delivery is recorded, because `docs/maintain.md` names nothing to observe.
- Root `AGENTS.md`. In "Where to start", a new route after "Delivering a change": observing a delivered change, or investigating a report or an observation, goes to `docs/loop/maintain-stage.md`, then Balka's maintenance procedure in `docs/maintain.md` (MAINTAIN-1, MAINTAIN-2). In "Every task", the acceptance bullet says "Deploy and Maintain are the agent's work and are not accepted".
- `docs/product.md`, "Current scope": bullets for Maintain's guidance in `docs/loop/maintain-stage.md` and Balka's maintenance procedure in `docs/maintain.md`. The paragraph after the list, about which stages have guidance and what to follow until a stage has a document, is removed whole, for the same reason as in `docs/loop/AGENTS.md`.
- `README.md`: one line in the list linking `docs/maintain.md`, "how Balka is maintained", next to the line for `docs/deploy.md`.
- `balka/008-ai-sdlc-maintain/plan.md`: departures, evidence, and the verifier's last report, recorded during Build.

## Affected documents

The documents listed above. Checked and not affected:

- `docs/behavior.md` and `features/`: the contract, already changed by Design.
- `docs/product.md`, "Concepts": already changed by Design.
- `docs/loop/build-stage.md`, `docs/loop/test-stage.md`, and `docs/loop/verifier.md`: they do not mention Maintain or the acceptance of the change as a whole.
- `docs/loop/design-stage.md`: the spec still states whether the change affects maintenance (LOOP-25, unchanged).
- `docs/project-knowledge.md`: "When evidence contradicts a promise" is what MAINTAIN-31 relies on, unchanged. `docs/piecemeal-growth.md`: nothing this change makes untrue.
- `balka/todo.md`: the items the intent's constraints link to stay. No entry covers this work.
- `docs/ai-native-sdlc-playbook.md`: Anthropic's text, not Balka's.

## Delivery and maintenance

Delivery is not affected: the accepted commits are pushed to `1.0` as `docs/deploy.md` says, and only that document's sentence on when a change is delivered and complete is reworded. This change defines Balka's maintenance: it writes the procedure in `docs/maintain.md`, under which Maintain does nothing for a change to Balka, and it ends the `Accept maintain` and `Accept change` commits.

## Order of work

1. Write `docs/maintain.md`.
2. Write `docs/loop/maintain-stage.md`.
3. Update `docs/loop/AGENTS.md`, `docs/loop/plan-stage.md`, `docs/loop/deploy-stage.md`, `docs/deploy.md`, root `AGENTS.md`, `docs/product.md`, and `README.md`.
4. Run Build's checks under "Verification", fix what fails, and record the results and any departures here.
5. Start a verifier in a fresh context with the text of `docs/loop/verifier.md` and `balka/008-ai-sdlc-maintain`, as `docs/loop/test-stage.md` says. Fix its implementation findings and start fresh verifiers until one reports nothing open. Record the last report under "Evidence".
6. Ask the owner to accept the built change. On acceptance, commit everything together as `Accept build: AI SDLC Maintain — observe, diagnose, and feed findings back into the loop`, push to `1.0`, and start Deploy in a new chat. That Deploy is the first to follow the new guidance: the change is complete at its `Deliver` commit, with no Maintain chat, no `Observe` commit, and no acceptance of the change.

## Verification

Nothing here is executed by a runner.

- Walk through all 21 scenarios in `features/maintain-stage.md` and the two changed scenarios by hand against the new guidance. Record each expectation as checked or unchecked.
- Coverage, with `grep`: every clause ID in a `Covers` line of `features/maintain-stage.md` exists in `docs/behavior.md`; each of MAINTAIN-1 to MAINTAIN-32 and the changed LOOP-7, LOOP-10, LOOP-12, and DEPLOY-15 is in a `Covers` line. LOOP-2 has no scenario, as the spec says.
- `grep -rn "LOOP-27\|Accept maintain\|Accept change" AGENTS.md README.md docs features`, leaving out the playbook: the only matches are the two expectations in `features/maintain-stage.md` that say no such commit is made.
- A search of root `AGENTS.md`, `README.md`, and `docs/` for statements that Maintain is accepted, has no document, or that someone accepts the change as a whole: none remains.
- `git diff --check`.
- Every relative link in the changed and new Markdown files resolves, including its anchor.
- Follow the route from root `AGENTS.md` to `docs/loop/maintain-stage.md` and `docs/maintain.md`, as an agent starting Maintain would.
- In a scratch repository: `git commit --allow-empty -m "Observe: <title>"` makes a commit that changes no files and pushes.

## Risks and rollback

- **The guidance contradicts itself.** `docs/loop/AGENTS.md` states the general rules for acceptance and handoff, and Maintain joins Deploy as the exception. Each exception is stated where the general rule is, with the detail only in `docs/loop/maintain-stage.md`.
- **Plan's rules and Maintain's differ for a draft intent.** The author, the owner, who is asked, and who decides differ from `docs/loop/plan-stage.md`. The differences are stated once, in `docs/loop/maintain-stage.md`, and `docs/loop/plan-stage.md` points there.
- **The limits are instructions.** Nothing enforces the limits on investigation, recovery, and authority until controls exist, as the intent says.
- **Nobody is asked at the end.** A change to Balka now completes silently at its `Deliver` commit. That is the accepted outcome; a fault found later comes back as a report under `docs/maintain.md`.
- **Rollback.** The change is Markdown. Revert the `Accept build` commit and push to `1.0`, as `docs/deploy.md` says.

## Alternatives considered

- **A script for the `Observe` commit.** `docs/project-knowledge.md` asks for a script where agents repeat a procedure. Not taken: the spec's design is guidance in Markdown only, and the record is one Git command, as for `Deliver`.
- **Putting Balka's procedure in `docs/loop/maintain-stage.md`.** Not taken: the stage guidance applies to any project, and MAINTAIN-8 names `docs/maintain.md`.
- **Keeping the sentence about the `ai-sdlc-<stage>` intents** in `docs/product.md` and `docs/loop/AGENTS.md`. Not taken: with every stage built, it marks no gap, and the rule that a record is not current behavior has its home in `docs/project-knowledge.md`.
- **Leaving `README.md` as it is.** Not taken: it already lists `docs/deploy.md`, and the maintenance procedure is its counterpart. The spec leaves this to Build.
- **Repeating the triage rules in `docs/loop/plan-stage.md`.** Not taken: one home, in `docs/loop/maintain-stage.md`.

## Open questions

None.

## Departures

## Evidence

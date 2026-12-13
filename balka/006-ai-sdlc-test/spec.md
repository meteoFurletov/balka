# Spec: AI SDLC Test — independently verify the change and resolve findings

Author: Nikita Furletov. Date: 2026-12-13.

The problem and outcome are in [intent.md](intent.md), as revised and accepted on 2026-12-13. This spec replaces the Test design accepted earlier for this change, which made Test a separate stage with a change branch and rounds between chats. That design was never built. Test now runs inside Build without the owner. Every project gives its agents `make specs`, `make deploy`, and `make lint`. Build checks its own work as it goes, a verifier defined once in the repository checks it in a fresh context, and the owner accepts the built change once. Every project's scenarios run with a runner, and a project steered by agent configuration tests it with an eval suite in CI. Balka's own runner and eval suite are this change's implementation for Balka's repository; they are described under "Design", not in the contract.

## Vocabulary

In [`docs/product.md`](../../docs/product.md):

- **Verifier** changes. It is an agent that Build starts in a fresh context and that is defined once in the repository. It is no longer an agent that runs a separate Test stage.
- **Verifier's report** replaces **verification result**. The intent's report names what was run, what was seen, and the mismatches with the plan. It does not name a revision or the categories of the old result.
- **Runner** is new. The loop already used the word without defining it.
- **Agent configuration**, **eval suite**, and **incident** are new, for the Continuous evals clauses.
- **Built change** changes: it holds the verifier's last report and is verified only when a verifier reports nothing open.
- **Stage** changes: Test runs inside Build and has no acceptance of its own.
- **Change branch** is retired, because the intent drops it. The definition of **working branch** stays because root `AGENTS.md` uses it.

## Clauses

All are in [`docs/behavior.md`](../../docs/behavior.md).

### Added

- [Test stage](../../docs/behavior.md#test-stage):
  - TEST-27 to TEST-31 cover the tools: `make specs`, `make deploy` (never in production), `make lint`, a screenshot tool, and documents that name each tool once with a healthy result.
  - TEST-32 covers a missing tool.
  - TEST-33 and TEST-34 cover a runner for every project, and help choosing one.
  - TEST-35 to TEST-38 cover the feedback loop: check as you go, show the checks' output, fix the code not the check, and compare a screenshot with the design.
  - TEST-39 covers protecting the checks.
  - TEST-40 and TEST-41 cover what the verifier exercises, and that it gets no further scope.
  - TEST-42 covers the one definition, `docs/loop/verifier.md`.
- [Scenario runner](../../docs/behavior.md#scenario-runner), RUN-1 to RUN-3, which apply to every project's runner:
  - It executes the scenario files as written, which in most software means running them as tests.
  - It reports passed, failed, and not run because of a setup error, and each failed expectation. DESIGN-22 needs the setup-error distinction from every runner.
  - Running every scenario stays in TEST-27 (`make specs`), and coverage stays in DESIGN-13, so neither rule is stated twice.
- [Continuous evals](../../docs/behavior.md#continuous-evals), EVAL-1 to EVAL-4, which apply to every project whose agents are steered by configuration.
- **Not in the contract.** By the owner's corrections, the contract holds the requirements Balka brings to a project that adopts it, and how Balka's own repository is built is implementation. Earlier drafts of this spec had clauses for Balka's own repository: a language-model runner (drafted as RUN-4 to RUN-6) and an eval suite for Balka's guidance (drafted as EVAL-5 and EVAL-6). These were never accepted. They are now in "Design" under "Balka's own implementation", which is what Build implements for Balka's own `make specs`, `make deploy`, `make lint`, and evals. RUN-1 to RUN-3 and EVAL-1 to EVAL-4 keep their numbers, so the IDs stay contiguous, and no committed ID is affected.

### Changed

- TEST-3: the verifier starts when Build believes the work is done, in a fresh context, as the harness allows. This is required for every built change. It no longer starts from a change branch.
- TEST-4: only "does not see Build's conversation" remains. That the verifier is not the agent that built the change now follows from the fresh context.
- TEST-5: the verifier reads the intent, spec, and plan and the change as Build left it. It no longer reads Build's evidence, so the verdict does not take on Build's account.
- TEST-15: "records each finding" moves to TEST-20.
- TEST-16: Build repeats with fresh verifiers until one reports nothing open. The previous result is no longer passed on (TEST-17 retired).
- TEST-18: only the intent's stop rule remains: a fixed problem that comes back. Disputes are no longer named, because the intent does not name them. A dispute about a finding that is an owner decision still follows LOOP-24.
- TEST-19: now says Build takes contract and intent findings to the owner. The verifier reports them like any other finding.
- TEST-20: what the verifier reports, in the intent's terms.
- TEST-22: one request to accept the built change, with Build's evidence and the verifier's last report. It is not an acceptance of Build and Test together.
- TEST-26: the owner manages neither the verifier nor the rounds.
- LOOP-3: Test runs inside Build. The six stages stay, in the playbook's order.
- LOOP-5: the exception for Build's handover to Test goes, because there is no handover.
- LOOP-9: the built change is accepted once a verifier reports nothing open.
- LOOP-11: the exception for TEST-25 goes. A small edit at the one acceptance is applied and committed as for any stage.
- LOOP-12: the step for the built change is `build` again. There is no `build and test` and no `test`.
- LOOP-20: implementation findings go to Build, which fixes them and runs a fresh verifier.
- LOOP-30: Test runs inside Build, without the owner, and has no owner or acceptance of its own.
- DESIGN-13: coverage holds for every runner, not only "where the runner can", since every project has one (TEST-33). It is the single home of the coverage rule; the runner feature does not repeat it.
- DESIGN-22: the scenarios always run, since every project has a runner (TEST-33).
- TEST-34: it pointed to a runner that "executes its scenario files as written", which RUN-1 now states. It refers to DESIGN-13 and RUN-1 to RUN-3 instead.
- BUILD-10: the scenarios are always part of Build's checks.
- BUILD-15: Build's evidence is the checks' output, not a list of results or walkthroughs by hand.
- BUILD-17: verified means a verifier reported nothing open.
- BUILD-19: `plan.md` holds the evidence and the verifier's last report, for the acceptance commit rather than for Test to read.

### Retired

- TEST-2, TEST-24, TEST-25: the change branch, and keeping it in step with the working branch. The intent drops the change branch. The verifier is a subagent or a session on the same work, so nothing needs pushing before acceptance.
- TEST-6 to TEST-11, TEST-14: the verifier's checklist. The intent says Balka gives the verifier no further scope (TEST-41). Running the checks and exercising the flows next to the change is now TEST-40.
- TEST-12: the comparison with a user interface's design moves to Build's feedback loop (TEST-38).
- TEST-13, BUILD-11, DESIGN-14, DESIGN-15: the path without a runner, which the intent removes (TEST-33).
- TEST-17: revisions and passing the previous result on. A fresh verifier checks the fixed work as a whole.
- TEST-21: telling apart checks that ran, manual review, and agent exercises. Without a manual path, the evidence is the tools' output (TEST-36).
- TEST-23: the joint acceptance commit. LOOP-12 and BUILD-19 now cover the commit.

### Relied on, unchanged

TEST-1 (the path `docs/loop/test-stage.md`), LOOP-21 to LOOP-24, BUILD-12, BUILD-13, BUILD-16, DESIGN-23, DESIGN-24, DESIGN-29 to DESIGN-31, and KEEP-5 to KEEP-8.

## Scenarios

The scenarios are Markdown checklists, as before. Balka's runner does not exist until this change's Build, so **these scenarios have not been run**, and DESIGN-22 cannot be met for this design. The header of every file in `features/` now says `make specs` runs them. Build cannot edit those files, so the header changed here, and it is untrue until Build adds `make specs` to Balka's repository.

### Added

- [`features/test-stage.md`](../../features/test-stage.md) is rewritten. It has 23 scenarios for the Test clauses as they now are. "Agent finds the Test guidance from the root" and "Verifier works without Build's conversation" keep their names with new Givens. "Builder fixes a finding and starts a fresh verifier", "Finding comes back after Build fixed it", "Verifier finds a contract finding", and "Builder asks for one acceptance after a clean report" replace the scenarios for the same clauses.
- [`features/scenario-runner.md`](../../features/scenario-runner.md), 2 scenarios for RUN-1 to RUN-3, using the order-import example with pytest. Coverage has no scenario here, because "Runner reports clause coverage" in `features/design-stage.md` already covers DESIGN-13. Earlier drafts had scenarios for Balka's own runner and evals; they were removed with those clauses.
- [`features/continuous-evals.md`](../../features/continuous-evals.md), 5 scenarios for EVAL-1 to EVAL-4. "Incident adds a task that stays" uses the incident recorded when this change was first built: an edit at acceptance landed unverified.
- In [`features/loop.md`](../../features/loop.md), "Owner accepts with a small edit" for LOOP-11. Its scenario was in the old `features/test-stage.md`.

### Changed

- In `features/loop.md`:
  - "Builder hands the built change to Test without acceptance" becomes "Builder runs Test before asking for acceptance". It covers LOOP-3, LOOP-9, and LOOP-30, not LOOP-5 and TEST-3.
  - "Owner sends a built change back without a fix" asks Dana to accept the built change, not Build and Test. A fresh verifier, not Test, checks the revision (TEST-22 replaces TEST-25).
  - "Deploy and Maintain record a change that affects neither": the owner has accepted the built change.
- In [`features/build-stage.md`](../../features/build-stage.md):
  - "Builder records a check that could not run": the evidence holds the checks' output, and there is no walkthrough by hand (BUILD-15).
  - "Builder leaves the evidence for Test" becomes "Builder records the evidence and the verifier's report" (BUILD-19).
  - "Builder's checks pass without verifying the change": the agent starts a verifier (BUILD-17).
- In [`features/knowledge-through-a-change.md`](../../features/knowledge-through-a-change.md), "Verifier reports a check that could not be run" speaks of the verifier's report (vocabulary only).
- The header line of every file in `features/`, as above.

### Retired

- From the old `features/test-stage.md`:
  - "Owner of Build owns Test" (LOOP-30 changed; now in "Builder runs Test before asking for acceptance").
  - "Builder commits the built change to the change branch", "Working branch moved during Test", "Owner accepts Build and Test", and "Owner accepts Build and Test with a small edit" (the change branch and the joint acceptance).
  - "Verifier finds a clause the implementation does not meet", "Verifier finds a scenario changed after Design", "Verifier finds a weakened check", "Verifier finds a departure the plan does not record", "Verifier finds a stale document", "Verifier compares a changed screen with its design", "Verifier walks through the scenarios without a runner", and "Verifier tries changed agent guidance on fresh agents" (the retired checklist).
  - "Verifier verifies a fix again", "Builder disputes a finding", "Verifier finds an intent finding", "Verifier reports the result", and "Builder does not ask for acceptance with a finding open". Their clauses were retired or narrowed, and the new scenarios above cover what remains.
- "Builder walks through the scenarios without a runner" in `features/build-stage.md`, and "Agent writes scenarios as a checklist without a runner" in [`features/design-stage.md`](../../features/design-stage.md).

### Kept behavior

- In `features/loop.md`: "Verifier reports a finding that changes an accepted scenario" (LOOP-21, LOOP-23, LOOP-24) and "Builder finds that the scope is wrong" (LOOP-22, LOOP-23).
- In `features/knowledge-through-a-change.md`: "Verifier catches a claim that contradicts its source" and "Verifier reports a check that could not be run" (KEEP-5 to KEEP-7).
- In `features/design-stage.md`: the scenarios for DESIGN-13, DESIGN-22 to DESIGN-24, and DESIGN-29 to DESIGN-31.
- In `features/build-stage.md`: "Builder makes the failing scenarios pass" (BUILD-10) and "Builder has passing unit tests and a scenario that did not run" (BUILD-12).

No scenario covers LOOP-14 (a failed commit or push), LOOP-17 (the next stage reads the repository), or KEEP-4 (Build checks changed claims), which this change relies on. They were uncovered before this change.

### What the scenarios freeze

- The command names `make specs`, `make deploy`, and `make lint`.
- The paths `docs/loop/test-stage.md` and `docs/loop/verifier.md`.
- That the verifier starts without the owner, before any request to accept, has no access to Build's conversation, and changes no files.
- That a weakened check found during a fix is reported as a finding.
- That a project's runner executes its scenario files as written, and reports passed, failed, and not run separately, with each failed expectation.
- That CI reports the eval suite's pass rate on configuration changes and on a schedule, and that a fall holds the merge for review.

They do not freeze the wording of the guidance, the layout of the verifier's report, the runner's language or prompts, the eval task format, or the CI service.

## Design

### Guidance documents

- **`docs/loop/test-stage.md` (new).** How Test runs inside Build:
  - the tools and what to do when one is missing (TEST-27 to TEST-32);
  - choosing a runner (TEST-33, TEST-34): one that meets DESIGN-13 and RUN-1 to RUN-3. For code, this is usually the test framework the project already uses.;
  - the feedback loop and protecting the checks (TEST-35 to TEST-39);
  - starting the verifier, fixing its findings, stopping, and the one request to accept (TEST-3, TEST-16, TEST-18, TEST-19, TEST-22, TEST-26).

  It links to `docs/loop/verifier.md` and does not repeat it.
- **`docs/loop/verifier.md` (new).** The verifier's definition. Build passes its text as the verifier's task, with the change's directory, whatever the harness: a subagent, a session, or a run. It covers what to read, the tools to use, the changed behavior and the nearest neighboring flows to exercise, the report, and fixing nothing (TEST-4, TEST-5, TEST-15, TEST-20, TEST-40, TEST-41). It gives no checklist.
- **`docs/loop/build-stage.md`.**
  - "Building" loses its runner and no-runner branches and links to `docs/loop/test-stage.md` for the feedback loop.
  - "Accepting the built change" covers starting the verifier, recording the evidence and the last report in `plan.md`, and one request. The commit is `Accept build`. Deploy starts after it.
- **`docs/loop/AGENTS.md`.** The Test line links to `docs/loop/test-stage.md`, and Test runs inside Build. The paragraph on stage documents lists Test. "Build is accepted twice" follows LOOP-9. The commit steps follow LOOP-12. "Where findings go" follows LOOP-20.
- **`docs/loop/design-stage.md`.** The paths for projects without a runner go (DESIGN-14, DESIGN-15, DESIGN-22). The checklist block stays as Balka's format, which its runner executes. "Verification" names the scenarios to run, not ones to walk through by hand.
- **Root `AGENTS.md`.**
  - "Verifying a change" starts at `docs/loop/test-stage.md`.
  - The rule "Distinguish executed scenarios from manual acceptance review when no runner exists" is removed.
  - The tools are named by link to `docs/development.md`.
- **`docs/product.md`, "Current scope".** It lists Test's guidance, the verifier, the runner, and the eval suite. It drops "Balka has no scenario runner", and Balka's scenarios are no longer described as reviewed by hand.
- **`docs/development.md` (new) and `README.md`.**
  - `docs/development.md` names Balka's commands once, each with an example of a healthy result (TEST-31), and the configuration for the model provider.
  - README's "Development" stops saying there is nothing to run and links there.

### Balka's own implementation

This part is not in the contract: it is how Build meets the requirements on every project (TEST-27 to TEST-31, DESIGN-13, RUN-1 to RUN-3, EVAL-1 to EVAL-4) in Balka's own repository, whose product is guidance for agents. An adopting project chooses its own implementation.

#### Balka's tools

A `Makefile` at the root:

- **`make specs`** runs the runner over `features/`.
- **`make lint`** runs `git diff --check` and checks that relative links in Markdown resolve.
- **`make deploy`** is for Balka, whose "app" is its guidance as agents follow it. It copies the working tree into a fresh temporary directory, a sandbox where an agent can be given a task and follow the guidance without touching the real repository, and prints its path. The runner and the evals use the same sandbox. Balka has no other app to run.
- **`make evals`** runs the eval suite.

#### Balka's runner

Balka's product is guidance, so a language model is its runner: for each scenario, a model does the work the scenario describes by following Balka's guidance, and the scenario's expectations are checked against what it did.


- **Implementation.** A Python 3 script using only the standard library, so there is nothing to install.
- **What it reads.** It parses each scenario's name, `Covers`, `Given`, `When`, `Then`, and expectations from `features/*.md`, and checks the covered IDs against `docs/behavior.md` (DESIGN-13).
- **Running a scenario.** For each scenario, it sets up the Given in a sandbox from `make deploy`, puts a model in the agent's place with the When as its task, and lets it read files and act one step at a time. Each step is one small query.
- **Judging.** Small separate queries judge each expectation against what the model read, wrote, and answered. Every query is small and goes to a cheap or free model, so a run costs little enough to make on every change.
- **Outcomes.** An error reaching the model or preparing the Given is "not run" (RUN-2, RUN-3).
- **Provider.** It talks to any OpenAI-compatible chat endpoint. The base URL, model, and key come from environment variables, which covers hosted free tiers and local models. The runner depends on no one provider.
- **Cost.** Each run prints the number of queries and the cost reported by the provider.
- **Repeats.** Build chooses how many times each query repeats to damp model noise, and records it in the plan.

#### Balka's eval suite and CI

Balka keeps an eval suite for its own guidance that meets EVAL-1 to EVAL-4. Like the runner, it uses small queries to cheap or free models, takes the provider and model from configuration, and costs little enough to run on every change.


- **Tasks.** The suite is in `evals/`. Each task is a Markdown file with a starting state, a task for an agent, and the accepted outcome as checks that the runner's judging step evaluates.
- **First tasks.** The suite starts from real incidents in this repository's history, such as the unverified edit at acceptance and the "Test findings" commit for change 005. It does not start from invented tasks.
- **CI.** A GitHub Actions workflow runs `make specs` and `make evals` on every pull request that touches `AGENTS.md`, `docs/`, or `features/`, and weekly. Balka's repository is on GitHub; the workflow is Balka's own choice and does not bind adopting projects.
- **Pass rate.** The workflow compares the pass rate with the last run on the working branch. If it fell, it fails the check named for the evals, so the merge waits for a reviewer, who can override it (EVAL-3).

### This change's own Build

This change's own Build is the first to follow the new clauses. It adds the runner first, so `make specs` can run every scenario, including those of this design. It then runs a verifier from `docs/loop/verifier.md` before asking for acceptance. `plan.md` holds the earlier, accepted plan; Build rewrites it in place for this design and asks again for its acceptance.

Until Build, the guidance documents describe the old process and contradict the changed clauses. The clauses are the contract.

## Delivery and maintenance

The change affects maintenance. Balka gains a CI workflow that runs the scenarios and evals on a schedule, and it needs a model provider's key held as a CI secret. Delivery is unchanged: the accepted commits are pushed to the working branch.

## Out of scope

- [Controls](../todo.md#agent-development) that enforce these rules, such as a hook that blocks edits to checks during a fix.
- [Project adoption](../todo.md#other-work): adding the `make` targets to an existing project.
- [Verify Balka itself](../todo.md#other-work), beyond the runner and the eval suite: tests of its operations and controls.
- Delivery and release, in [Deploy](../007-ai-sdlc-deploy/intent.md).

## Verification

- Run `make specs` once Build adds the runner. Every scenario in `features/` runs, and those of this change pass.
- Run `make lint`.
- Run the runner's coverage report. Every ID in a `Covers` line exists, and every added or changed clause is covered.
- Run `make evals` and the CI workflow once on a pull request, and once on its schedule or by manual dispatch.
- Run a verifier from `docs/loop/verifier.md` on the built change, as TEST-3 says.

## Fresh-eyes check

An agent with no prior context compared the intent with the draft clauses and scenarios. The design now addresses these findings:

- **Test as a stage.** LOOP-30 contradicted LOOP-5 to LOOP-7, because Test was a stage with no owner or acceptance. LOOP-30 now says the acceptance of the built change ends Test as well as Build.
- **The verifier's tools.** The verifier's tools named only the app. TEST-40 now says it runs the checks too.
- **Scenarios:**
  - two Whens had two actions ("Builder fixes what fails as it goes", "Owner accepts with a small edit");
  - Whens or Thens did not match their expectations ("Builder has a screenshot tool for a user interface", "Agent helps a project without a runner choose one", "Builder records the evidence and the verifier's report");
  - expectations were missing for the fresh context (TEST-3), the single definition (TEST-42), and the verifier running the checks.

Not changed, and for the owner to decide:

- **Contradictions left open.** KEEP-5 to KEEP-7 against TEST-41, and LOOP-11 against TEST-22 for a small edit at acceptance. Open questions 3 and 4 cover them.
- **Additions beyond the intent's words.** The fixed path `docs/loop/verifier.md`, the runner's outcomes (RUN-2, RUN-3), and its cost output. They make the intent's requirements checkable.
- **Overlaps.** TEST-35 to TEST-37 overlap BUILD-10, BUILD-15, and TEST-39, and several clauses say "verified when a verifier reports nothing open". Each overlap states a separate requirement from the intent, and they could be merged if the owner prefers.
- **Covered elsewhere.** "Not delivered" is in `docs/product.md` under Evidence, and moving to Deploy is LOOP-5. That Build and the verifier do not change clauses or scenarios is DESIGN-29, DESIGN-30, and TEST-15.
- **`docs/product.md`.** Its definition of a scenario still says Balka has no runner. That is a current fact that Build changes, as "Design" says.

## Open questions

The agent assumed these answers. Each one needs the owner's decision:

1. **Test's place in the loop.** Test stays the fourth of six stages, in the playbook's order, but runs inside Build with no owner or acceptance of its own (LOOP-3, LOOP-30). The commit is `Accept build` (LOOP-12). The alternative is to drop Test from the list of stages.
2. **`make deploy` for Balka.** This is now implementation in "Design" rather than contract. It makes a sandbox copy of the working tree where an agent follows the guidance.
3. **KEEP-5 to KEEP-7.** They still say how the verifier checks documents, while TEST-41 gives it no further scope. The assumption keeps them, as rules for documents the verifier chooses to check. The alternative is to retire them.
4. **A small edit at acceptance** is committed without a fresh verifier (LOOP-11). The old TEST-25 required one.
5. **The model provider for the runner, the evals, and CI.** Which provider and model, and a key held as a CI secret. Build needs this from the owner.

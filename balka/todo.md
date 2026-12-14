# Todo

Work to return to and develop into future intents. These entries do not define accepted scope or implementation decisions. The [capability review](capability-review.md) explains the gaps behind these entries.

Prioritize the core loop stages first, then project knowledge, reusable guidance, controls, and parallel work, in that order, followed by other supporting work.

## Agent development

- [ ] **Reusable guidance:** make applicable policies available when the task needs them.
- [ ] **Controls:** enforce mandatory boundaries through mechanisms stronger than instructions, independently of the harness.
- [ ] **Parallel work:** isolate independent changes and give helpers clearly scoped tasks.

## Other work

- [ ] **Intent authorship:** check existing intents against the authorship rule in [`docs/loop/plan-stage.md`](../docs/loop/plan-stage.md), and add the owner to each. Credit the developer, not the drafting agent, and ask in chat when the developer or the owner is unclear.
- [ ] **Operations:** provide a common way to read and update change artifacts and decisions independently of the harness. The loop guidance itself is in the [loop intent](002-ai-sdlc-loop/intent.md).
- [ ] **Project adoption:** integrate Balka's entry instructions and standard folder structure into existing projects. Reuse maintained documentation, preserve change identifiers, and update affected links. Make repeated setup safe and report conflicting edits before partial writes.
- [ ] **Change state and continuation:** define how an agent identifies a change, its owner, accepted artifacts, stage, evidence, and outstanding work so another agent can continue without the previous conversation. Cover rejected, parked, and split work without conflicting status records. Rejection applies to the whole idea: the intent's owner can reject the intent at any stage, for example when it proves false or outdated. Define what happens to the work already accepted or built when an intent is rejected after Plan.
- [ ] **Change sizing and splitting:** keep changes focused on a capability; split work that spans capabilities into linked intents while preserving the parent and its decisions.
- [ ] **Callable operations:** expose Balka's scripts and commands as an API that agents can call from code they write, as in Cloudflare's Code Mode, instead of one tool call at a time. Keep the API independent of the harness.
- [ ] **Verification tools:** every project gives its agents `make specs`, which runs all the scenarios, `make deploy`, which runs the app on the agent's machine or in a sandbox so the agent can use it, and `make lint` for the code and the documents, plus a browser or screenshot tool for a user interface. Its documents name each with an example of a healthy result, and the agent says what it could not check when a tool is missing.
- [ ] **Scenario runner:** every project runs its scenarios with a runner that executes the scenario files as written, with no path for a project without one. In most software the runner runs the scenarios as tests. Balka's own runner has a language model do the work each scenario describes and checks the expectations against it, using cheap models and any provider.
- [ ] **Continuous evals in CI:** a project whose agents are steered by configuration, such as `AGENTS.md`, guidance, skills, or hooks, keeps a suite of real tasks with their accepted outcomes. CI runs it on every change to that configuration and on a schedule, a change that lowers the pass rate is reviewed before it merges, and each incident adds a task. Start Balka's suite from the unverified edit at acceptance in 006's first Build and the departure 005 did not record in its plan.
- [ ] **Review in Deploy:** an agent in a fresh context reviews each change against the project's written review policy: correctness, security, and agreement with the spec, the plan, and the design principles. It ranks its findings by severity, and the agent that built the change addresses them. A mistake found a second time is corrected in the project's guidance. A person approves; the agent that built the change cannot approve it.
- [ ] **Agents in CI/CD:** a project runs agents non-interactively in its pipeline, starting with read-only work such as diagnosing a failed build. What they write goes through the project's review. Their jobs run isolated, with short-lived scoped credentials and no standing access to production, and deploy, status, and rollback are operations scoped to one target.
- [ ] **Detection and response tiers:** a project watches its signals with a versioned, tested script against a rolling baseline, with no model in the detection. Versioned configuration sets what each level of breach allows: log, diagnose read-only, or act through review or a recovery authorized in advance. An agent cannot raise its own tier.
- [ ] **Recurring scans:** a project scans its repositories for security findings on a schedule, with a named reviewer. Each finding is validated and carries a confidence, each dismissal keeps its reason, and coverage is dated from the last run. Findings go through the loop like any other change.
- [ ] **Incident response:** an agent takes up an incident where it is reported and keeps the request, the diagnosis, the human authorization, and the actions together. It confirms recovery against fresh observations and writes the lessons to a versioned file that later investigations read.
- [ ] **Reflection step:** after the change is accepted, the owner and the agent look back on how the change went, record the lessons in the repository's guidance, and the owner accepts it as `Accept reflection: <change title>`. Add the step to the loop and its commit steps. The first one is change 006's reflection (`66a9a3c`).
- [ ] **Process feedback:** capture recurring friction and corrections, then let the owner route them to project guidance, a Balka change, or a reasoned rejection.
- [ ] **Work visibility:** show changes, their stages, blockers, and next actions from authoritative state without maintaining a second status record.
- [ ] **Verify Balka itself:** test its operations and controls, and exercise representative tasks with agents. Distinguish deterministic tests, manual review, and observed agent behavior; include blocked transitions and continued work across agents.

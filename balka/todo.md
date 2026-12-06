# Todo

Work to return to and develop into future intents. These entries do not define accepted scope or implementation decisions. The [capability review](capability-review.md) explains the gaps behind these entries.

## Agent development

- [ ] **Reusable guidance:** make applicable policies available when the task needs them.
- [ ] **Controls:** enforce mandatory boundaries through mechanisms stronger than instructions, independently of the harness.
- [ ] **Parallel work:** isolate independent changes and give helpers clearly scoped tasks.

## Other work

- [ ] **Intent authorship:** check existing intents and the Plan guidance against the authorship rule in [AGENTS.md](../AGENTS.md). Credit the developer, not the drafting agent; ask the owner if the developer is unclear.
- [ ] **Process guidance and operations:** define the loop and its stages in `docs/` from the accepted stage intents, add templates agents can discover and use, and provide a common way to read and update change artifacts and decisions independently of the harness.
- [ ] **Project adoption:** integrate Balka's entry instructions and standard folder structure into existing projects. Reuse maintained documentation, preserve change identifiers, and update affected links. Make repeated setup safe and report conflicting edits before partial writes.
- [ ] **Change state and continuation:** define how an agent identifies a change, its owner, accepted artifacts, stage, evidence, and outstanding work so another agent can continue without the previous conversation. Cover rejected, parked, and split work without conflicting status records.
- [ ] **Change sizing and splitting:** keep changes focused on a capability; split work that spans capabilities into linked intents while preserving the parent and its decisions.
- [ ] **Callable operations:** expose Balka's scripts and commands as an API that agents can call from code they write, as in Cloudflare's Code Mode, instead of one tool call at a time. Keep the API independent of the harness.
- [ ] **Requirement references:** requirements stay in each change's `spec.md`, and scenario tags such as `@R1` name them, so tags from different changes collide. Make the references specific, for example by naming the change in the tag, rather than collecting the requirements into one contract file. This changes accepted feature files and the Design contract.
- [ ] **Verification setup:** discover and validate the project's build, test, lint, and scenario commands, their expected results, and unavailable checks before Build relies on them. Keep one authoritative home for these commands.
- [ ] **Process feedback:** capture recurring friction and corrections, then let the owner route them to project guidance, a Balka change, or a reasoned rejection.
- [ ] **Work visibility:** show changes, their stages, blockers, and next actions from authoritative state without maintaining a second status record.
- [ ] **Verify Balka itself:** test its operations and controls, and exercise representative tasks with agents. Distinguish deterministic tests, manual review, and observed agent behavior; include blocked transitions and continued work across agents.
- [ ] **Continuous evals in CI:** define regression evaluations using representative agent tasks and expected outcomes. Run them on changes to agent guidance and controls and on a schedule, retain results for comparison, and review regressions before merging. Add incident-derived regression cases. Keep the evaluation contract independent of the app, model, or harness.

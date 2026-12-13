# Intent: AI SDLC Deploy — deliver the verified change and stop at the release gate

Author: Nikita Furletov. Owner: Nikita Furletov. Date: 2026-12-13.

## Problem

Balka's [AI SDLC loop](../002-ai-sdlc-loop/intent.md) puts Deploy after the built change is accepted, and says only that Deploy delivers the change by the project's procedure. The one case it describes is a change that leaves that procedure as it is, which Deploy records in an acceptance commit that changes no files. Nothing says how the agent delivers a change: which revision, to which target, on whose authorization, how it knows the delivery worked, or what it does when it did not. An agent can take the acceptance of the built change or a passing check as permission to release, and can report a change as delivered with no evidence that the revision reached its target.

The loop also has the owner accept Deploy for every change. Nobody wants to watch each delivery and then confirm that it went well; that is work for the agent. The owner needs to hear about a delivery only when it did not happen.

Balka's own delivery procedure is not written in its `docs/`; each change repeats it in its spec and its Deploy commit.

The rule for this stage in the playbook, [`docs/ai-native-sdlc-playbook.md`](../../docs/ai-native-sdlc-playbook.md#deploy), is that the agent does everything up to the production gate and nothing past it.

## Proposed outcome

Balka provides guidance for Deploy that follows that rule. The agent delivers the verified change by the project's written procedure, watches the delivery itself, and stops where a person must authorize the release.

- **The procedure.** Each project keeps its delivery procedure in its `docs/`: the targets, the command that delivers to each, the check that shows a delivery worked, how to roll back, and which targets need a release authorization and who gives it. Balka writes its own: until the whole loop is built, pushing the accepted commits to `1.0` is the delivery.
- **Without the owner.** Deploy is the agent's work. It starts once the built change is accepted. The agent delivers, watches the delivery to its end, and records the result. Deploy has no acceptance of its own.
- **The revision.** Deploy delivers the revision that [Build](../005-ai-sdlc-build/intent.md) ended with: the one the last verifier reported nothing open on and the owner accepted. A revision changed after that goes back to Build before it is delivered.
- **Every change.** A change that leaves the procedure as it is still goes through Deploy and is delivered by it.
- **Up to the gate.** The agent delivers on its own to the targets the procedure leaves open to it. For a target that needs a release authorization, it prepares the release, stops, and asks the person the procedure names. The authorization is an explicit decision for one revision and one target. An accepted intent, plan, or built change, a verifier's report, or a passing check is not a release authorization.
- **Delivered.** After delivering, the agent runs the procedure's check. When the check shows the revision at its target, the agent records the revision, the target, and the check's output in Git, and the change passes to [Maintain](../008-ai-sdlc-maintain/intent.md). A delivered change is not yet observed working in use.
- **Not delivered.** When a delivery fails or the agent cannot check it, the agent rolls back as the procedure says and notifies the owner of what happened. It does not report the change as delivered, try another route, or use wider access, and the change does not pass to Maintain.

## Affected users and systems

Owners, who hear from Deploy only when a change is not delivered; the people a project names to authorize releases; agents delivering changes; and the people who use what is delivered. Balka's loop guidance gains a Deploy document and loses Deploy's acceptance, and its `docs/` gain Balka's own delivery procedure. The projects that adopt Balka write theirs.

## Constraints

Keep the guidance independent of the app, model, and harness, and of the CI platform and deployment tooling: the project supplies its procedure and its commands. The agent does not widen its own authority, whatever the delivery needs. Balka has no controls, so the gate is an instruction until [controls](../todo.md#agent-development) enforce it.

The rest of the playbook's Deploy stage is separate work: [review in Deploy](../todo.md#other-work) and [agents in CI/CD](../todo.md#other-work). Watching the delivered change in use belongs to Maintain.

## Open questions

None.

# Balka

Balka is a development process for AI agents that works the same whatever app, model, or harness runs them. It gives a project one route into its knowledge, rules for carrying a change from an idea to accepted and verified work, and records of what was proposed and decided. Its loop follows Anthropic's [AI-native SDLC playbook](https://claude.com/resources/articles/the-ai-native-sdlc-playbook).

Project owners use Balka to decide what to build and to accept each step. Contributors and agents use it to carry changes through the loop and to keep the project's knowledge current. Balka's first project is its own repository.

## Concepts

- An **owner** is the person who accepts a stage of a change; an intent's owner may also reject it. The intent names its owner, the person who requested the change; its author writes it. The intent's owner accepts the intent. Each stage has one owner: the intent's owner, unless they name someone else.
- A **change** is one piece of work moving through the loop. It has its own numbered directory under [`balka/`](../balka/).
- An **intent** (`intent.md`) states the problem, the proposed outcome, the affected users and systems, the constraints, and the open questions, in the owner's terms.
- A **spec** (`spec.md`) links a change's intent to the clauses and scenarios the change adds, changes, or retires, says why existing behavior changes, and holds the design that Build plans against.
- The **behavior contract**, [`docs/behavior.md`](behavior.md), holds the project's accepted requirements as clauses grouped by feature. Its clauses and the scenarios are the precise behavior the project promises.
- A **clause** is one requirement in the behavior contract. Its ID, such as `LOOP-3`, stays the same when its text changes and is never reused.
- A **scenario** is one concrete example in its feature's file in [`features/`](../features/). It has a name with the actor and the action, `Given`, one `When`, a `Then` that states the promise, the IDs of the clauses it covers, and the expectations that check it. It is written in a language that suits the repository, so that a runner can execute it as written. Balka has no scenario runner, so its scenarios are Markdown checklists, reviewed by hand.
- A **plan** (`plan.md`) states how Build implements an accepted spec: the clauses and scenarios it proves, the files that change, the order of work, risks and rollback, alternatives, verification, and later the departures from the plan.
- A **built change** is the implementation of an accepted plan, with the documents it updates, the evidence from Build's own checks, and the verifier's last report. It is verified only when a verifier reports nothing open.
- A **verifier** is an agent that Build starts in a fresh context once it believes the work is done. It does not see Build's conversation, exercises the built change and the flows next to it with the project's checks, and reports what does not match the plan without fixing anything. Every verifier follows the one definition in the repository.
- A **stage** is one step of the loop: Plan, Design, Build, Test, Deploy, or Maintain. Test runs inside Build, without the owner, and has no acceptance of its own. Deploy and Maintain are the agent's work and have no acceptance either. [`docs/loop/AGENTS.md`](loop/AGENTS.md) describes how a change moves between them.
- A **delivery procedure** is the document in a project's `docs/` that says how its changes are delivered: its targets, the command that delivers to each, the check that shows a delivery worked, how to roll back, and which targets need a release authorization and who gives it.
- A **target** is a place a change is delivered to, such as an environment or a branch.
- A **release authorization** is the explicit decision of the person the delivery procedure names to release one revision to one target. An acceptance, a verifier's report, or a passing check is not one.
- A **maintenance procedure** is the document in a project's `docs/` that says how its delivered changes are watched: what is observed after a delivery, where to read it, and what it shows when the change is working; what starts an investigation; what the agent may read and run while investigating; the recovery actions authorized in advance; and who triages findings.
- An **observation** is what the agent reads, at the time, from a place the maintenance procedure names. What a record or an earlier reading says is not one.
- An **investigation** is the agent's work to explain an observation that is not what the maintenance procedure expects, or an event the procedure names, such as an alert or a report. Its result is a diagnosis, which keeps what was observed apart from what is suspected.
- A **recovery action** is an action the maintenance procedure authorizes in advance for the agent to take on its own, such as the delivery procedure's rollback.
- A **finding** in Maintain is what an investigation concludes should change. The agent writes it as a draft intent in a new change directory.
- **Triage** is the decision on a finding by the person the maintenance procedure names: they accept its draft intent, leave it for later, or reject it with the reason.
- A change is **complete** when its last stage has ended. Nobody accepts the change as a whole, and complete does not mean observed.
- **Acceptance** is the stage owner's explicit decision in chat, recorded in Git as a commit authored by that owner. Drafts, silence, and answers to individual questions are not acceptance.
- A **record** is a document that shows what was proposed or decided at the time, such as a change's intent, spec, or plan. Records are not kept in sync with the project.
- The **core** is what every project receives from Balka: everything in the directory `balka/` except the project's own numbered change directories and `balka/todo.md`. It holds a README, the core entry, the concepts every project uses, the loop guidance, the rules for project knowledge and for designing for present needs, the procedures for adopting and updating, and its version and release notes. It holds nothing of Balka's own project, and only Balka's repository changes it.
- The **core entry**, `balka/AGENTS.md`, maps each kind of work on a change to its guidance and holds the rules every task follows. A project's root `AGENTS.md` sends every task to it.
- A **standard path** is where every project keeps a document of its own that the core names: root `AGENTS.md`, `README.md`, `docs/product.md`, `docs/behavior.md`, `features/`, `docs/deploy.md`, `docs/maintain.md`, `docs/loop.md`, the numbered change directories under `balka/`, and `balka/todo.md`. In the core, a standard path means the document of the project the core is in.
- A project's **loop rules**, in `docs/loop.md`, are what the project changes in the loop or adds to it for itself. They apply in place of the core where the two differ, and an update leaves them alone.
- To **adopt** Balka is to take the core into a project and set up the documents the project writes itself, by the adoption procedure in `balka/adopt.md`.
- A **version** of the core is the one `balka/VERSION` names, in the form `<major>.<minor>`. Its **release notes**, in `balka/release-notes.md`, say what the version changes for a project and what a project has to do when it takes it.
- A **released version** is a version that Balka's delivery procedure has released: the tag `v<version>` at the origin of Balka's repository. Projects adopt and update only to released versions.
- To **update** is to replace a project's core with that of the newest released version, by the update procedure in `balka/update.md`. An update replaces only what came from Balka.
- **Evidence** shows that a claim holds. A change is **verified** when an independent check of its revision passes, **delivered** when the delivery procedure's check shows that revision at its target, and **observed** when an observation made after the delivery, as the maintenance procedure says, shows it working in use. Each establishes only itself. An accepted intent or any other record is a proposal, not evidence.

## Current scope

Balka provides:

- an entry route: [`AGENTS.md`](../AGENTS.md) at the repository root, which maps each kind of work to its source;
- the rules every task follows, in [`AGENTS.md`](../AGENTS.md);
- how a change moves through the loop and who accepts each stage, in [`docs/loop/AGENTS.md`](loop/AGENTS.md);
- how Plan captures a change's intent and its owner accepts it, including the intent template, in [`docs/loop/plan-stage.md`](loop/plan-stage.md);
- how Design agrees on the vocabulary, the clauses, and the scenarios, including the spec template, in [`docs/loop/design-stage.md`](loop/design-stage.md);
- how Build agrees on a plan and makes the change against the accepted contract, including the plan template, in [`docs/loop/build-stage.md`](loop/build-stage.md);
- how Test runs inside Build, with Build checking its work as it goes and a verifier checking it in a fresh context before the owner sees it, in [`docs/loop/test-stage.md`](loop/test-stage.md);
- the verifier's definition, which Build gives to every verifier it starts, in [`docs/loop/verifier.md`](loop/verifier.md);
- how Deploy delivers the verified change, checks and records the delivery, and stops where a person must authorize the release, in [`docs/loop/deploy-stage.md`](loop/deploy-stage.md);
- Balka's own delivery procedure, in [`docs/deploy.md`](deploy.md);
- how Maintain observes a delivered change, investigates what is not as expected, and returns each finding to Plan as a draft intent, in [`docs/loop/maintain-stage.md`](loop/maintain-stage.md);
- Balka's own maintenance procedure, in [`docs/maintain.md`](maintain.md);
- Balka's own behavior contract in [`docs/behavior.md`](behavior.md), with its scenarios in [`features/`](../features/);
- how project knowledge is found, written, and kept current, in [`docs/project-knowledge.md`](project-knowledge.md);
- how to design for present needs, in [`docs/piecemeal-growth.md`](piecemeal-growth.md);
- change records under [`balka/`](../balka/), and the work not yet ready for an intent in [`balka/todo.md`](../balka/todo.md).

Balka is not an app, model, or harness, and it keeps no client-specific support lists or rules. Project facts belong to the project that adopts Balka. Balka has no scenario runner and no checks or controls that enforce its rules; an instruction in a document is not an enforced control.

## Contract and documentation

The accepted clauses in [`docs/behavior.md`](behavior.md) and the scenarios in [`features/`](../features/) are the contract. Documentation explains the product and links to the clauses and the scenarios for exact behavior; it is not a second contract. Differences between the clauses, the scenarios, the documentation, and the implementation go to the owner for a decision. Nobody silently changes one to match another. [`docs/project-knowledge.md`](project-knowledge.md) says how to report them.

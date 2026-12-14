# Intent: Balka in projects — separate the core, adopt it, keep it current, and release 1.0

Author: Nikita Furletov. Owner: Nikita Furletov. Date: 2026-12-14.

## Problem

Balka's loop is built from Plan to Maintain, but it works only in Balka's own repository. Balka is meant to be a reusable process that describes the loop in any project, and nothing lets a project take it in.

- **The core is not apart from Balka's own project.** The guidance every project needs sits in the same `docs/` as Balka's own facts and links into them. The loop guidance points to Balka's own clauses in [`docs/behavior.md`](../../docs/behavior.md), its scenarios in [`features/`](../../features/), and its [`balka/todo.md`](../todo.md), and [`docs/product.md`](../../docs/product.md) holds both the concepts every project uses and Balka's own scope. In another project those paths hold that project's contract and records, so the guidance would point to the wrong thing or to nothing.
- **No way in.** [`docs/project-knowledge.md`](../../docs/project-knowledge.md) says project facts stay in the project that adopts Balka, but nothing says how a project adopts it: what it receives, what it writes itself, and what happens to the documents, scenarios, and change records it already has.
- **No way to stay current.** A project cannot tell which Balka it has, or take a newer one without overwriting what it wrote itself. Each project's copy would drift.
- **Not released.** Balka's [delivery procedure](../../docs/deploy.md) is still the one [Deploy](../007-ai-sdlc-deploy/intent.md) wrote for the time "until the whole loop is built": pushing to the `1.0` branch, with no release authorization. Steppe, the one project that runs Balka, still uses the earlier Balka, a plugin for one harness, which the [harness-independence intent](../001-harness-independence/intent.md) set out to leave.

## Proposed outcome

Balka has a core that a project takes in, keeps current, and adapts, and Balka 1.0 is released for projects to adopt.

- **The core.** The core is what every project receives from Balka. It is separate from Balka's own project facts, contract, and records, and it reads correctly in any project: where it names a project's contract, scenarios, procedures, or records, it means those of the project it is in. Balka stays its own first project and uses the core the way any project does.
- **Adopting.** A project adopts the core by one written procedure that any agent can follow. The procedure says what the project receives and what it writes itself: its product knowledge, its behavior contract, and its delivery and maintenance procedures. It reuses the documentation the project already maintains, keeps existing change records and their numbers, and updates the links it affects. Running it again is safe, and it reports conflicts with the project's files before it writes anything.
- **Keeping current.** A project can tell which version of the core it has and what a newer one changes, and takes the newer one by one written procedure. An update replaces only what came from Balka. What the project wrote stays, and where an update cannot be applied cleanly the agent reports it instead of overwriting.
- **A project's own changes.** A project can change or extend the loop for itself in a place that updates leave alone, and a reader can tell which rules are Balka's and which are the project's.
- **Release.** Balka has versions, and its delivery procedure names the release as a target. Nikita authorizes each release: accepted changes still reach the working branch on their own, and a version becomes available to projects only on his release authorization for that revision. 1.0 is the first release.
- **Steppe as the example.** The core, the adoption, and the update are designed against Steppe, the real project at hand. Steppe's move to 1.0 is Steppe's own change: it starts with an intent in Steppe's repository, the first one written for the migration, and what it teaches returns to Balka.

## Affected users and systems

Nikita, who owns Balka and Steppe and authorizes Balka's releases; contributors and agents in projects that adopt Balka; and agents adopting or updating it. In Balka's repository: where the core lives, the entry route, the delivery procedure, and the maintenance procedure, which names nothing to observe because nothing of Balka has run outside its repository. Steppe's repository changes only through its own migration change.

## Constraints

Adopting and updating need only the repository's files and the tools any agent has: no plugin, marketplace, or client-specific installation. Following [`docs/piecemeal-growth.md`](../../docs/piecemeal-growth.md), Steppe is the only project this change has to serve; add no options for projects nobody has. Existing change records, Balka's and a project's, stay as records and are not rewritten to a new format. Balka has no controls, so what adoption and update promise is instruction until [controls](../todo.md#agent-development) enforce it; what Steppe does about the hooks its plugin gives it today is for Steppe's migration intent.

Sending a change to the core that was made in a project back to Balka is separate work: [improvements from projects](../todo.md#other-work). So are [verification tools](../todo.md#other-work), the [scenario runner](../todo.md#other-work), and [change state and continuation](../todo.md#other-work).

## Open questions

None.

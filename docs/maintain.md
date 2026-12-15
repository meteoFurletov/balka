# Maintaining Balka

This is Balka's maintenance procedure. An agent maintaining Balka follows [`balka/loop/maintain-stage.md`](../balka/loop/maintain-stage.md) with what is named here. The exact behavior is in the [Maintain stage](behavior.md#maintain-stage) clauses.

- **After a delivery.** Nothing to observe: Balka is guidance in Markdown and two tools in `balka/tools/`, and the tools run only in the projects that have them, where Balka cannot observe them. Maintain does not start for a change to Balka. The change is complete once its delivery is recorded, as [`docs/deploy.md`](deploy.md) says, and it is delivered, not observed.
- **What starts an investigation.** A person or an agent reports that Balka's guidance or one of its tools failed in use. The agent that receives the report follows [`balka/loop/maintain-stage.md`](../balka/loop/maintain-stage.md).
- **While investigating.** Read the repository and its Git history. To reproduce a reported failure of a tool, run the core's tools and `python3 -m unittest discover tests` on a scratch copy outside the repository. Run nothing else.
- **Recovery actions.** None. Reverting a change to Balka would change accepted clauses, which Maintain does not do.
- **Triage.** Nikita Furletov, Balka's owner, triages findings.

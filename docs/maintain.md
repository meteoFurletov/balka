# Maintaining Balka

This is Balka's maintenance procedure. An agent maintaining Balka follows [`balka/loop/maintain-stage.md`](../balka/loop/maintain-stage.md) with what is named here. The exact behavior is in the [Maintain stage](behavior.md#maintain-stage) clauses.

- **After a delivery.** Nothing to observe: Balka is guidance in Markdown, and nothing of it runs. Maintain does not start for a change to Balka. The change is complete once its delivery is recorded, as [`docs/deploy.md`](deploy.md) says, and it is delivered, not observed.
- **What starts an investigation.** A person or an agent reports that Balka's guidance failed in use. The agent that receives the report follows [`balka/loop/maintain-stage.md`](../balka/loop/maintain-stage.md).
- **While investigating.** Read the repository and its Git history. Run nothing else.
- **Recovery actions.** None. Reverting a change to Balka would change accepted clauses, which Maintain does not do.
- **Triage.** Nikita Furletov, Balka's owner, triages findings.

# Reflection

Once a change is complete, the agent that finished its last stage suggests a reflection to the intent's owner, in the same chat: a small suggestion of how the two of you could work together better. It is not a stage, and no other work waits for it.

## The suggestion

First read the chats of all the change's stages, by whatever means your harness gives you and with the access you already have. They name the change's directory or its title, so search for those. Copy no chat into the repository.

Then send one message of about 60 words, in short plain sentences with no headings or lists, that the owner can read at a glance. It is about how you worked together, not what was built:

- one thing that went well;
- the one thing that most needs to improve, such as a request the owner had to repeat;
- what you would do differently;
- a question asking for the owner's view.

When you cannot find or read a stage's chats, or a part of them, look for no other access. The message then also names that stage, in a few words, and does not say what happened there.

If the owner declines or does not answer, do not ask again, and record nothing.

## The lessons

When the owner takes it up, work what they say into the lessons, usually one or two. If there is none, the reflection is over: record nothing and ask for no acceptance.

Write each lesson as a short general rule, not as an account of the conversation, and never keep it in an agent's private memory instead:

- A rule goes into the project's own documents: root [`AGENTS.md`](../../AGENTS.md) if every task needs it, or the document in `docs/` for its topic.
- Reflection edits no clause and no scenario. A lesson that calls for that goes into [`changes/todo.md`](../../changes/todo.md) as an item, to become a change of its own.
- Reflection edits nothing in `balka/`. A lesson that differs from the core is written as the project's own rule, unless the project's documents say where else it goes.

Show the owner the exact text of each lesson and where it goes, and ask them to accept the reflection. Commit nothing before they do. Then commit the lessons as `Accept reflection: <change title>`, authored by the owner, and push them, as [Ending a stage](AGENTS.md#ending-a-stage) says.

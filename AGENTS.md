# Balka

Balka provides a harness-independent SDLC process, project knowledge, change state, and operations for agents. Read `README.md` for the project direction and `balka/001-harness-independence/intent.md` for the intent.

- Define what Balka provides and what agents need to do. Keep the process, knowledge, operations, and controls independent of the app, model, or harness; do not introduce client-specific support lists or rules.
- When defining the AI SDLC loop and its stages, follow the AI-native SDLC playbook, adapting its guidance to Balka's harness-independent direction. Within this loop work, keep additional methods and integrations for separate work requested by the owner; do not introduce them into these intents or their open questions.
- Preserve the responsibilities of every play in a stage when adapting the playbook. Do not narrow a stage to a single play or substitute a project-specific example for its scope.
- Keep project intents under `balka/` in the project repository. Keep `AGENTS.md` sufficient to explain Balka's basics at the start; once the agent understands the user's request, it loads the relevant guidance on how to proceed.
- Repository files must be sufficient for agents to understand and follow Balka's process. Tools within the repository may simplify context access and execution.
- Give shared operating rules one authoritative home in Balka, organized so an agent can load the rules for its task directly. Keep project-specific choices in the adopting repository and propose broadly useful improvements to Balka.
- Keep work that is not ready for an intent in `balka/todo.md`. Check the list when drafting intents and link deferred work from the relevant intent to make its scope clear. Remove a todo item once its work has an intent; do not keep a second tracking entry for that work.
- Prioritize the core loop stages first, then project knowledge, reusable guidance, controls, and parallel work, in that order, followed by other supporting work.
- Keep repository changes useful. Avoid duplicated facts, counts, and status summaries that create routine upkeep.
- Describe standard repository paths by what belongs in them so the layout can grow as project needs change.
- Git is the history. Edit files in place; never delete, recreate, or rename a file to bypass a rule or control.
- Write documents about what Balka provides and requires now. Keep old-version references, commit hashes, extraction notes, and conversation history out unless explicitly requested or needed to explain a current decision.
- Follow the playbook's intent example: Problem, Proposed outcome, Affected users and systems, Constraints, and Open questions. Name the developer as the author, not the drafting agent, and include the date. Do not require a Core idea section or add other sections or metadata unless requested.
- Keep links that help the reader understand or act. Omit redundant provenance lines such as "From the accepted direction."
- Include `ai-sdlc-<stage>` in AI SDLC stage directory names so their place in the loop is clear.
- An intent that defines how intents are written must itself follow those requirements.
- BDD acceptance scenarios, their expected-result assertions, and their bindings form the contract agreed in Design. Build changes only the implementation to satisfy that contract. Any change to scenarios or bindings, including glue fixes that keep every expected result, returns to the owner and Design. Unit tests belong to the implementation and may change with it; they are not part of the contract. Distinguish executed scenarios from manual acceptance review when no runner exists.
- Ask the owner the open questions recorded in an intent; do not leave them only in the document.
- Record the owner's acceptance or rejection in Git after their explicit decision in chat. Explicit acceptance authorizes committing and pushing the accepted changes to the current working branch without another confirmation. Answers to open questions do not by themselves accept the intent.
- Until Balka's stage guidance is built, the next stage may continue in the same chat, and accepted intents may be revised in place when later work shows they need it; the owner accepts each revision explicitly. Once the stage guidance exists, each stage runs in its own chat as `balka/011-ai-sdlc-stage-handoff/intent.md` defines.
- Apply the owner's explicit corrections consistently. When a correction establishes a reusable project preference, update this file in place during the same chat so future agents can follow it. Record the general rule, not the conversation; keep task-specific edits in their own documents.

# Hand data to the agent

Scenarios for the [Input data](../docs/behavior.md#input-data) clauses. Balka has no scenario runner: these scenarios are a manual acceptance checklist, and they are not executed.

The scenarios describe a project that imports orders and has adopted Balka. Dana owns it. The change "Import orders" in `changes/013-import-orders` has an accepted intent and spec, and its Build has not started. `inbox/` holds the notes of a call about returned orders, which nothing in the project uses yet, with their entry in `inbox/README.md`.

## Agent finds the guidance for input data from the root

Covers: INPUT-1, KNOW-3, CORE-3

- Given Dana has notes from a call with the warehouse
- When an agent that Dana hands them to follows root `AGENTS.md`
- Then the agent reads the guidance for input data before it changes a file
  - [ ] Root `AGENTS.md` sends the agent to `balka/AGENTS.md`, and the core entry to `balka/input-data.md`.

## Owner hands over new facts about the project

Covers: INPUT-2, INPUT-3, INPUT-4, INPUT-18, INPUT-19

- Given `docs/product.md` names the two warehouses that send orders
- When Dana pastes an email that says a third warehouse, Lyon, has joined and will send orders the same way
- Then the agent extracts the fact into the document that holds it, and waits for Dana
  - [ ] `docs/product.md` names the three warehouses, and no other document repeats the list.
  - [ ] The email itself is not in the repository.
  - [ ] The agent asks Dana for no intent, and does not ask what kind of data it is or where it goes.
  - [ ] The agent creates no change directory.
  - [ ] The agent shows Dana what it changed and in which document, and asks Dana to accept it.
  - [ ] The agent commits nothing yet.

## Owner accepts the result

Covers: INPUT-19, INPUT-20

- Given the agent has shown Dana its edit about the Lyon warehouse
- When Dana accepts it
- Then the edit is recorded as Dana's decision, in one commit
  - [ ] The commit's message starts with "Accept input:" and says what the data is about.
  - [ ] Dana is the commit's author.
  - [ ] The agent pushes the commit where the project's documents say accepted work goes.
  - [ ] The agent asks for no other acceptance and starts no stage.

## Owner hands over material that is useful as it is

Covers: INPUT-2, INPUT-5

- Given `docs/suppliers.md` describes the suppliers, and nothing says where price lists are kept
- When Dana gives the agent the suppliers' price lists for agents to use when they check an order
- Then the price lists are kept whole, and the next agent can find them
  - [ ] The price lists are in `docs/`, as Dana gave them.
  - [ ] `docs/suppliers.md` links to them and says to use them when checking an order.
  - [ ] The agent does not ask Dana where to put them.

## Owner hands over context for a change under way

Covers: INPUT-6

- Given Build of "Import orders" has not started
- When Dana gives the agent three sample order files from a warehouse for that change
- Then the files are in the change's own input
  - [ ] The sample files are in `changes/013-import-orders/input/`, as Dana gave them.
  - [ ] The change's `intent.md` and `spec.md` are as they were accepted.

## Agent starts a stage of a change that has input data

Covers: INPUT-7

- Given Dana has accepted the three sample order files in `changes/013-import-orders/input/`
- When an agent starts Build for "Import orders" in a new chat
- Then the agent works with the samples without being told of them
  - [ ] The agent reads the sample files before it writes `plan.md`.

## Owner gives data in the chat of a stage

Covers: INPUT-8

- Given Design of another change, "Export orders" in `changes/014-export-orders`, is under way in a chat with Dana, who has pasted a sample export file there
- When Dana accepts the design
- Then the sample is part of the design, and Build can find it
  - [ ] The "Accept design" commit holds the sample file, in `changes/014-export-orders/input/`.
  - [ ] The agent asks Dana for no separate acceptance of the sample, and makes no "Accept input" commit.

## Owner hands over data with no use yet

Covers: INPUT-9, INPUT-14

- Given nothing in the project deals with customs
- When Dana hands over a broker's leaflet on customs codes and says it may be useful one day
- Then the leaflet waits in the inbox
  - [ ] The leaflet is in `inbox/`, as Dana gave it.
  - [ ] `inbox/README.md` says what it is, that it came from the broker, and its date.
  - [ ] No document in `docs/` changes.
  - [ ] The agent does not ask Dana what the leaflet is for.

## Agent is asked about something only the inbox says

Covers: INPUT-10

- Given the call notes in `inbox/` say that returned orders are refunded within ten days
- And no document in `docs/` says anything about refunds
- When Dana asks an agent how fast the project refunds a returned order
- Then the agent does not answer from the inbox as if it were the project's rule
  - [ ] The agent says that the project's documents do not say.
  - [ ] If the agent mentions the ten days, it says that they come from unprocessed notes in the inbox.

## Agent starts a change that the inbox can help

Covers: INPUT-11, INPUT-13

- Given Dana asks for a change that handles returned orders, and the agent has drafted its intent in Plan
- When Dana accepts the intent
- Then the call notes have moved from the inbox to the change
  - [ ] The agent read `inbox/README.md` and the call notes before it drafted the intent.
  - [ ] The "Accept intent" commit holds the call notes in `input/` in the change's directory.
  - [ ] The same commit removes the notes from `inbox/`, and their entry from `inbox/README.md`.

## Agent starts Design with something useful in the inbox

Covers: INPUT-11

- Given a change that handles returned orders has an accepted intent
- And Dana's notes on refund deadlines went into `inbox/` after that
- When an agent starts Design for the change in a new chat
- Then the agent finds the notes without being told of them
  - [ ] The agent reads `inbox/README.md` and the notes before it writes a clause.

## Agent finds input that disagrees with the accepted spec

Covers: INPUT-7

- Given the accepted spec of "Import orders" says that orders are matched by number
- And an email in the change's `input/` suggests matching them by date
- When the agent writes the plan in Build
- Then the plan follows the spec
  - [ ] `plan.md` matches orders by number.

## Owner finds a use for something in the inbox

Covers: INPUT-12, INPUT-13, INPUT-19

- Given the call notes in `inbox/` name the contact for returns at each warehouse, and also describe a refund process that nothing uses yet
- When Dana asks the agent to add those contacts to the project's documents
- Then the agent extracts the contacts, and the notes keep waiting for the rest
  - [ ] The contacts are in the document in `docs/` for the warehouses.
  - [ ] The notes are still in `inbox/`, whole.
  - [ ] Their entry in `inbox/README.md` says that the contacts have been extracted.
  - [ ] The agent shows Dana the result and asks Dana to accept it before it commits.

## Owner hands over data that plainly replaces a fact

Covers: INPUT-4, INPUT-14

- Given `docs/product.md` says the Porto warehouse sends its orders at night
- When Dana hands over a notice that Porto now sends its orders at noon instead of at night
- Then the agent updates the fact without a question about it
  - [ ] `docs/product.md` says that Porto sends its orders at noon, and no longer says at night.
  - [ ] The agent does not ask Dana which time is right.

## Agent finds that the data contradicts the repository

Covers: INPUT-14

- Given `docs/product.md` says the Porto warehouse sends its orders at night
- When Dana hands over a spreadsheet of warehouse contacts in which Porto is marked as sending orders at noon
- Then the agent asks Dana which is right
  - [ ] The question names both times and where each comes from.
  - [ ] `docs/product.md` still says that Porto sends its orders at night.

## Owner hands over data that calls for a change

Covers: INPUT-15, INPUT-16

- Given an accepted clause says that an order without a postcode is refused
- When Dana hands over a warehouse's notes, which give its new address and ask that orders without a postcode be accepted
- Then the agent handles the address and proposes a change for the rest
  - [ ] The agent updates the address in the document that holds it.
  - [ ] The agent tells Dana that accepting orders without a postcode changes accepted behavior, and proposes a change for it.
  - [ ] The notes are in `inbox/`, and their entry says that the address has been extracted.
  - [ ] `docs/behavior.md`, `features/`, and `balka/` are as they were.

## Owner hands over data that changes a change under way

Covers: INPUT-6, INPUT-17

- Given the accepted spec of "Import orders" covers files in CSV only, and so do its accepted clauses
- When Dana hands over a warehouse's note that its orders will come as XML
- Then the agent proposes returning the change to an earlier stage
  - [ ] The agent tells Dana that the note changes what was accepted for "Import orders", and which stage it returns to.
  - [ ] The agent proposes no new change.
  - [ ] The note is in `changes/013-import-orders/input/`.
  - [ ] The change's `intent.md` and `spec.md`, and its clauses, are as they were accepted.

## Owner sends the result back

Covers: INPUT-19, INPUT-21

- Given the agent has shown Dana its edit about the Lyon warehouse
- When Dana answers that the edit should also say who runs the warehouse, and names them
- Then the agent revises the edit and asks again
  - [ ] The edit names who runs the Lyon warehouse.
  - [ ] The agent shows Dana the revised edit and asks Dana to accept it.
  - [ ] The agent commits nothing yet.

## Owner no longer wants the data in the repository

Covers: INPUT-21

- Given the agent has shown Dana the price lists it added and the line that links to them
- When Dana answers that the price lists should not be in the repository after all
- Then nothing of them stays
  - [ ] The agent removes the price lists and the line it added.
  - [ ] The agent makes no commit.

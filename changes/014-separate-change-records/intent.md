# Intent: Separate change records from the core — `balka/` holds only what projects receive

Author: Nikita Furletov. Owner: Nikita Furletov. Date: 2026-12-15.

## Problem

The directory `balka/` is what a project takes in from Balka, and it also holds the project's own iterations: its numbered change directories and `balka/todo.md`. In Balka's repository that means the folder that travels to other repositories sits among Balka's own fourteen change records, and the core has to be described as "everything in `balka/` except" them.

- **The folder does not explain itself.** A reader who opens `balka/` in Balka's repository or in a project sees guidance mixed with one project's history, and has to learn which is which from [`balka/README.md`](../README.md).
- **Adopting and updating have to pick files out.** Neither can take or replace the directory whole: each leaves out the numbered directories and `todo.md` on both sides, and a mistake there copies Balka's records into a project or removes a project's own.

Version 1.0 is released with this layout. No project has adopted it yet.

## Proposed outcome

`balka/` is the core and nothing else, and a project's change records live in a directory of their own.

- **The core.** Everything in `balka/` comes from Balka and is the same in every project. A project receives the directory whole, and an update replaces it whole.
- **Change records.** Every project keeps its numbered change directories in a top-level `changes/` directory, and its work not yet ready for an intent in `changes/todo.md`. A new change gets its directory there. The records keep their numbers and their contents.
- **Balka's own records.** Balka's change directories, `000` to this one, and its `todo.md` move to `changes/` in Balka's repository, which stays laid out as any project is.
- **Adopting.** A project that already keeps change records under `balka/`, as Steppe does, has them moved to `changes/` by the adoption, with their numbers.
- **Release.** The change is released as the next version of the core, and its release notes say what a project that has 1.0 has to do.

## Affected users and systems

Nikita, who owns Balka and Steppe; contributors and agents in projects that adopt Balka; and agents adopting or updating it. In Balka's repository: the core's guidance wherever it names a change directory or the todo list, the adoption and update procedures, the behavior contract and scenarios that name those paths, and the location of Balka's own records. Steppe's repository changes only through its own migration.

## Constraints

Records are not rewritten: the links inside existing records that point to other records or to the todo list by path will no longer resolve, and they stay as they are. Git keeps each moved file's history. Following [`balka/piecemeal-growth.md`](../piecemeal-growth.md), the directory's name is fixed as `changes/`, with no option for another.

## Open questions

None.

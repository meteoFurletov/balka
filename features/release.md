# Give the core a version and release it

Scenarios for the [Release](../docs/behavior.md#release) clauses. Balka has no scenario runner: these scenarios are a manual acceptance checklist, and they are not executed.

These scenarios describe Balka's own repository. Its working branch is `1.0`, and Nikita Furletov authorizes its releases.

## Build raises the version for a change to the core

Covers: RELEASE-1, RELEASE-2, RELEASE-3

- Given `docs/balka/VERSION` says `1.0`, and the tag `v1.0` is at the origin
- When Build implements a change that edits `docs/balka/loop/build-stage.md`
- Then the same commit gives the core its next version and its release notes
  - [ ] `docs/balka/VERSION` holds the one line `1.1`.
  - [ ] `docs/balka/release-notes.md` has a section for 1.1 that says what the change means for a project and what a project has to do.
  - [ ] Both are in the commit that edits `docs/balka/loop/build-stage.md`.

## Build keeps a version that is not yet released

Covers: RELEASE-2, RELEASE-3

- Given `docs/balka/VERSION` says `1.1`, and no tag `v1.1` is at the origin
- When Build implements another change that edits `docs/balka/`
- Then the change joins the version that is waiting
  - [ ] `docs/balka/VERSION` still says `1.1`.
  - [ ] The section for 1.1 in the release notes gains what this change means for a project.

## Build leaves the version for a change outside the core

Covers: RELEASE-2

- Given `docs/balka/VERSION` says `1.0`, and the tag `v1.0` is at the origin
- When Build implements a change that edits only `docs/maintain.md` and `balka/todo.md`
- Then the core has the same version
  - [ ] `docs/balka/VERSION` and `docs/balka/release-notes.md` are unchanged.

## Agent brings a change to the core to the release

Covers: RELEASE-5, DEPLOY-10

- Given Nikita has accepted the built change of a change to the core, in the `Accept build` commit `8c1d2e7`
- And `docs/balka/VERSION` in `8c1d2e7` says `1.1`, and no tag `v1.1` is at the origin
- And the agent has delivered `8c1d2e7` to the branch `1.0` and recorded it
- When the agent comes to the release
- Then the agent asks Nikita and waits
  - [ ] The agent asks Nikita to authorize the release of `8c1d2e7` as version 1.1, and shows him the release notes for 1.1.
  - [ ] The agent creates no tag before Nikita answers.

## Agent releases an authorized version

Covers: RELEASE-4, RELEASE-6

- Given the agent has asked Nikita to authorize the release of `8c1d2e7` as version 1.1
- When Nikita authorizes it
- Then version 1.1 is available to projects
  - [ ] The agent creates the tag `v1.1` on `8c1d2e7` and pushes it to the origin.
  - [ ] The agent checks that the origin shows `v1.1` on `8c1d2e7`.

## Nikita does not authorize a release

Covers: RELEASE-4, DEPLOY-19, DEPLOY-20

- Given the agent has asked Nikita to authorize the release of `8c1d2e7` as version 1.1
- When Nikita answers that he will release later
- Then version 1.1 stays unavailable to projects, and Deploy ends for the change
  - [ ] The agent creates no tag.
  - [ ] An agent updating a project still finds 1.0 as the newest released version.
  - [ ] The agent makes no "Deliver" commit for the release.

## Agent corrects a released version

Covers: RELEASE-7

- Given the tag `v1.1` is at the origin, and version 1.1 turns out to break Build's guidance
- When the agent is asked to take 1.1 back
- Then the tag stays, and the correction is a later version
  - [ ] The agent does not delete or move `v1.1`.
  - [ ] The agent says that the correction is a change to the core, which is released as 1.2.

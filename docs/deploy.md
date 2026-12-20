# Delivering Balka

This is Balka's delivery procedure. An agent delivering a change to Balka follows [`balka/loop/deploy-stage.md`](../balka/loop/deploy-stage.md) with the targets and the commands here. The exact behavior is in the [Deploy stage](behavior.md#deploy-stage) and [Release](behavior.md#release) clauses.

Balka's accepted work goes to the branch `main` at the origin: every acceptance commit and every `Deliver` commit is pushed there.

Balka has two targets: the branch `main`, and the release, which makes a version of the core available to projects. A change is delivered when its accepted commits are on `main` and, when the release applies to it, its version is released. It is complete once each delivery is recorded, because [`docs/maintain.md`](maintain.md) names nothing to observe after a delivery.

## `main`

- **Release authorization.** None. The agent delivers on its own.
- **Deliver.** `git push origin main`. Accepting the built change already pushes its `Accept build` commit, so this push usually finds nothing to send. The check is what establishes the delivery.
- **Check.** Run `git fetch origin main:refs/remotes/origin/main`, then `git branch -r --contains <revision>`. The revision is at the target when the output lists `origin/main`.
- **Roll back.** Revert the change's commits with `git revert` and push to `main`. Never force-push. When the push itself failed, nothing reached `main` and there is nothing to revert.

## The release

A released version is the tag `v<version>` at the origin, on a revision of `main` whose [`balka/VERSION`](../balka/VERSION) names that version. Projects adopt and update only to released versions.

- **Applies.** When no tag `v<version>` exists at the origin for the version in the revision's `balka/VERSION`: `git ls-remote --tags origin v<version>` prints nothing. Otherwise this target has nothing for the change, and the change is delivered once it is on `main`.
- **Release authorization.** Nikita Furletov. After delivering to `main`, the agent asks him to authorize the release of that revision as that version, shows him the section for that version in [`balka/release-notes.md`](../balka/release-notes.md), and creates no tag before he answers.
- **Deliver.** `git tag -a v<version> <revision> -m "Balka <version>"`, then `git push origin v<version>`.
- **Check.** `git ls-remote --tags origin 'v<version>^{}'` prints one line, and it starts with that revision. The `^{}` asks for the commit the annotated tag points to; without it the command prints the tag object, not the revision.
- **Roll back.** None. A release tag at the origin is never moved or deleted: a released version that turns out wrong is corrected by a later version. When the push failed, nothing was released.

## A change to the core

The core is everything in [`balka/`](../balka/). A change that changes anything in it does two more things in Build, in the same commit, and its plan names both:

- **The version.** It raises `balka/VERSION` to the next minor version, unless the version there is not yet released; then the change joins the version that is waiting.
- **The release notes.** It writes its part of the section for that version in `balka/release-notes.md`: what the change means for a project, and what a project has to do when it takes it.

A change that leaves the core as it is leaves both as they are.

A reflection on a change to Balka edits nothing in the core. A lesson from it that calls for an edit to the core goes into [`changes/todo.md`](../changes/todo.md) as an item, to become a change of its own.

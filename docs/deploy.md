# Delivering Balka

This is Balka's delivery procedure. An agent delivering a change to Balka follows [`docs/loop/deploy-stage.md`](loop/deploy-stage.md) with the target and the commands here. The exact behavior is in the [Deploy stage](behavior.md#deploy-stage) clauses.

Balka has one target: the branch `1.0` at the origin. A change is delivered when its accepted commits are on that branch. It is complete once that delivery is recorded, because [`docs/maintain.md`](maintain.md) names nothing to observe after a delivery.

## `1.0`

- **Release authorization.** None. The agent delivers on its own.
- **Deliver.** `git push origin 1.0`. Accepting the built change already pushes its `Accept build` commit, so this push usually finds nothing to send. The check is what establishes the delivery.
- **Check.** Run `git fetch origin 1.0:refs/remotes/origin/1.0`, then `git branch -r --contains <revision>`. The revision is at the target when the output lists `origin/1.0`. Name the branch in the fetch as shown: a plain `git fetch origin 1.0` leaves `origin/1.0` stale in a clone that does not track `1.0`.
- **Roll back.** Revert the change's commits with `git revert` and push to `1.0`. Never force-push. When the push itself failed, nothing reached `1.0` and there is nothing to revert.

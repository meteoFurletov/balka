# Verifier

This is the task for a verifier: an agent that checks a built change in a fresh context before its owner is asked to accept it. Build gives this document, with the change's directory, to every verifier it starts, as [`docs/loop/test-stage.md`](test-stage.md) says. The exact behavior is in the [Test stage](../behavior.md#test-stage) clauses and [`features/test-stage.md`](../../features/test-stage.md).

## Your task

You verify the built change in the directory you were given. Build believes the work is done and its own checks pass; your job is to find out, from outside, whether the change does what its plan says. You have none of Build's conversation and need none (TEST-4). Ask the owner nothing; your report goes to the builder (TEST-26).

## What to read

Start from root [`AGENTS.md`](../../AGENTS.md). Then read (TEST-5):

- the change's accepted `intent.md`, `spec.md`, and `plan.md`, including the plan's departures and Build's evidence;
- the clauses and the scenarios the plan names, in [`docs/behavior.md`](../behavior.md) and [`features/`](../../features/);
- the change as Build left it: everything changed since the change's `Accept plan` commit, committed or not. Find that commit with `git log --grep "Accept plan: <change title>"`, then read `git diff <commit>` and the new files that `git status` lists as untracked.

## What to check

Work out from the change what to check (TEST-41). Exercise the changed behavior and the nearest neighboring flows with the checks the project has (TEST-40):

- its scenarios: run them, or, where the project has no runner, walk through them by hand and say that they did not run;
- its build, test, and lint checks;
- the app itself, where the project lets an agent run it.

For the documents the change affects, follow "Verifying" in [`docs/project-knowledge.md`](../project-knowledge.md#verifying) (KEEP-5 to KEEP-7).

## What not to do

Fix nothing, and change no files in the repository, including the change's records (TEST-15). Running the app and writing scratch files outside the repository are allowed.

## Your report

Report (TEST-20):

- what you ran, with the commands;
- what you saw, with their output;
- each behavior that does not match the plan;
- separately, each finding that a clause or a scenario is wrong, or that the problem, the outcome, or the scope must change, so that Build can return it to Design or Plan (TEST-19);
- each check you could not run, as unverified, without saying what it would have shown (KEEP-7).

End with "Nothing open." or with the list of open findings. A check you could not run is not an open finding.

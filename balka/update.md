# Updating Balka

A project tells which version of the core it has, and takes a newer one, by this one procedure. An agent follows it in the project's repository, for the project's owner. It needs only Git and the files of the two repositories. The terms are in [`balka/concepts.md`](concepts.md).

An update replaces the directory `balka/` whole and changes nothing outside it: not the project's change records in `changes/`, and not its own documents.

## 1. Get Balka

Use the address of Balka's repository that you were given. If you have none, ask the owner for it. Clone it with its tags into a temporary directory outside the project:

```sh
git clone <address> <temporary directory outside the project>
git -C <clone> tag --list 'v*' --sort=-v:refname
```

The released versions are the tags of the form `v<major>.<minor>`. An update goes to the newest of them, never to a branch or to a revision without such a tag.

## 2. Follow the newer version's procedure

Check out the newest release tag in the clone, read its `balka/update.md`, and follow that document from here on, not the project's copy.

## 3. Tell the owner what there is

The project's version is the one line of its `balka/VERSION`. Tell the owner:

- the project's version;
- each released version newer than it;
- for each of those, from its section in the clone's `balka/release-notes.md`, what it changes and what a project has to do when it takes it.

When there is no newer released version, say so and stop. When you were asked only which Balka the project has, or whether there is a newer one, stop here: change no file.

## 4. Compare before replacing

Compare the project's `balka/` with Balka's at the tag for the project's version:

```sh
git -C <clone> checkout v<project's version>
diff -r <clone>/balka <project>/balka
```

When they differ, or no tag exists for the project's version, the update cannot be applied cleanly. Report each difference to the owner, showing it, and replace nothing: the core and `balka/VERSION` stay as they are. Stop here.

A project that has version 1.0 always differs here, because 1.0 kept change records in `balka/`. Report it like any other difference, and point the owner to the section for 1.1 in the clone's `balka/release-notes.md`, which says what such a project does.

## 5. Replace the core

Check out the newest release tag in the clone again. Remove the project's `balka/` and copy in the clone's `balka/`, whole. What the newer version no longer has is gone from the project. For example:

```sh
git -C <clone> checkout v<newest version>
rm -r <project>/balka
cp -R <clone>/balka <project>/
diff -r <clone>/balka <project>/balka
```

The comparison shows no difference, and the project's `balka/VERSION` names the version taken. Change nothing else in the project.

## 6. What the release notes ask of the project

For each version after the one the project had, up to the one taken, tell the owner what its release notes say a project has to do, or that it asks nothing. Do none of it yourself: what the project wrote changes only by the project's own decision, as a change of its own.

## 7. Report

Tell the owner:

- the version the project had and the version it has now;
- what you reported in step 6;
- or, when the update stopped at step 4, each difference you found and that nothing was replaced.

In a project that lands its changes by a process, such as pull requests, the replaced core lands by that process. The temporary clone can then be deleted.

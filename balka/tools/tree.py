"""FOLDER - show a folder as a tree, with large Markdown files sized and the tools to run

Prints the folder and everything under it, indented by two spaces for each
level. A Markdown file of 4 kB or more shows its size. A Python script shows
the first line of its docstring, which says how to call it. After the folder's
tree come the core's tools in balka/tools/ and the project's own in tools/.
"""

import ast
import os
import sys
import warnings

LARGE = 4096
SKIPPED = {"__pycache__"}


def visible(name):
    return not name.startswith(".") and name not in SKIPPED


def usage(path):
    """Return the first line of a Python script's module docstring, or None."""
    try:
        with open(path, "rb") as file:
            source = file.read()
        with warnings.catch_warnings():
            warnings.simplefilter("ignore")
            docstring = ast.get_docstring(ast.parse(source))
    except (OSError, SyntaxError, ValueError):
        return None
    if not docstring:
        return None
    first = docstring.strip().splitlines()[0].strip()
    return first or None


def describe(path, name):
    """Return the line for a file: its name, and its size or usage when it has one."""
    lower = name.lower()
    if lower.endswith(".md"):
        try:
            size = os.path.getsize(path)
        except OSError:
            return name
        if size >= LARGE:
            return "{} - {} kB".format(name, int(size / 1024 + 0.5))
    elif lower.endswith(".py"):
        line = usage(path)
        if line:
            return "{} {}".format(name, line)
    return name


def entries(folder, depth):
    """Yield the tree lines for everything under folder, at the given depth."""
    try:
        names = os.listdir(folder)
    except OSError:
        return
    for name in sorted(filter(visible, names), key=lambda n: (n.lower(), n)):
        path = os.path.join(folder, name)
        indent = "  " * depth
        if os.path.isdir(path):
            yield "{}{}/".format(indent, name)
            if not os.path.islink(path):
                for line in entries(path, depth + 1):
                    yield line
        else:
            yield indent + describe(path, name)


def contains(folder, path):
    """Whether path is folder or inside it."""
    folder, path = os.path.realpath(folder), os.path.realpath(path)
    try:
        return os.path.commonpath([folder, path]) == folder
    except ValueError:
        return False


def header(path):
    """The folder's path as given, with one slash at the end."""
    stripped = path.rstrip("/\\")
    return stripped + "/" if stripped else path


def main(argv):
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(errors="replace")
    if len(argv) != 2:
        print("tree.py: give one folder, as: tree.py FOLDER", file=sys.stderr)
        return 2
    folder = argv[1]
    if not os.path.isdir(folder):
        print("tree.py: {} is not a folder".format(folder), file=sys.stderr)
        return 1

    lines = [header(folder)]
    lines.extend(entries(folder, 1))

    core_tools = os.path.dirname(os.path.abspath(__file__))
    root = os.path.dirname(os.path.dirname(core_tools))
    for tools in (core_tools, os.path.join(root, "tools")):
        if not os.path.isdir(tools) or contains(folder, tools):
            continue
        name = os.path.relpath(tools, root).replace(os.sep, "/")
        lines.append(name + "/")
        lines.extend(entries(tools, 1))

    for line in lines:
        print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))

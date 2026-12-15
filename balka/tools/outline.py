"""FILE - show a Markdown file's headings with their line ranges (use for large files)

Prints each heading as written, indented by two spaces for each level below
the file's highest heading level, followed by the inclusive range of lines
its section spans, such as `## Setup (4-7)`.
"""

import os
import re
import sys

HEADING = re.compile(r"^(#{1,6}) ")
FENCE = re.compile(r"^\s*(?:(`{3,})[^`]*|(~{3,}).*)$")
CLOSING = re.compile(r"^\s*(`{3,}|~{3,})\s*$")


def headings(lines):
    """Return (level, line number, text) for each heading outside code fences."""
    found = []
    fence = None
    for number, line in enumerate(lines, start=1):
        if fence is None:
            mark = FENCE.match(line)
            if mark:
                fence = mark.group(1) or mark.group(2)
                continue
        else:
            close = CLOSING.match(line)
            if close and close.group(1)[0] == fence[0] and len(close.group(1)) >= len(fence):
                fence = None
            continue
        match = HEADING.match(line)
        if match:
            found.append((len(match.group(1)), number, line))
    return found


def read_lines(text):
    """Split text into lines as an editor numbers them: on newlines only."""
    lines = [line[:-1] if line.endswith("\r") else line for line in text.split("\n")]
    if lines and lines[-1] == "":
        lines.pop()
    return lines


def outline(lines):
    """Return the outline lines for a Markdown file's lines."""
    found = headings(lines)
    if not found:
        return []
    top = min(level for level, _, _ in found)
    result = []
    for index, (level, first, text) in enumerate(found):
        last = len(lines)
        for next_level, next_line, _ in found[index + 1:]:
            if next_level <= level:
                last = next_line - 1
                break
        result.append("{}{} ({}-{})".format("  " * (level - top), text, first, last))
    return result


def main(argv):
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(errors="replace")
    if len(argv) != 2:
        print("outline.py: give one Markdown file, as: outline.py FILE", file=sys.stderr)
        return 2
    path = argv[1]
    if not os.path.isfile(path):
        print("outline.py: {} is not a file".format(path), file=sys.stderr)
        return 1
    try:
        with open(path, encoding="utf-8-sig", errors="replace") as file:
            lines = read_lines(file.read())
    except OSError as error:
        print("outline.py: {} cannot be read: {}".format(path, error.strerror), file=sys.stderr)
        return 1
    for line in outline(lines):
        print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))

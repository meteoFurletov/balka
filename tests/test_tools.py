"""Unit tests for balka/tools/tree.py and balka/tools/outline.py.

Run with: python3 -m unittest discover tests
"""

import os
import shutil
import subprocess
import sys
import tempfile
import textwrap
import unittest

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CORE_TOOLS = os.path.join(REPO, "balka", "tools")


def run(args, cwd):
    result = subprocess.run(
        [sys.executable, "-I", "-S"] + args,
        cwd=cwd,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        universal_newlines=True,
    )
    return result.returncode, result.stdout, result.stderr


def run_encoded(args, cwd):
    """Run a tool whose standard output can encode only cp1252, as on Windows."""
    env = dict(os.environ, PYTHONIOENCODING="cp1252")
    result = subprocess.run(
        [sys.executable, "-S"] + args,  # not -I, which ignores PYTHONIOENCODING
        cwd=cwd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, env=env,
    )
    return result.returncode, result.stdout


def write(path, text="", size=None):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as file:
        file.write("x" * size if size is not None else text)


class Project(unittest.TestCase):
    """A scratch copy of the orders project from features/tools.md."""

    def setUp(self):
        self.root = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, self.root)
        shutil.copytree(CORE_TOOLS, os.path.join(self.root, "balka", "tools"))
        write(self.path("docs/product.md"), size=2000)
        write(self.path("docs/behavior.md"), size=6000)
        write(self.path("docs/guides/writing.md"), size=1000)
        write(self.path("features/orders.md"), "# Orders\n")
        write(
            self.path("tools/import_sample.py"),
            '"""FILE - load a sample orders file into the local database\n\nMore.\n"""\n',
        )
        write(self.path("tools/cleanup.py"), "print('clean')\n")
        write(self.path("tools/reset.sh"), "#!/bin/sh\n")

    def path(self, relative):
        return os.path.join(self.root, *relative.split("/"))

    def tree(self, *args):
        return run([os.path.join("balka", "tools", "tree.py")] + list(args), self.root)

    def outline(self, *args):
        return run([os.path.join("balka", "tools", "outline.py")] + list(args), self.root)


class TreeTest(Project):
    def core_tools_lines(self):
        status, out, _ = run([os.path.join(CORE_TOOLS, "tree.py"), CORE_TOOLS], REPO)
        self.assertEqual(status, 0)
        return out.splitlines()[1:]

    def test_documents_with_sizes_then_tools(self):
        status, out, err = self.tree("docs")
        self.assertEqual(status, 0)
        self.assertEqual(err, "")
        lines = out.splitlines()
        self.assertEqual(
            lines[:5],
            ["docs/", "  behavior.md - 6 kB", "  guides/", "    writing.md", "  product.md"],
        )
        tools = self.core_tools_lines()
        self.assertEqual(lines[5:], ["balka/tools/"] + tools + [
            "tools/",
            "  cleanup.py",
            "  import_sample.py FILE - load a sample orders file into the local database",
            "  reset.sh",
        ])

    def test_core_tools_show_their_usage(self):
        lines = self.core_tools_lines()
        self.assertEqual(len(lines), 2)
        self.assertTrue(lines[0].startswith("  outline.py FILE - "))
        self.assertTrue(lines[1].startswith("  tree.py FOLDER - "))

    def test_same_tools_from_another_directory(self):
        _, from_root, _ = self.tree("docs")
        status, out, _ = run([os.path.join("..", "balka", "tools", "tree.py"), "."], self.path("docs"))
        self.assertEqual(status, 0)
        lines = out.splitlines()
        self.assertEqual(lines[0], "./")
        self.assertEqual(lines[1:], from_root.splitlines()[1:])

    def test_tools_already_in_the_tree_appear_once(self):
        shutil.rmtree(self.path("tools"))
        status, out, _ = self.tree("balka")
        self.assertEqual(status, 0)
        lines = out.splitlines()
        self.assertEqual(lines[0], "balka/")
        self.assertIn("  tools/", lines)
        self.assertNotIn("balka/tools/", lines)
        self.assertNotIn("tools/", lines)
        self.assertEqual(sum(1 for line in lines if "tree.py" in line), 1)

    def test_project_tools_folder_itself(self):
        _, out, _ = self.tree("tools")
        lines = out.splitlines()
        self.assertEqual(lines[0], "tools/")
        self.assertEqual(lines.count("tools/"), 1)
        self.assertIn("balka/tools/", lines)

    def test_hidden_files_and_caches_are_left_out(self):
        write(self.path("docs/.DS_Store"), "x")
        write(self.path("docs/guides/.draft.md"), "x")
        write(self.path("tools/__pycache__/cleanup.pyc"), "x")
        _, out, _ = self.tree("docs")
        for name in (".DS_Store", ".draft.md", "__pycache__"):
            self.assertNotIn(name, out)

    def test_size_threshold_and_rounding(self):
        write(self.path("sizes/a.md"), size=4095)
        write(self.path("sizes/b.md"), size=4096)
        write(self.path("sizes/c.md"), size=5632)  # 5.5 kB rounds up
        write(self.path("sizes/d.md"), size=5631)
        write(self.path("sizes/e.txt"), size=9000)
        _, out, _ = self.tree("sizes")
        self.assertEqual(
            out.splitlines()[:6],
            ["sizes/", "  a.md", "  b.md - 4 kB", "  c.md - 6 kB", "  d.md - 5 kB", "  e.txt"],
        )

    def test_script_with_a_broken_or_blank_docstring_shows_its_name(self):
        write(self.path("misc/broken.py"), '"""unclosed\n')
        write(self.path("misc/blank.py"), '"""\n\n"""\n')
        _, out, _ = self.tree("misc")
        self.assertEqual(out.splitlines()[:3], ["misc/", "  blank.py", "  broken.py"])

    @unittest.skipUnless(hasattr(os, "symlink"), "no symlinks")
    def test_dangling_link_shows_its_name(self):
        os.makedirs(self.path("links"))
        try:
            os.symlink("nowhere.md", self.path("links/broken.md"))
        except OSError:
            self.skipTest("cannot create symlinks")
        status, out, _ = self.tree("links")
        self.assertEqual(status, 0)
        self.assertEqual(out.splitlines()[:2], ["links/", "  broken.md"])

    def test_syntax_warnings_stay_quiet(self):
        write(self.path("misc/regex.py"), '"""PATTERN - find numbers"""\nimport re\nre.compile("\\d+")\n')
        status, out, err = self.tree("misc")
        self.assertEqual(status, 0)
        self.assertEqual(err, "")
        self.assertIn("  regex.py PATTERN - find numbers", out.splitlines())

    def test_file_name_that_cannot_be_encoded_does_not_crash(self):
        write(self.path("names/\u6307\u5357.md"), "x")
        status, out = run_encoded([os.path.join("balka", "tools", "tree.py"), "names"], self.root)
        self.assertEqual(status, 0)
        self.assertIn(b"  ??.md", out.splitlines())

    def test_trailing_slash_is_not_doubled(self):
        _, out, _ = self.tree("docs/")
        self.assertEqual(out.splitlines()[0], "docs/")

    def test_no_folder(self):
        status, out, err = self.tree()
        self.assertNotEqual(status, 0)
        self.assertEqual(out, "")
        self.assertIn("folder", err)

    def test_missing_folder(self):
        status, out, err = self.tree("notes")
        self.assertNotEqual(status, 0)
        self.assertEqual(out, "")
        self.assertIn("notes", err)
        self.assertIn("not a folder", err)

    def test_file_is_not_a_folder(self):
        status, out, err = self.tree("docs/product.md")
        self.assertNotEqual(status, 0)
        self.assertEqual(out, "")
        self.assertIn("not a folder", err)


class OutlineTest(Project):
    def test_headings_with_line_ranges(self):
        write(self.path("docs/guide.md"), "# Guide\n\nIntro.\n## Setup\nRun it.\n### Notes\nMore.\n## Use\nDone.\n")
        status, out, err = self.outline("docs/guide.md")
        self.assertEqual(status, 0)
        self.assertEqual(err, "")
        self.assertEqual(out, textwrap.dedent("""\
            # Guide (1-9)
              ## Setup (4-7)
                ### Notes (6-7)
              ## Use (8-9)
            """))

    def test_heading_in_code_block_is_skipped(self):
        write(self.path("docs/guide.md"), "## Install\n```\n# not a heading\n```\n## Upgrade\nDone.\n")
        _, out, _ = self.outline("docs/guide.md")
        self.assertEqual(out, "## Install (1-4)\n## Upgrade (5-6)\n")

    def test_tilde_and_indented_fences(self):
        text = "# A\n  ~~~~\n# no\n  ```\n# still no\n  ~~~~\n## B\n"
        write(self.path("docs/fences.md"), text)
        _, out, _ = self.outline("docs/fences.md")
        self.assertEqual(out, "# A (1-7)\n  ## B (7-7)\n")

    def test_fence_with_info_string_does_not_close(self):
        write(self.path("docs/info.md"), "# A\n```\n```python\n# H\n```\n## B\n")
        _, out, _ = self.outline("docs/info.md")
        self.assertEqual(out, "# A (1-6)\n  ## B (6-6)\n")

    def test_info_string_opens_and_inline_code_does_not(self):
        write(self.path("docs/guide.md"), "# Use\n```markdown\n# Example\n```\n```x``` is inline code\n## Next\n")
        _, out, _ = self.outline("docs/guide.md")
        self.assertEqual(out, "# Use (1-6)\n  ## Next (6-6)\n")

    def test_output_that_cannot_be_encoded_does_not_crash(self):
        write(self.path("docs/u.md"), "# Arrows → and 中\n")
        status, out = run_encoded([os.path.join("balka", "tools", "outline.py"), "docs/u.md"], self.root)
        self.assertEqual(status, 0)
        self.assertEqual(out.strip(), b"# Arrows ? and ? (1-1)")

    def test_byte_order_mark(self):
        with open(self.path("docs/bom.md"), "w", encoding="utf-8-sig") as file:
            file.write("# A\ntext\n")
        _, out, _ = self.outline("docs/bom.md")
        self.assertEqual(out, "# A (1-2)\n")

    def test_not_headings(self):
        write(self.path("docs/plain.md"), "#hashtag\n####### seven\n    # indented code\nText\n")
        status, out, _ = self.outline("docs/plain.md")
        self.assertEqual((status, out), (0, ""))

    def test_level_jump_and_no_trailing_newline(self):
        write(self.path("docs/jump.md"), "intro\n### Deep\ntext\n## Up\nend")
        _, out, _ = self.outline("docs/jump.md")
        self.assertEqual(out, "  ### Deep (2-3)\n## Up (4-5)\n")

    def test_line_numbers_count_newlines_only(self):
        write(self.path("docs/ff.md"), "# A\nform\x0cfeed\n# B\n")
        _, out, _ = self.outline("docs/ff.md")
        self.assertEqual(out, "# A (1-2)\n# B (3-3)\n")

    def test_no_headings(self):
        write(self.path("docs/notes.md"), "Some notes.\nMore notes.\n")
        status, out, err = self.outline("docs/notes.md")
        self.assertEqual((status, out, err), (0, "", ""))

    def test_no_file(self):
        status, out, err = self.outline()
        self.assertNotEqual(status, 0)
        self.assertEqual(out, "")
        self.assertIn("file", err)

    def test_missing_file(self):
        status, out, err = self.outline("docs/missing.md")
        self.assertNotEqual(status, 0)
        self.assertEqual(out, "")
        self.assertIn("docs/missing.md", err)
        self.assertIn("not a file", err)

    def test_folder_is_not_a_file(self):
        status, out, err = self.outline("docs")
        self.assertNotEqual(status, 0)
        self.assertEqual(out, "")
        self.assertIn("docs", err)
        self.assertIn("not a file", err)


if __name__ == "__main__":
    unittest.main()

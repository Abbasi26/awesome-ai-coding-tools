import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from list_lint import added_duplicates, entries


class ListLintTests(unittest.TestCase):
    def test_existing_duplicates_and_reordering_are_allowed(self):
        a = entries("- [a](https://example.test/a)\n- **[b](https://example.test/a)**")
        b = entries("* [b](https://EXAMPLE.test/a)\n+ [a](https://example.test/a)")
        self.assertEqual(added_duplicates(a, b), [])

    def test_new_and_worsening_duplicates_fail(self):
        line = "- [a](https://example.test/a)\n"
        self.assertEqual([(a, b) for _, a, b in added_duplicates(entries(line), entries(line * 2))], [(1, 2)])
        self.assertEqual([(a, b) for _, a, b in added_duplicates(entries(""), entries(line * 2))], [(0, 2)])
        self.assertEqual([(a, b) for _, a, b in added_duplicates(entries(line * 2), entries(line * 3))], [(2, 3)])

    def test_urls_do_not_collapse_queries_fragments_and_paths(self):
        urls = ["https://example.test/a", "https://example.test/a/", "https://example.test/a?q=1",
                "https://example.test/a#help", "https://example.test/A"]
        self.assertEqual(len(entries("\n".join(f"- [a]({url})" for url in urls))), len(urls))

    def test_fenced_examples_toc_and_secondary_links_are_not_entries(self):
        text = ("~~~md\n- [fictional](https://example.test/a)\n~~~~\n"
                "- [ToC](#anchor)\n> - [Quote](https://example.test/a)\n"
                "- **[main](<https://example.test/(a)>)** [secondary](https://other.test)")
        self.assertEqual(list(entries(text)), [("https", "example.test", "/(a)", "", "")])


    def test_bad_input_reports_the_role_without_a_traceback(self):
        script = Path(__file__).with_name("list_lint.py")
        with tempfile.TemporaryDirectory() as work:
            valid = Path(work) / "valid.md"
            valid.write_text("- [a](https://example.test/a)", encoding="utf-8")
            missing = Path(work) / "missing.md"
            invalid = Path(work) / "invalid.md"
            invalid.write_bytes(bytes([255]))
            cases = [
                (missing, valid, "baseline", missing),
                (valid, missing, "candidate", missing),
                (valid, invalid, "candidate", invalid),
            ]
            for baseline, candidate, role, bad_path in cases:
                with self.subTest(role=role, path=bad_path):
                    result = subprocess.run(
                        [sys.executable, str(script), str(baseline), str(candidate)],
                        capture_output=True, text=True, timeout=10,
                    )
                    self.assertEqual(result.returncode, 2)
                    self.assertIn(f"cannot read {role} {bad_path}:", result.stderr)
                    self.assertNotIn("Traceback", result.stderr)
                    self.assertEqual(result.stdout, "")

"""Tests for check_anchors.py, the anchor and locator check of the Phase 2 literature review.

Run with `mise run literature:test`, or `python3 -m unittest discover -s tools/literature`.
"""

import hashlib
import tempfile
import unittest
from pathlib import Path

import check_anchors as ca

SNAPSHOT_MD = """\
# A Title

Intro text with a ligature: eﬃcient and a bidi ‭wrapped‬ word.

1 • A. Author et al.

2.1 Themes in Evaluating Tools The tools that suc- ceeded helped (just) where they were needed.
They used *ubiquitous* *computing* and a [link text](https://example.com).

Paper Title • 2

Second page says “quoted words” here.
"""


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def inventory(md_sha: str, orig_sha: str, rows: list[str], marker: str | None = None) -> str:
    lines = [
        "# Inventory: T-01, test source",
        "",
        f"- Original: `original.pdf`, SHA-256 `{orig_sha}`",
        f"- Markdown: `original.md`, SHA-256 `{md_sha}`, anydoc 0.2.4",
    ]
    if marker is not None:
        lines.append(f"- Page marker: `{marker}`")
    lines += [
        "",
        "| # | Locator | Anchor | Paraphrase | Kind | Source's evidence | Second reader |",
        "|---|---|---|---|---|---|---|",
    ]
    lines += rows
    return "\n".join(lines) + "\n"


MARKER = r"^(?:(\d+) • A\. Author et al\.|Paper Title • (\d+))$"


class Fixture:
    def __init__(self, rows: list[str], marker: str | None = MARKER, md: str = SNAPSHOT_MD, tamper: bool = False):
        self.tmp = tempfile.TemporaryDirectory()
        root = Path(self.tmp.name)
        snap = root / ".literature" / "T-01"
        snap.mkdir(parents=True)
        md_bytes = md.encode()
        orig_bytes = b"%PDF-1.4 fake"
        (snap / "original.md").write_bytes(md_bytes + (b"x" if tamper else b""))
        (snap / "original.pdf").write_bytes(orig_bytes)
        inv_dir = root / "docs" / "fork" / "research" / "literature"
        inv_dir.mkdir(parents=True)
        self.inv = inv_dir / "T-01.md"
        self.inv.write_text(inventory(sha256(md_bytes), sha256(orig_bytes), rows, marker))
        self.snapshots = root / ".literature"

    def check(self, strict: bool = True) -> list[ca.Problem]:
        return ca.check_inventory(self.inv, self.snapshots, strict=strict)

    def close(self) -> None:
        self.tmp.cleanup()


class NormaliseTest(unittest.TestCase):
    def test_removes_bidi_and_zero_width_controls(self):
        self.assertEqual(ca.normalise("a‭b‬​c"), "abc")

    def test_folds_ligatures(self):
        self.assertEqual(ca.normalise("eﬃcient"), "efficient")

    def test_joins_words_split_by_line_end_hyphens(self):
        self.assertEqual(ca.normalise("suc- ceeded"), "succeeded")

    def test_strips_emphasis_underline_and_links(self):
        self.assertEqual(ca.normalise("*a* **b** <u>c</u> [d](https://x)"), "a b c d")

    def test_unifies_quotes_and_collapses_space(self):
        self.assertEqual(ca.normalise("“x”  \n ‘y’"), "\"x\" 'y'")


class AnchorTest(unittest.TestCase):
    def run_rows(self, rows, **kw):
        f = Fixture(rows, **kw)
        try:
            return f.check()
        finally:
            f.close()

    def test_verbatim_anchor_passes(self):
        rows = ['| 1 | p. 1 | "The tools that succeeded helped (just) where they were needed." | x | opinion | none | supported |']
        self.assertEqual(self.run_rows(rows), [])

    def test_anchor_matches_across_markup_and_quotes(self):
        rows = [
            '| 1 | p. 1 | "They used ubiquitous computing and a link text." | x | fact | none | |',
            '| 2 | p. 2 | "Second page says \\"quoted words\\" here." | x | fact | none | |',
        ]
        self.assertEqual(self.run_rows(rows), [])

    def test_missing_anchor_fails(self):
        rows = ['| 1 | p. 1 | "The tools that failed helped nowhere." | x | opinion | none | |']
        problems = self.run_rows(rows)
        self.assertEqual([p.kind for p in problems], ["anchor-not-found"])
        self.assertEqual(problems[0].row, 1)

    def test_anchor_on_wrong_page_fails(self):
        rows = ['| 1 | p. 2 | "The tools that succeeded helped (just) where they were needed." | x | opinion | none | |']
        self.assertEqual([p.kind for p in self.run_rows(rows)], ["wrong-page"])

    def test_page_range_accepts_either_page(self):
        rows = ['| 1 | pp. 1–2 | "Second page says" | x | fact | none | |']
        self.assertEqual(self.run_rows(rows), [])

    def test_text_before_first_marker_is_the_page_before_it(self):
        rows = ['| 1 | p. 0 | "Intro text with a ligature: efficient" | x | fact | none | |']
        self.assertEqual(self.run_rows(rows), [])

    def test_text_between_markers_that_skip_pages_belongs_to_each_skipped_page(self):
        # anydoc drops some running heads: after the head of page 1 the next one is page 3,
        # so the text between them is on page 1 or 2, and either locator is accepted.
        md = "1 • A. Author et al.\n\nEarly words.\n\nLate words.\n\n3 • A. Author et al.\n\nThird page.\n"
        ok = [
            '| 1 | p. 2 | "Late words." | x | fact | none | |',
            '| 2 | p. 1 | "Early words." | x | fact | none | |',
            '| 3 | pp. 1–2 | "Late words." | x | fact | none | |',
            '| 4 | p. 3 | "Third page." | x | fact | none | |',
        ]
        self.assertEqual(self.run_rows(ok, md=md), [])
        bad = ['| 1 | p. 3 | "Late words." | x | fact | none | |']
        self.assertEqual([p.kind for p in self.run_rows(bad, md=md)], ["wrong-page"])

    def test_section_locator_must_exist(self):
        ok = ['| 1 | § 2.1 Themes in Evaluating Tools | "where they were needed" | x | fact | none | |']
        bad = ['| 1 | § 3.4 Nothing Like This | "where they were needed" | x | fact | none | |']
        self.assertEqual(self.run_rows(ok), [])
        self.assertEqual([p.kind for p in self.run_rows(bad)], ["section-not-found"])

    def test_introduction_locator_needs_the_anchor_before_the_first_heading(self):
        md = "Opening words before any heading.\n\n# First Heading\n\nBody words.\n"
        ok = ['| 1 | § (introduction) | "Opening words before any heading." | x | fact | none | |']
        bad = ['| 1 | § (introduction) | "Body words." | x | fact | none | |']
        self.assertEqual(self.run_rows(ok, marker=None, md=md), [])
        self.assertEqual([p.kind for p in self.run_rows(bad, marker=None, md=md)], ["not-in-introduction"])

    def test_page_locator_without_marker_fails(self):
        rows = ['| 1 | p. 1 | "where they were needed" | x | fact | none | |']
        self.assertEqual([p.kind for p in self.run_rows(rows, marker=None)], ["no-page-marker"])

    def test_overlong_anchor_fails(self):
        long = "word " * 80
        rows = [f'| 1 | § A Title | "{long.strip()}" | x | fact | none | |']
        kinds = [p.kind for p in self.run_rows(rows)]
        self.assertIn("anchor-too-long", kinds)

    def test_empty_anchor_fails(self):
        rows = ['| 1 | p. 1 | | x | fact | none | |']
        self.assertEqual([p.kind for p in self.run_rows(rows)], ["anchor-missing"])


class SnapshotTest(unittest.TestCase):
    def test_changed_markdown_fails_hash_check(self):
        f = Fixture(['| 1 | p. 1 | "where they were needed" | x | fact | none | |'], tamper=True)
        try:
            self.assertEqual([p.kind for p in f.check()], ["hash-mismatch"])
        finally:
            f.close()

    def test_missing_snapshot_fails_only_when_strict(self):
        f = Fixture(['| 1 | p. 1 | "where they were needed" | x | fact | none | |'])
        try:
            for p in (f.snapshots / "T-01").iterdir():
                p.unlink()
            (f.snapshots / "T-01").rmdir()
            self.assertEqual([p.kind for p in f.check(strict=True)], ["snapshot-missing"])
            self.assertEqual(f.check(strict=False), [])
        finally:
            f.close()


if __name__ == "__main__":
    unittest.main()

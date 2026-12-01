"""Check the per-source inventories of the Phase 2 literature review against their snapshots.

Reading method step 8 (docs/fork/research/phase-2-plan.md#reading-method): every anchor must occur
verbatim, after normalisation, in the snapshot's Markdown, and every locator must exist. The snapshot
files must have the SHA-256 the inventory records.

Usage: python3 tools/literature/check_anchors.py [--strict] [INVENTORY.md ...]
Without arguments it checks docs/fork/research/literature/*.md. Without --strict, an inventory whose
snapshot is not on this machine is skipped (snapshots are never committed).
"""

from __future__ import annotations

import argparse
import hashlib
import re
import sys
import unicodedata
from dataclasses import dataclass
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
INVENTORIES = REPO / "docs" / "fork" / "research" / "literature"
SNAPSHOTS = REPO / ".literature"
MAX_ANCHOR_CHARS = 300
# The section locator for text before the first heading of a source that has no title heading.
INTRODUCTION = "(introduction)"
_HEADING = re.compile(r"^#{1,6}\s", re.M)

# Bidirectional controls, zero-width characters, the soft hyphen, and the byte-order mark.
_CONTROLS = re.compile("[­؜​-‏‪-‮⁠-⁤⁦-⁩﻿]")
_QUOTES = str.maketrans({"‘": "'", "’": "'", "‚": "'", "‛": "'",
                         "“": '"', "”": '"', "„": '"', "‟": '"'})
_LINK = re.compile(r"\[([^\]]*)\]\([^)]*\)")
_TAGS = re.compile(r"</?u>")
_EMPHASIS = re.compile(r"\*+")
_HYPHEN_BREAK = re.compile(r"(\w)- (\w)")
_SPACE = re.compile(r"\s+")


def normalise(text: str) -> str:
    """Reduce text to the form anchors are compared in. Applied to both anchor and snapshot."""
    text = unicodedata.normalize("NFKC", text)
    text = _CONTROLS.sub("", text)
    text = text.translate(_QUOTES)
    text = _LINK.sub(r"\1", text)
    text = _TAGS.sub("", text)
    text = _EMPHASIS.sub("", text)
    text = _SPACE.sub(" ", text)
    text = _HYPHEN_BREAK.sub(r"\1\2", text)
    return text.strip()


@dataclass(frozen=True)
class Problem:
    inventory: Path
    row: int | None
    kind: str
    detail: str

    def __str__(self) -> str:
        where = f"{self.inventory}" + (f" row {self.row}" if self.row is not None else "")
        return f"{where}: {self.kind}: {self.detail}"


@dataclass(frozen=True)
class Header:
    files: dict[str, str]  # file name -> recorded SHA-256
    markdown: str | None
    page_marker: re.Pattern[str] | None


_FILE_LINE = re.compile(r"^- (Original|Markdown): `([^`]+)`, SHA-256 `([0-9a-f]{64})`", re.M)
_MARKER_LINE = re.compile(r"^- Page marker: `(.+)`\s*$", re.M)


def parse_header(text: str) -> Header:
    files: dict[str, str] = {}
    markdown = None
    for kind, name, digest in _FILE_LINE.findall(text):
        files[name] = digest
        if kind == "Markdown":
            markdown = name
    m = _MARKER_LINE.search(text)
    marker = re.compile(m.group(1), re.M) if m else None
    return Header(files, markdown, marker)


def split_cells(line: str) -> list[str]:
    """Split a Markdown table row into cells, honouring escaped pipes."""
    body = line.strip()
    if body.startswith("|"):
        body = body[1:]
    if body.endswith("|") and not body.endswith("\\|"):
        body = body[:-1]
    cells = re.split(r"(?<!\\)\|", body)
    return [c.strip().replace("\\|", "|") for c in cells]


@dataclass(frozen=True)
class Row:
    number: int
    locator: str
    anchor: str


def parse_rows(text: str) -> list[Row]:
    rows = []
    header_seen = False
    for line in text.splitlines():
        if not line.lstrip().startswith("|"):
            header_seen = False
            continue
        cells = split_cells(line)
        if cells and cells[0] == "#" and len(cells) > 2 and cells[1] == "Locator":
            header_seen = True
            continue
        if not header_seen or set("".join(cells)) <= set("-: "):
            continue
        if not cells[0].isdigit() or len(cells) < 3:
            continue
        anchor = cells[2].replace('\\"', '"')
        if len(anchor) >= 2 and anchor[0] in "\"“" and anchor[-1] in "\"”":
            anchor = anchor[1:-1]
        rows.append(Row(int(cells[0]), cells[1], anchor))
    return rows


class Snapshot:
    """The normalised Markdown of one snapshot, with page boundaries when a marker is known."""

    def __init__(self, raw: str, marker: re.Pattern[str] | None):
        self.text = ""
        # The text before the first Markdown heading, for the locator `§ (introduction)`.
        first_heading = _HEADING.search(raw)
        self.introduction = normalise(raw[:first_heading.start()] if first_heading else raw)
        # (start, end, pages) in self.text. A segment runs from one running head to the next. When
        # the converter dropped heads in between (the next head is page N + 2 or later), the segment
        # may hold text of every page up to the next head, so it belongs to all of them.
        self.pages: list[tuple[int, int, frozenset[int]]] = []
        segments: list[tuple[int | None, str]] = []
        if marker is None:
            segments.append((None, raw))
        else:
            last = 0
            current: int | None = None
            for m in marker.finditer(raw):
                segments.append((current, raw[last:m.start()]))
                current = int(next(g for g in m.groups() if g is not None))
                last = m.end()
            segments.append((current, raw[last:]))
            first = next((p for p, _ in segments if p is not None), None)
            if first is not None:
                segments = [(first - 1 if p is None else p, s) for p, s in segments]
        heads = [p for p, _ in segments]
        for index, (page, segment) in enumerate(segments):
            piece = normalise(segment)
            if not piece:
                continue
            if self.text:
                self.text += " "
            start = len(self.text)
            self.text += piece
            if page is not None:
                following = heads[index + 1] if index + 1 < len(heads) else None
                last_page = following - 1 if following is not None and following > page else page
                self.pages.append((start, len(self.text), frozenset(range(page, last_page + 1))))

    def pages_of(self, start: int, end: int) -> set[int]:
        return {p for s, e, ps in self.pages if s < end and start < e for p in ps}


_PAGES = re.compile(r"^pp?\.\s*(\d+)(?:\s*[-–]\s*(\d+))?")
_SECTION = re.compile(r"^§\s*(.+)$")


def check_inventory(inventory: Path, snapshots: Path = SNAPSHOTS, strict: bool = False) -> list[Problem]:
    text = inventory.read_text(encoding="utf-8")
    source_id = inventory.stem
    folder = snapshots / source_id
    header = parse_header(text)
    problems: list[Problem] = []

    def problem(row: int | None, kind: str, detail: str) -> None:
        problems.append(Problem(inventory, row, kind, detail))

    if not folder.is_dir():
        if strict:
            problem(None, "snapshot-missing", f"{folder} does not exist")
        return problems
    if header.markdown is None:
        problem(None, "header", "no '- Markdown: `file`, SHA-256 `…`' line")
        return problems
    for name, digest in header.files.items():
        path = folder / name
        if not path.is_file():
            problem(None, "snapshot-missing", f"{path} does not exist")
            continue
        actual = hashlib.sha256(path.read_bytes()).hexdigest()
        if actual != digest:
            problem(None, "hash-mismatch", f"{path}: recorded {digest}, found {actual}")
    if problems:
        return problems

    snap = Snapshot((folder / header.markdown).read_text(encoding="utf-8"), header.page_marker)
    for row in parse_rows(text):
        anchor = normalise(row.anchor)
        if not anchor:
            problem(row.number, "anchor-missing", "the anchor cell is empty")
            continue
        if len(anchor) > MAX_ANCHOR_CHARS:
            problem(row.number, "anchor-too-long", f"{len(anchor)} characters, at most {MAX_ANCHOR_CHARS}")
        starts = [m.start() for m in re.finditer(re.escape(anchor), snap.text)]
        if not starts:
            problem(row.number, "anchor-not-found", anchor[:80])
            continue
        locator = row.locator.strip()
        pm = _PAGES.match(locator)
        sm = _SECTION.match(locator)
        if pm:
            if header.page_marker is None:
                problem(row.number, "no-page-marker", "a page locator needs a '- Page marker:' line")
                continue
            low = int(pm.group(1))
            high = int(pm.group(2) or low)
            wanted = set(range(low, high + 1))
            if not any(snap.pages_of(s, s + len(anchor)) & wanted for s in starts):
                found = sorted(set().union(*(snap.pages_of(s, s + len(anchor)) for s in starts)))
                problem(row.number, "wrong-page", f"locator {locator}, anchor on page {found}")
        elif sm and sm.group(1).strip() == INTRODUCTION:
            if anchor not in snap.introduction:
                problem(row.number, "not-in-introduction", "the anchor is not before the first heading")
        elif sm:
            if normalise(sm.group(1)) not in snap.text:
                problem(row.number, "section-not-found", sm.group(1))
        elif not re.match(r"^\d{1,2}:\d{2}(:\d{2})?$", locator):
            problem(row.number, "locator-format",
                    f"{locator!r}: use 'p. N', 'pp. N–M', '§ heading', '§ (introduction)', or 'mm:ss'")
    return problems


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--strict", action="store_true", help="fail when a snapshot is missing")
    parser.add_argument("inventories", nargs="*", type=Path)
    args = parser.parse_args(argv)
    paths = args.inventories or sorted(INVENTORIES.glob("*.md"))
    problems = [p for path in paths for p in check_inventory(path, strict=args.strict)]
    for p in problems:
        print(p, file=sys.stderr)
    print(f"{len(paths)} inventories checked, {len(problems)} problems", file=sys.stderr)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

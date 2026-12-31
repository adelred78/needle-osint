#!/usr/bin/env python3
"""Check that the case file still holds together.

Usage: python3 scripts/verify_evidence.py [folder]

1. Every capture listed in evidence/index.md exists and matches its SHA-256.
2. No capture sits in the folder without being listed.
3. Every J (log entry) and P (capture) quoted in the documents exists.
4. Every relative link in the Markdown files points to a real file.

Standard library only. Exit code 0 when everything is consistent, 1 otherwise.
"""
import hashlib
import re
import sys
from pathlib import Path
from urllib.parse import unquote

ROW = re.compile(r"^\| (P\d{3}) \| \[([^\]]+)\]\([^)]+\) .*`([0-9a-f]{64})`", re.M)
ENTRY = re.compile(r"^\| (\d+) \| ", re.M)
LINK = re.compile(r"\]\((?!https?://|#|mailto:)([^)#\s]+)")
# "J97", "J10–11", "J1–2, J5" and "P066–069" are all used in the report.
REFERENCE = re.compile(r"\b([JP])(\d{1,3})(?:[–-]([JP]?)(\d{1,3}))?")
# Numbers kept on purpose after the scope review: see notes/exclusions.md.
WITHDRAWN = {"J": {55, 56, 77, 90, 91}, "P": {39, 64}}


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def references(text):
    """Yield (kind, number) for each reference, with ranges expanded."""
    for kind, first, _, last in REFERENCE.findall(text):
        first, last = int(first), int(last or first)
        yield from ((kind, n) for n in range(first, max(first, last) + 1))


def check(root):
    """Return (problems, counts) for the case file stored in `root`."""
    root = Path(root)
    problems = []
    captures = root / "evidence" / "captures"
    rows = ROW.findall((root / "evidence" / "index.md").read_text(encoding="utf-8"))

    for number, name, expected in rows:
        path = captures / name
        if not path.is_file():
            problems.append(f"{number}: {name} is missing")
        elif digest(path) != expected:
            problems.append(f"{number}: {name} was changed (SHA-256 differs)")

    listed = {name for _, name, _ in rows}
    for path in sorted(captures.glob("*.png")):
        if path.name not in listed:
            problems.append(f"{path.name} is not listed in the index")

    journal = (root / "notes" / "journal.md").read_text(encoding="utf-8")
    known = {
        "J": {int(n) for n in ENTRY.findall(journal)},
        "P": {int(number[1:]) for number, _, _ in rows},
    }
    quoted = links = 0
    for document in sorted(root.rglob("*.md")):
        text = document.read_text(encoding="utf-8")
        where = document.relative_to(root)
        for kind, number in references(re.sub(r"\]\([^)]*\)|`[^`]*`", "]", text)):
            quoted += 1
            if number not in known[kind] | WITHDRAWN[kind]:
                problems.append(f"{where}: {kind}{number} does not exist")
        for target in LINK.findall(text):
            links += 1
            if not (document.parent / unquote(target)).exists():
                problems.append(f"{where}: broken link to {target}")

    counts = {"captures": len(rows), "entries": len(known["J"]), "references": quoted, "links": links}
    return list(dict.fromkeys(problems)), counts


def main():
    root = sys.argv[1] if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent
    problems, counts = check(root)
    print(f"{counts['captures']} captures, {counts['entries']} log entries, "
          f"{counts['references']} references and {counts['links']} links checked")
    for problem in problems:
        print(f"  - {problem}")
    print("OK: the case file is consistent." if not problems else f"{len(problems)} problem(s) found.")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())

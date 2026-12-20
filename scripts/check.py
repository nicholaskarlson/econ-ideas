"""Check the data files. Python 3.9 or later; nothing to install.

    python3 scripts/check.py

Every figure must have a value, a unit, a date, a source, a web address
and the date it was read; every statement in the codebook must have a
school, a work to check it against and a status. A problem is printed and
the program exits with status 1.
"""

from __future__ import annotations

import csv
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
STATUSES = {"draft", "checked", "final"}
SCHOOLS = {
    "All schools (control)",
    "Public backstop",
    "Free banking and private order",
    "Monetarist",
    "Keynesian",
    "Austrian",
    "Public choice",
    "Modern Monetary Theory",
}


def rows(name: str) -> tuple[list[str], list[dict[str, str]]]:
    with (ROOT / "data" / name).open(encoding="utf-8", newline="") as fh:
        reader = csv.DictReader(fh)
        return list(reader.fieldnames or []), list(reader)


def check_frames() -> list[str]:
    out = []
    cols, data = rows("frames.csv")
    need = ["key", "group", "value", "unit", "as_of", "source", "url", "read"]
    if cols != need:
        return [f"frames.csv: columns are {cols}, expected {need}"]
    seen = set()
    for i, r in enumerate(data, start=2):
        where = f"frames.csv line {i}"
        if r["key"] in seen:
            out.append(f"{where}: key {r['key']!r} is used twice")
        seen.add(r["key"])
        for c in need:
            if not (r[c] or "").strip():
                out.append(f"{where}: {c} is empty")
        try:
            float(r["value"])
        except ValueError:
            out.append(f"{where}: value {r['value']!r} is not a number")
        if not r["url"].startswith("https://"):
            out.append(f"{where}: url should start with https://")
        if not DATE.match(r["read"]):
            out.append(f"{where}: read {r['read']!r} is not a date like 2026-12-20")
    return out


def check_codebook() -> list[str]:
    out = []
    cols, data = rows("codebook.csv")
    need = ["id", "school", "statement", "check_against", "status"]
    if cols != need:
        return [f"codebook.csv: columns are {cols}, expected {need}"]
    seen = set()
    for i, r in enumerate(data, start=2):
        where = f"codebook.csv line {i}"
        if r["id"] in seen:
            out.append(f"{where}: id {r['id']!r} is used twice")
        seen.add(r["id"])
        for c in need:
            if not (r[c] or "").strip():
                out.append(f"{where}: {c} is empty")
        if r["school"] not in SCHOOLS:
            out.append(f"{where}: school {r['school']!r} is not one of the series' schools")
        if r["status"] not in STATUSES:
            out.append(f"{where}: status {r['status']!r} is not one of {sorted(STATUSES)}")
    for school in SCHOOLS - {"All schools (control)"}:
        if sum(r["school"] == school for r in data) < 2:
            out.append(f"codebook.csv: {school} has fewer than two statements")
    return out


def main() -> int:
    problems = check_frames() + check_codebook()
    for p in problems:
        print(f"PROBLEM: {p}")
    if problems:
        return 1
    print("ECON_IDEAS_CHECK_OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())

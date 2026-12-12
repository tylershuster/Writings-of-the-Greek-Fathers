#!/usr/bin/env python3
"""Record in pages.tsv which pages of each scan have a machine transcription.

Run from the repository root:  python3 tools/update_page_table.py
tools/transcribe_page.py runs it after each stage.

The transcriptions sit in scans/, which git ignores; pages.tsv is the committed
record of them, which the contents page reads. A page is "read" when the reading
model has transcribed it (nPAGE-read.txt) and "corrected" when the correcting
model has made the draft (nPAGE-greek.txt). Rows are only added or advanced,
never removed, so the table survives a checkout without scans/.
"""
import csv
from pathlib import Path

import plates

TABLE_PATH = Path("pages.tsv")
COLUMNS = ["scan_identifier", "scan_page", "volume", "greek_column", "transcription"]
STAGES = ["read", "corrected"]
STAGE_FILES = {"read": "read.txt", "corrected": "greek.txt"}


def read_table():
    if not TABLE_PATH.exists():
        return {}
    with TABLE_PATH.open(encoding="utf-8", newline="") as table_file:
        return {(row["scan_identifier"], int(row["scan_page"])): row for row in csv.DictReader(table_file, delimiter="\t")}


def update():
    rows = read_table()
    for identifier in plates.SCANS:
        directory = Path("scans") / identifier
        if not directory.is_dir():
            continue
        for stage in STAGES:
            for path in directory.glob(f"n*-{STAGE_FILES[stage]}"):
                page = int(path.name[1:].split("-")[0])
                location = plates.greek_column_of_page(identifier, page)
                if location is None:
                    continue
                existing = rows.get((identifier, page))
                if existing and STAGES.index(existing["transcription"]) >= STAGES.index(stage):
                    continue
                rows[(identifier, page)] = {
                    "scan_identifier": identifier,
                    "scan_page": str(page),
                    "volume": str(location[0]),
                    "greek_column": str(location[1]),
                    "transcription": stage,
                }
    with TABLE_PATH.open("w", encoding="utf-8", newline="") as table_file:
        writer = csv.DictWriter(table_file, COLUMNS, delimiter="\t", lineterminator="\n")
        writer.writeheader()
        for key in sorted(rows):
            writer.writerow(rows[key])
    return len(rows)


def main():
    print(f"pages.tsv written, {update()} pages")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Check the survey of existing English translations and rebuild its CSV download.

Reads existing-translations/volumes.json, refuses it if any record breaks the
rules in existing-translations/AGENTS.md, rewrites it in canonical form, and
writes existing-translations/existing-translations.csv.
Run from the repository root:  python3 tools/build_existing_translations.py
"""
import csv
import datetime
import json
import re
import sys
from collections import Counter

VOLUMES_PATH = "existing-translations/volumes.json"
CSV_PATH = "existing-translations/existing-translations.csv"

FIELDS = ["volume", "status", "confidence", "self_published", "checked", "authors", "contents", "translated", "untranslated", "sources", "notes"]
TEXT_FIELDS = ["contents", "translated", "untranslated", "notes"]
STATUSES = ["mostly", "partial", "little", "none"]
CONFIDENCES = ["high", "medium", "low"]
VOLUME_PARTS = {16: "abc", 86: "ab", 87: "abc"}
EXPECTED_VOLUMES = [f"{number}{part}" for number in range(1, 162) for part in VOLUME_PARTS.get(number, [""])]
# A record checked after this date must cite a source for every translation it lists.
SOURCES_REQUIRED_AFTER = "2026-12-03"
WEB_ADDRESS_PATTERN = re.compile(r"^https?://\S+$")


def volume_sort_key(volume):
    match = re.fullmatch(r"(\d+)([a-c]?)", volume)
    return (int(match[1]), match[2])


def find_errors(records):
    if not isinstance(records, list):
        return ["the file must hold a JSON array"]
    errors = []
    volume_counts = Counter(record.get("volume") for record in records if isinstance(record, dict))
    for volume, count in volume_counts.items():
        if count > 1:
            errors.append(f"volume {volume}: appears {count} times")
    missing_volumes = [volume for volume in EXPECTED_VOLUMES if volume not in volume_counts]
    unknown_volumes = [str(volume) for volume in volume_counts if volume not in EXPECTED_VOLUMES]
    if missing_volumes:
        errors.append("missing volumes: " + ", ".join(missing_volumes))
    if unknown_volumes:
        errors.append("unknown volumes: " + ", ".join(unknown_volumes))

    for position, record in enumerate(records):
        if not isinstance(record, dict):
            errors.append(f"record {position}: not an object")
            continue
        label = f"volume {record.get('volume', f'at position {position}')}"
        for field in sorted(set(FIELDS) - set(record)):
            errors.append(f"{label}: missing field {field!r}")
        for field in sorted(set(record) - set(FIELDS)):
            errors.append(f"{label}: unknown field {field!r}")
        if record.get("status") not in STATUSES:
            errors.append(f"{label}: status must be one of {', '.join(STATUSES)}")
        if record.get("confidence") not in CONFIDENCES:
            errors.append(f"{label}: confidence must be one of {', '.join(CONFIDENCES)}")
        if not isinstance(record.get("self_published"), bool):
            errors.append(f"{label}: self_published must be true or false")
        for field in TEXT_FIELDS:
            if not isinstance(record.get(field), str):
                errors.append(f"{label}: {field} must be a string")
        if not record.get("contents"):
            errors.append(f"{label}: contents is empty")
        authors = record.get("authors")
        if not (isinstance(authors, list) and authors and all(isinstance(author, str) and author.strip() for author in authors)):
            errors.append(f"{label}: authors must be a non-empty list of names")
        sources = record.get("sources")
        if not (isinstance(sources, list) and all(isinstance(source, str) and WEB_ADDRESS_PATTERN.match(source) for source in sources)):
            errors.append(f"{label}: sources must be a list of http or https addresses")
            sources = []
        checked = record.get("checked")
        try:
            datetime.date.fromisoformat(checked)
        except (TypeError, ValueError):
            errors.append(f"{label}: checked must be a date written like 2026-12-03")
        else:
            if checked > SOURCES_REQUIRED_AFTER and record.get("translated") and not sources:
                errors.append(f"{label}: checked after {SOURCES_REQUIRED_AFTER} and lists translations, but cites no sources")
        if record.get("status") == "none" and record.get("translated"):
            errors.append(f"{label}: status is none but translated is not empty")
    return errors


def main():
    try:
        records = json.load(open(VOLUMES_PATH, encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as error:
        sys.exit(f"{VOLUMES_PATH}: {error}")

    errors = find_errors(records)
    if errors:
        print(f"{len(errors)} errors in {VOLUMES_PATH}:", file=sys.stderr)
        for error in errors:
            print("  " + error, file=sys.stderr)
        sys.exit(1)

    records = sorted(({field: record[field] for field in FIELDS} for record in records), key=lambda record: volume_sort_key(record["volume"]))
    for record in records:
        record["sources"] = list(dict.fromkeys(record["sources"]))
    open(VOLUMES_PATH, "w", encoding="utf-8").write(json.dumps(records, ensure_ascii=False, indent=2) + "\n")

    with open(CSV_PATH, "w", encoding="utf-8", newline="") as csv_file:
        writer = csv.writer(csv_file)
        writer.writerow(FIELDS)
        for record in records:
            row = dict(record)
            row["authors"] = "; ".join(record["authors"])
            row["sources"] = " ".join(record["sources"])
            row["self_published"] = "yes" if record["self_published"] else "no"
            writer.writerow([row[field] for field in FIELDS])

    status_counts = Counter(record["status"] for record in records)
    confidence_counts = Counter(record["confidence"] for record in records)
    print(
        f"{len(records)} volumes checked; "
        + ", ".join(f"{status} {status_counts[status]}" for status in STATUSES)
        + "; confidence "
        + ", ".join(f"{confidence} {confidence_counts[confidence]}" for confidence in CONFIDENCES)
        + f"; {sum(bool(record['sources']) for record in records)} with sources"
    )


if __name__ == "__main__":
    main()

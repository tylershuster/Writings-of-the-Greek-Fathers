#!/usr/bin/env python3
"""Write site/, the files published at z.fust.us/writings-of-the-greek-fathers.

Copies the contents page, the chapters, the survey and the files they link to, and adds to each chapter the
script and stylesheet of the column for the reader's own translation, which needs the Worker in cloudflare/.
The chapter files themselves are left as they are.
Run from the repository root:  python3 tools/build_site.py
"""
import glob
import hashlib
import os
import shutil

SITE_DIRECTORY = "site"
COPIED_FILES = [
    "index.html",
    "style.css",
    "scans.js",
    "existing-translations/index.html",
    "existing-translations/existing-translations.csv",
    "existing-translations/volumes.json",
]
CHAPTER_PATTERN = "*/*/book-[0-9][0-9]/chapter-[0-9][0-9].html"
COLUMN_STYLESHEET = "cloudflare/own-translations.css"
COLUMN_SCRIPT = "cloudflare/own-translations.js"


def copy(source_path, site_path):
    destination = os.path.join(SITE_DIRECTORY, site_path)
    os.makedirs(os.path.dirname(destination), exist_ok=True)
    shutil.copyfile(source_path, destination)


def versioned_name(path):
    """The file's name with a version taken from its content, as tools/update_stylesheet_version.py stamps it."""
    with open(path, "rb") as linked_file:
        return f"{os.path.basename(path)}?version={hashlib.sha256(linked_file.read()).hexdigest()[:12]}"


def main():
    shutil.rmtree(SITE_DIRECTORY, ignore_errors=True)
    for path in COPIED_FILES:
        copy(path, path)
    for path in (COLUMN_STYLESHEET, COLUMN_SCRIPT):
        copy(path, os.path.basename(path))
    column_links = (
        f'<link rel="stylesheet" href="../../../{versioned_name(COLUMN_STYLESHEET)}">\n'
        f'<script src="../../../{versioned_name(COLUMN_SCRIPT)}" defer></script>\n</head>'
    )
    chapter_paths = sorted(glob.glob(CHAPTER_PATTERN))
    for path in chapter_paths:
        with open(path, encoding="utf-8") as chapter:
            text = chapter.read()
        if text.count("</head>") != 1:
            raise SystemExit(f"{path}: expected exactly one </head>")
        destination = os.path.join(SITE_DIRECTORY, path)
        os.makedirs(os.path.dirname(destination), exist_ok=True)
        with open(destination, "w", encoding="utf-8") as published:
            published.write(text.replace("</head>", column_links))
    print(f"{SITE_DIRECTORY}/ written, {len(chapter_paths)} chapters")


if __name__ == "__main__":
    main()

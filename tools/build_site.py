#!/usr/bin/env python3
"""Write site/, the files published at z.fust.us/writings-of-the-greek-fathers.

Copies the contents page, the chapters, the survey and the files they link to, writes words.json, the word
index of the work, and adds to each chapter the script and stylesheet of the study view, in which the reader
writes their own translation. The study view needs the Worker in cloudflare/.
The chapter files themselves are left as they are.
Run from the repository root:  python3 tools/build_site.py
"""
import glob
import hashlib
import json
import os
import shutil

from build_word_index import build_word_index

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
STUDY_STYLESHEET = "cloudflare/study.css"
STUDY_SCRIPT = "cloudflare/study.js"
WORD_INDEX = "words.json"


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
    for path in (STUDY_STYLESHEET, STUDY_SCRIPT):
        copy(path, os.path.basename(path))
    study_links = (
        f'<link rel="stylesheet" href="../../../{versioned_name(STUDY_STYLESHEET)}">\n'
        f'<script src="../../../{versioned_name(STUDY_SCRIPT)}" defer></script>\n</head>'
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
            published.write(text.replace("</head>", study_links))
    with open(os.path.join(SITE_DIRECTORY, WORD_INDEX), "w", encoding="utf-8") as word_index:
        json.dump(build_word_index(chapter_paths), word_index, ensure_ascii=False, separators=(",", ":"))
    print(f"{SITE_DIRECTORY}/ written, {len(chapter_paths)} chapters")


if __name__ == "__main__":
    main()

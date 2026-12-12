#!/usr/bin/env python3
"""Stamp every HTML file's links to style.css and scans.js with a version taken from each file.

A page and a stylesheet or script cached from different commits can then never be paired.
Run from the repository root:  python3 tools/update_stylesheet_version.py
"""
import glob
import hashlib
import re

LINKED_FILES = {
    "style.css": re.compile(r'(href="(?:\.\./)*style\.css)(?:\?version=[0-9a-f]+)?"'),
    "scans.js": re.compile(r'(src="(?:\.\./)*scans\.js)(?:\?version=[0-9a-f]+)?"'),
}


def versions():
    return {path: hashlib.sha256(open(path, "rb").read()).hexdigest()[:12] for path in LINKED_FILES}


def stamp(text):
    """The page's text with its links to style.css and scans.js stamped. The page builders call this, so a
    page they write is already stamped."""
    for path, version in versions().items():
        text = LINKED_FILES[path].sub(rf'\1?version={version}"', text)
    return text


def main():
    changed_count = 0
    for html_path in ["index.html"] + sorted(glob.glob("*/*/book-[0-9][0-9]/chapter-[0-9][0-9].html")):
        original_text = open(html_path, encoding="utf-8").read()
        stamped_text = stamp(original_text)
        if stamped_text != original_text:
            open(html_path, "w", encoding="utf-8").write(stamped_text)
            changed_count += 1
    described = "; ".join(f"{path} version {version}" for path, version in versions().items())
    print(f"{described}; {changed_count} files updated")


if __name__ == "__main__":
    main()

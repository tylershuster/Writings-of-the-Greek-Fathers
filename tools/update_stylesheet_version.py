#!/usr/bin/env python3
"""Stamp every HTML file's stylesheet link with a version taken from style.css.

A page and a stylesheet cached from different commits can then never be paired.
Run from the repository root:  python3 tools/update_stylesheet_version.py
"""
import glob
import hashlib
import re

LINK_PATTERN = re.compile(r'(href="(?:\.\./)*style\.css)(?:\?version=[0-9a-f]+)?"')


def main():
    version = hashlib.sha256(open("style.css", "rb").read()).hexdigest()[:12]
    changed_count = 0
    for html_path in ["index.html"] + sorted(glob.glob("*/*/book-[0-9][0-9]/chapter-[0-9][0-9].html")):
        original_text = open(html_path, encoding="utf-8").read()
        stamped_text = LINK_PATTERN.sub(rf'\1?version={version}"', original_text)
        if stamped_text != original_text:
            open(html_path, "w", encoding="utf-8").write(stamped_text)
            changed_count += 1
    print(f"stylesheet version {version}; {changed_count} files updated")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Rebuild index.html from the chapter files under he/.

Run from the repository root:  python3 tools/build_index.py
"""
import collections, glob, html, re

ORDER = ["transcribed", "segmented", "annotated", "drafted", "checked", "revised", "final"]
WORKS = [("he", "Nikephoros Kallistos Xanthopoulos, <cite>Ecclesiastical History</cite>", "Patrologia Graeca 145-147")]

def chapter(path):
    t = open(path, encoding="utf-8").read()
    ids = re.findall(r'<section class="s" id="([^"]+)" data-pg="([^"]+)"', t)
    st = collections.Counter(re.findall(r'data-status="([^"]+)"', t))
    return dict(path=path, n=len(ids), pg=(ids[0][1], ids[-1][1]) if ids else ("", ""),
                status=st, partial="This file is incomplete" in t)

rows = []
for d, title, pg in WORKS:
    rows.append(f"<h2>{title}</h2>\n<p class=\"meta\">{pg}</p>")
    files = sorted(glob.glob(f"{d}/[0-9][0-9]/[0-9][0-9].html"))
    if not files:
        rows.append("<p>Nothing yet.</p>")
        continue
    rows.append("<table>\n<thead><tr><th>Book</th><th>Chapter</th><th>PG columns</th>"
                "<th>Sentences</th><th>Read by a person</th><th>Machine draft only</th><th>Note</th></tr></thead>\n<tbody>")
    for f in files:
        c = chapter(f)
        b, ch = re.search(r"/(\d\d)/(\d\d)\.html", f).groups()
        human = c["status"]["revised"] + c["status"]["final"]
        machine = c["n"] - human
        note = "chapter not yet complete" if c["partial"] else ""
        rows.append(f"<tr><td>{int(b)}</td><td><a href=\"{html.escape(f)}\">{int(ch)}</a></td>"
                    f"<td>{c['pg'][0]} to {c['pg'][1]}</td><td>{c['n']}</td><td>{human}</td><td>{machine}</td><td>{note}</td></tr>")
    rows.append("</tbody>\n</table>")

page = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Writings of the Greek Fathers</title>
<link rel="stylesheet" href="style.css">
</head>
<body>
<header>
<h1>Writings of the Greek Fathers</h1>
<p>An annotated English translation of Migne's Patrologia Graeca, in progress. A language model
transcribes, annotates and drafts; a human translator revises every sentence against the Greek.
A sentence counts as read by a person only when its status is <code>revised</code> or <code>final</code>.</p>
</header>
<main>
{chr(10).join(rows)}
</main>
<footer>
<p class="meta">Dedicated to the public domain under CC0 1.0.
<a href="https://github.com/tylershuster/Writings-of-the-Greek-Fathers">Source, plan and conventions</a>.</p>
</footer>
</body>
</html>
"""
open("index.html", "w", encoding="utf-8").write(page)
print("index.html written")

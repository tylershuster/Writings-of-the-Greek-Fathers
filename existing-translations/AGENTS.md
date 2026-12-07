# Survey of existing English translations

One record per volume of Migne's *Patrologia Graeca* saying how much of it already exists in English translation. It serves step 7 of the order of work in `PLAN.md`, deciding the next volume, and is published at `existing-translations/` beside the translation.

Read `CONVENTIONS.md` at the repository root first. This file adds the rules for the survey. It changes the same way `CONVENTIONS.md` does: edit it and add a dated entry to `decisions.md`.

## Files

| Path | What it is |
|---|---|
| `existing-translations/volumes.json` | The data, one record per volume. The only file a research task edits. The page loads it directly. |
| `existing-translations/existing-translations.csv` | Generated from `volumes.json`. Never edit it. |
| `existing-translations/index.html` | The page. |
| `tools/build_existing_translations.py` | Checks `volumes.json`, rewrites it in canonical form, and regenerates the CSV. The workflow runs it on every push. |
| `tools/searxng/` | Local SearXNG search engine, used through the `searxng` MCP server in `.mcp.json`. |

## Commands

Run from the repository root.

- `python3 tools/build_existing_translations.py`: run after every change to `volumes.json`. It must end by printing `166 volumes checked`. If it prints errors, fix the data and run it again. Never finish a task with it failing.
- `python3 -m http.server 8080 --bind 127.0.0.1`: preview the site; the survey is at http://localhost:8080/existing-translations/. Opening `index.html` as a file does not work.

## Record fields

| Field | Type | Meaning |
|---|---|---|
| `volume` | string | `1`–`161`; volumes 16, 86 and 87 are split into `16a`–`16c`, `86a`–`86b`, `87a`–`87c`. 166 records. |
| `status` | `mostly`, `partial`, `little` or `none` | Share of the volume in English (rules below). |
| `confidence` | `high`, `medium` or `low` | How well the rating is supported (rules below). |
| `self_published` | boolean | True only if the status would drop without self-published or online-only translations. |
| `checked` | `YYYY-MM-DD` | The date the record was last researched. Set it to today's date when you research a record. |
| `authors` | list of strings | Authors whose works the volume prints (naming rules below). |
| `contents` | string | What the volume contains, by author and work. |
| `translated` | string | English translations found, as `Work — Translator, Series or Publisher (Year), ...` items separated by `; `. |
| `untranslated` | string | Works with no English found, separated by `; `. |
| `sources` | list of web addresses | Pages that confirm the translations listed (rules below). |
| `notes` | string | Column estimates, doubts, anything unconfirmed. |

The page splits `translated` and `untranslated` into items at `; `. Use `; ` only between items; a semicolon inside parentheses is safe.

## Rating rules

**Status.** Estimate shares from the column ranges in the volume's own table of contents. Ignore Migne's Latin prefaces, editorial dissertations and indexes when computing shares.

- `mostly`: more than half of the remaining columns exist in English.
- `partial`: substantial works are in English and substantial works are not.
- `little`: only short pieces, excerpts or fragments are in English.
- `none`: no English translation of anything in the volume was found.

**What counts as translated.**

- Any English translation from any publisher, year or edition counts, including one made from a newer critical edition than Migne's text.
- A text counts if it exists in English outside a translation of this compilation. For example, canons translated in volume 14 of the Nicene and Post-Nicene Fathers, second series, or in *The Rudder*, or fragments translated in a modern fragment edition.
- A partial translation counts only for the part translated.
- Machine translations never count.
- A published translation that is also free online is a published translation.

**`self_published`.** True only when the status would be lower without print-on-demand, self-published or online-only translations that no publisher reviewed. Otherwise false.

**Confidence.**

- `high`: the volume's contents and every translation listed are confirmed by a source opened during the research.
- `medium`: some items are recalled from memory or only partly checked.
- `low`: the volume's contents or its main translations could not be confirmed.

## Research procedure

Work on one volume per task. Change only the record you were asked to research.

1. Read the current record for the volume in `existing-translations/volumes.json`.
2. Find the volume's table of contents in an archive.org scan. `sources.md` lists scans for volumes 145-147. Most volumes have item identifiers like `patrologiae_cursus_completus_gr_vol_141`; list candidates with `curl -s 'https://archive.org/advancedsearch.php?q=title%3A%28patrologiae+cursus+completus%29+AND+title%3A%28graeca%29+AND+title%3A%28141%29&fl%5B%5D=identifier&fl%5B%5D=title&rows=50&output=json'` (replace 141 with the volume number). Fetch the OCR text of the matching item with `curl -sL https://archive.org/stream/<identifier>/<identifier>_djvu.txt -o /tmp/volume-<volume>.txt`. The text is several megabytes, so do not read it whole: use `grep -n` for `INDEX`, `ELENCHUS` or `col.` and read around the matches. The contents list is usually at the end of the volume.
3. For each work, search for English translations. Useful places: ccel.org (Ante-Nicene and Nicene and Post-Nicene Fathers), tertullian.org/fathers, the catalogues of Catholic University of America Press (Fathers of the Church), St Vladimir's Seminary Press (Popular Patristics), Paulist Press (Ancient Christian Writers), Liverpool University Press (Translated Texts for Historians), Dumbarton Oaks Medieval Library, Cistercian Publications, Brepols, Oxford University Press, the Loeb Classical Library, worldcat.org, and Wikipedia articles on the author.
4. Put a web address in `sources` for every translation listed in `translated`: a publisher page, a library catalogue record, or the translation itself. Cite only a page you opened in this task and that names the translation. The build refuses a researched record that lists translations without sources.
5. Never invent a translator, title, publisher, series or year. If you cannot confirm a translation, leave it out of `translated` and say what you could not confirm in `notes`.
6. Estimate the share in English from the column ranges and set `status`. Record the arithmetic in `notes`, for example "translated works cover about columns 13-620 of 1-1240".
7. Set `confidence`, `self_published`, `checked` (today's date), and correct `authors` if needed.
8. Run `python3 tools/build_existing_translations.py`.
9. Report the old and new status and confidence, and anything you could not confirm.

If the search tools fail or return nothing useful, stop and say so. Do not fill the record from memory.

## Author names

The survey names authors as the English Wikipedia titles their articles carry (for example "John of Damascus", "Photios I of Constantinople"), not by the transliteration in section 6 of `CONVENTIONS.md`. Whether to change that is open; see section 13 of `CONVENTIONS.md`. Until it is decided:

- One English name per person, normally the title of the person's English Wikipedia article.
- Works Migne prints under an author's name go under that author, spurious works included.
- Use a "Pseudo-" name only for a distinct corpus with its own scholarly name: Pseudo-Dionysius the Areopagite, Pseudo-Macarius, Pseudo-Oecumenius, Pseudo-Caesarius, Pseudo-Symeon Magister, Pseudo-Kodinos, Pseudo-Sphrantzes, Pseudo-Clement.
- Do not list modern editors or translators as authors.
- Before adding a new name, check whether the person already appears in another record under a different spelling, and reuse that spelling.

## Tools

- Web search: the `searxng` MCP server, which also reads web pages. If it is not connected, the SearXNG container is not running; say so instead of guessing.
- Fetching files: `curl -sL <address>`.
- Do not edit `existing-translations/index.html`, `tools/`, or this file unless the task asks for it.

## Commits

Commit subject: `existing-translations VOLUME: what changed`, for example `existing-translations 141: researched, partial to little`.

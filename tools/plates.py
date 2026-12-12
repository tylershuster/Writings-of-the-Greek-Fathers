"""Where a Patrologia Graeca column is printed in the page scans the project reads.

Each page of a scan, a plate, holds two columns, one Greek and one Latin, and the
two swap sides from page to page (CONVENTIONS.md section 3a). Used by the chapter
builder, the contents page builder and tools/update_page_table.py.
"""
import re

ARCHIVE = "https://archive.org"
IIIF = "https://iiif.archive.org/iiif"

# Each archive.org scan: its volume, and each run of pages with no column missing, as the page index
# that begins the run and the column printed on the left of that page. A page belongs to the last run
# that begins at or before it. A run is added where the scan lacks columns (sources.md).
SCANS = {
    "patrologicursus11migngoog": {"volume": 145, "runs": [(306, 603)]},
}

# The Greek columns of each volume are those whose number leaves one of these remainders when divided by 4.
GREEK_COLUMN_REMAINDERS = {145: (0, 1)}

REFERENCE_PATTERN = re.compile(r"(\d+):(\d+)([A-D])")
BANDS = "ABCD"


def parse_reference(reference):
    """'145:669B' -> (145, 669, 'B')."""
    volume, column, band = REFERENCE_PATTERN.fullmatch(reference).groups()
    return int(volume), int(column), band


def is_greek_column(volume, column):
    return volume in GREEK_COLUMN_REMAINDERS and column % 4 in GREEK_COLUMN_REMAINDERS[volume]


def greek_columns(volume, first_column, last_column):
    """Every Greek column from first_column to last_column inclusive."""
    return [column for column in range(first_column, last_column + 1) if is_greek_column(volume, column)]


def find_plate(volume, column):
    """The scan identifier, page index and side ("left" or "right") on which a column is printed, or None."""
    for identifier, scan in SCANS.items():
        if scan["volume"] != volume:
            continue
        runs = scan["runs"]
        for run_index, (first_page, left_column) in enumerate(runs):
            page = first_page + (column - left_column) // 2
            next_first_page = runs[run_index + 1][0] if run_index + 1 < len(runs) else None
            if page >= first_page and (next_first_page is None or page < next_first_page):
                side = "left" if (column - left_column) % 2 == 0 else "right"
                return identifier, page, side
    return None


def greek_column_of_page(identifier, page):
    """The volume and Greek column printed on a page of a scan, or None if the page is outside every run."""
    scan = SCANS[identifier]
    runs = [run for run in scan["runs"] if run[0] <= page]
    if not runs:
        return None
    first_page, left_column = runs[-1]
    left = left_column + 2 * (page - first_page)
    greek = left if is_greek_column(scan["volume"], left) else left + 1
    return scan["volume"], greek


def page_address(identifier, page):
    return f"{ARCHIVE}/details/{identifier}/page/n{page}"


def image_address(identifier, page, width):
    """The page image at the given pixel width, from archive.org's IIIF image service."""
    return f"{IIIF}/{identifier}${page}/full/{width},/0/default.jpg"

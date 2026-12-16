"""
NBMCA snow-survey ingester (North Bay-Mattawa Conservation Authority).

Field crews measure snow depth and snow water equivalent (SWE) at three snow
courses, twice a month from mid-November to mid-May (plus extra surveys in
March and April). Each course is the average of ten cores. With Hydro-Québec's
automatic stations (hq-ingest, snow_station_readings) this is the current
season's ground truth: CaLDAS and ERA5-Land are models, and the CanSWE archive
arrives about a year late.

Each course has its own page on nbmca.ca with one table per season:

    2026-2027 Survey date | Measured depth (cm) | Depth status | Measure SWE (mm) | SWE status
    15-Dec                | 16.2                | Normal       | 16.0             | Normal
    4-Jan                 | (blank until surveyed)

The whole table is upserted into snow_surveys on every run, so a correction on
their side reaches us the next day. The status columns are NBMCA's own rating
against that course's history ("Normal" = 25th to 75th percentile) and are
stored as published.

The station slugs match the CaLDAS sampling points of the same name
(caldas_ingest.py), which is what lets a survey be read against the model at
the same place on the same day.

Only the Chisholm course drains to the Ottawa (Kaibuskong -> Mattawa). Corbeil
(La Vase) and North Bay (Chippewa Creek) drain to Lake Nipissing.

A page whose table cannot be found, or a filled-in row that cannot be read,
fails the run after everything readable is stored, so the ingest alerts notice
a change on their side. A table with no readings yet is normal at the start of
a season and is not a failure.

Stdlib only. Env: POSTGREST_URL (default in-cluster service),
SCRAPE_USER_AGENT.
"""

import json
import os
import re
import sys
import time as _time
import urllib.error
import urllib.request
from datetime import date, datetime, timezone
from html.parser import HTMLParser

POSTGREST = os.environ.get("POSTGREST_URL", "http://postgrest.data.svc.cluster.local:3000")
USER_AGENT = os.environ.get(
    "SCRAPE_USER_AGENT",
    "homelab-freshet-nbmca-ingest/1 (+https://github.com/aachtenberg/ottawa-river-freshet)")
BASE = "https://nbmca.ca/watershed-management/snow-survey"
SOURCE = "nbmca"

# station slug -> page slug
STATIONS = {
    "chisholm":  "shirley-skinner-conservation-area-chisholm",
    "corbeil":   "corbeil-conservation-area-east-ferris",
    "north-bay": "north-bay-golf-and-country-club-north-bay",
}

MONTHS = {m: i for i, m in enumerate(
    ("jan", "feb", "mar", "apr", "may", "jun", "jul", "aug", "sep", "oct", "nov", "dec"), 1)}

# Deeper than any survey on record by a wide margin; a value past these is a
# typo on the page (a lost decimal point), not snow.
MAX_DEPTH_CM = 300.0
MAX_SWE_MM = 1000.0

# What a cell may hold when there is simply no reading.
BLANK = {"", "-", "\u2013", "\u2014", "n/a", "na"}


class TableParser(HTMLParser):
    """Collect every table as a list of rows of cell text. A table nested in a
    cell becomes its own table, and a cell left unclosed ends where the next
    one starts, so neither can push a value into the wrong column."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.tables = []
        self._open = []  # one [rows, text of the open cell or None] per open table

    def _close_cell(self):
        rows, cell = self._open[-1]
        if cell is not None:
            rows[-1].append(" ".join("".join(cell).split()))
            self._open[-1][1] = None

    def handle_starttag(self, tag, attrs):
        if tag == "table":
            self.tables.append([])
            self._open.append([self.tables[-1], None])
        elif not self._open:
            return
        elif tag == "tr":
            self._close_cell()
            self._open[-1][0].append([])
        elif tag in ("td", "th") and self._open[-1][0]:
            self._close_cell()
            self._open[-1][1] = []
        elif tag == "br":
            self.handle_data(" ")

    def handle_data(self, data):
        if self._open and self._open[-1][1] is not None:
            self._open[-1][1].append(data)

    def handle_endtag(self, tag):
        if self._open and tag in ("td", "th", "tr", "table"):
            self._close_cell()
            if tag == "table":
                self._open.pop()


def number(text, limit):
    """'16.2' -> 16.2; blank, non-numeric or out-of-range -> None."""
    if not re.fullmatch(r"\d+(?:\.\d+)?", text):
        return None
    value = float(text)
    return value if value <= limit else None


def survey_date(text, first_year):
    """'15-Dec' in the 2026-2027 season -> 2026-12-15; None if unreadable.
    July to December belong to the season's first year."""
    m = re.fullmatch(r"(\d{1,2})[-\s]([A-Za-z]{3})[a-z]*\.?", text)
    month = MONTHS.get(m.group(2).lower()) if m else None
    if month is None:
        return None
    try:
        return date(first_year if month >= 7 else first_year + 1, month, int(m.group(1)))
    except ValueError:
        return None


def parse_surveys(html, station, today):
    """(rows for snow_surveys, unreadable table rows) from one course page.
    Raises ValueError if the season table is missing or its columns are not the
    ones we know."""
    parser = TableParser()
    parser.feed(html)
    for table in parser.tables:
        header = [c.lower() for c in table[0]] if table else []
        season = re.match(r"(\d{4})\s*[-–]\s*(\d{4})\s+survey date", header[0]) if header else None
        if season:
            break
    else:
        raise ValueError("no season table on the page")
    first_year = int(season.group(1))
    if int(season.group(2)) != first_year + 1:
        raise ValueError(f"season header is not two consecutive years: {table[0][0]!r}")
    if not (len(header) == 5 and "depth (cm)" in header[1] and "depth status" in header[2]
            and "swe (mm)" in header[3] and "swe status" in header[4]):
        raise ValueError(f"unexpected columns: {table[0]!r}")

    rows, unreadable = {}, []
    for cells in table[1:]:
        if len(cells) == 5 and cells[1].lower() in BLANK and cells[3].lower() in BLANK:
            continue  # not surveyed yet
        if not any(cells):
            continue  # spacer row
        if len(cells) != 5:
            unreadable.append(cells)
            continue
        day = survey_date(cells[0], first_year)
        depth, swe = number(cells[1], MAX_DEPTH_CM), number(cells[3], MAX_SWE_MM)
        if (day is None or day > today
                or (depth is None and cells[1].lower() not in BLANK)
                or (swe is None and cells[3].lower() not in BLANK)):
            unreadable.append(cells)
        if day is None or day > today or (depth is None and swe is None):
            continue
        rows[day] = {
            "time": day.isoformat(), "station": station, "source": SOURCE,
            "depth_cm": depth, "swe_mm": swe,
            "depth_status": cells[2] or None, "swe_status": cells[4] or None,
        }
    return [rows[d] for d in sorted(rows)], unreadable


def get(url, attempts=3):
    """GET with a short backoff. A 4xx is a real answer and raises at once."""
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    for attempt in range(1, attempts + 1):
        try:
            with urllib.request.urlopen(req, timeout=45) as r:
                return r.read().decode("utf-8", "replace")
        except urllib.error.HTTPError as e:
            if e.code < 500 or attempt == attempts:
                raise
        except OSError:
            if attempt == attempts:
                raise
        _time.sleep(5 * attempt)


def post(rows):
    req = urllib.request.Request(
        f"{POSTGREST}/snow_surveys", data=json.dumps(rows).encode("utf-8"), method="POST",
        headers={"Content-Type": "application/json", "Prefer": "resolution=merge-duplicates"},
    )
    with urllib.request.urlopen(req, timeout=60) as r:
        print(f"  POST /snow_surveys -> HTTP {r.status} ({len(rows)} rows)")


def main():
    today = datetime.now(timezone.utc).date()
    rows, failed = [], []
    for station, page in STATIONS.items():
        try:
            found, unreadable = parse_surveys(get(f"{BASE}/{page}/"), station, today)
        except (OSError, ValueError) as e:
            print(f"  {station}: FAILED ({e})", file=sys.stderr)
            failed.append(station)
            continue
        for cells in unreadable:
            print(f"  {station}: cannot read row {cells!r}", file=sys.stderr)
        if unreadable:
            failed.append(station)
        latest = found[-1] if found else None
        print(f"  {station:10s} {len(found)} surveys"
              + (f", latest {latest['time']}: {latest['depth_cm']} cm, {latest['swe_mm']} mm" if latest else ""))
        rows += found
        _time.sleep(1)
    if rows:
        post(rows)
    if failed:
        print(f"Failed: {', '.join(failed)}", file=sys.stderr)
        sys.exit(1)
    print(f"Done: {len(rows)} snow_surveys rows.")


if __name__ == "__main__":
    main()

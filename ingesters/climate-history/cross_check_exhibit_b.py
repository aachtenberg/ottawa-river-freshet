#!/usr/bin/env python3
"""
Cross-check the daily series embedded in Exhibit B against ORRPB's daily Lac
Coulonge record, data/lac-coulonge-daily-1990-2026.csv.

  Figure 2    `dataRaw.years`     Jan 1 - Feb 27, one array per year
  Figure 2b   `yrs` and `median`  Feb 27 - Apr 14, one array per year, plus
                                  ORRPB's long-run daily median

Usage:
  cross_check_exhibit_b.py                 # the exhibit in this repository
  cross_check_exhibit_b.py old_copy.html   # any other copy, e.g. from history

Exits 0 when every embedded value matches the record to the centimetre, 1
otherwise. Stdlib only.
"""

from __future__ import annotations

import csv
import json
import re
import sys
from datetime import date, timedelta
from pathlib import Path
from statistics import mean

ROOT = Path(__file__).resolve().parents[2]
RECORD = ROOT / "data" / "lac-coulonge-daily-1990-2026.csv"
EXHIBIT = ROOT / "docs" / "exhibits" / "Exhibit_B_Winter_Baseline.html"
TOLERANCE = 0.005  # both sides are published to the centimetre


def load_record(path: Path) -> tuple[dict[str, float], dict[str, float]]:
    level, median = {}, {}
    with path.open() as f:
        for row in csv.DictReader(f):
            for col, out in (("level_m", level), ("median_m", median)):
                try:
                    out[row["date"]] = float(row[col])
                except (ValueError, KeyError):
                    pass
    return level, median


def calendar_days(start: tuple[int, int], n: int) -> list[tuple[int, int]]:
    """n (month, day) pairs from `start`, on a non-leap calendar: Feb 29 is
    skipped, which is how the exhibit lines its years up."""
    first = date(2001, *start)
    return [((first + timedelta(i)).month, (first + timedelta(i)).day) for i in range(n)]


def parse_exhibit(html: str) -> tuple[dict[int, list[float]], dict[int, list[float]], list[float]]:
    fig2 = json.loads(re.search(r"const dataRaw = (\{.*?\});\s*\n", html, re.S).group(1))
    fig2_years = {int(y): v for y, v in fig2["years"].items()}

    tail = html[html.index("const yrs = {"):]
    block = re.search(r"const yrs = (\{.*?\});", tail, re.S).group(1)
    fig2b_years = {
        int(y): [float(x) for x in arr.split(",")]
        for y, arr in re.findall(r'"(\d{4})"\s*:\s*\[([^\]]+)\]', block)
    }
    fig2b_median = [float(x) for x in re.search(r"const median = \[([^\]]+)\]", tail).group(1).split(",")]
    return fig2_years, fig2b_years, fig2b_median


def compare(label: str, embedded: dict[int, list[float]], record: dict[str, float],
            days: list[tuple[int, int]]) -> int:
    print(f"\n{label}")
    print(f"  {'year':<6}{'n':>4}{'embedded mean':>16}{'record mean':>14}{'values off':>12}{'largest':>10}")
    bad = 0
    for year in sorted(embedded):
        pairs = [
            (e, record[f"{year}-{m:02d}-{d:02d}"])
            for e, (m, d) in zip(embedded[year], days)
            if e is not None and f"{year}-{m:02d}-{d:02d}" in record
        ]
        diffs = [abs(e - r) for e, r in pairs]
        off = sum(x > TOLERANCE for x in diffs)
        bad += off
        print(f"  {year:<6}{len(pairs):>4}{mean(e for e, _ in pairs):>16.3f}"
              f"{mean(r for _, r in pairs):>14.3f}{off:>12}{max(diffs):>9.2f} m")
    return bad


def main() -> int:
    exhibit = Path(sys.argv[1]) if len(sys.argv) > 1 else EXHIBIT
    level, median = load_record(RECORD)
    fig2, fig2b, fig2b_median = parse_exhibit(exhibit.read_text(encoding="utf-8"))
    print(f"exhibit: {exhibit}\nrecord:  {RECORD}")

    winter = calendar_days((1, 1), 58)       # Jan 1 - Feb 27
    spring = calendar_days((2, 27), 47)      # Feb 27 - Apr 14
    bad = compare("Figure 2 · Jan 1 - Feb 27", fig2, level, winter)
    bad += compare("Figure 2b · Feb 27 - Apr 14", fig2b, level, spring)

    med_pairs = [(e, median[f"2026-{m:02d}-{d:02d}"]) for e, (m, d) in zip(fig2b_median, spring)]
    med_off = sum(abs(e - r) > TOLERANCE for e, r in med_pairs)
    bad += med_off
    print(f"\nFigure 2b · long-run median: {med_off} of {len(med_pairs)} values off")

    means = {y: mean(v) for y, v in fig2.items()}
    prior = mean(means[y] for y in range(2017, 2026))
    print(f"\nFrom the embedded Figure 2 values: 2026 winter mean {means[2026]:.2f} m, "
          f"2017-2025 mean {prior:.2f} m, shift {100 * (means[2026] - prior):+.0f} cm")

    print(f"\n{'OK: every embedded value matches the record.' if not bad else f'MISMATCH: {bad} embedded values differ from the record.'}")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())

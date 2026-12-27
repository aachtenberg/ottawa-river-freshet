#!/usr/bin/env python3
"""Barrière diversion restart (December 2026): figure and numbers for the note.

Community claim (Ottawa River Flood Watch infographic and post, 2026-12-26):
  * The Barrière diversion structure restarted on December 15, 2026
  * About 90 m³/s was reached "quickly"; the graphic's chart draws a four-day
    climb to about 92 m³/s on December 19, easing to 78 by December 26
  * Water that would normally reach the Gatineau is going to the Upper Ottawa

What this script plots:
  1. Hourly release at Barrière (3-24), with the graphic's chart overlaid.
  2. The three outlets on one axis: Bourque (3-25, the Dozois outlet),
     Barrière, and the Cabonga dam (3-62, to the Gatineau).
  3. Daily mean pool level at Cabonga (1-2944) and Dozois (1-2943), as the
     change in centimetres from December 15, the day the gate opened.

It also prints every number the note quotes, so the note and the figure come
from one run.

Source: the cluster's `dam_releases` and `dam_levels` (Hydro-Québec open data,
hourly). Hydro-Québec's own feed keeps about ten days, so by the compile date
the opening hours of December 15 were only in the cluster. The cluster matches
the feed to 0.1 m³/s on every day the two share (December 17 to 26), and the
August back-fill gap described in the 2026-08-21 note was fixed in between.

Output:
  data/community-notes/figures/2026-12-27_barriere_diversion_december.png
"""
from __future__ import annotations

import json
import urllib.request
from collections import defaultdict
from datetime import datetime, timedelta, timezone
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.dates as mdates

ROOT = Path(__file__).resolve().parents[2]
OUTDIR = ROOT / "data" / "community-notes" / "figures"
STAMP = "2026-12-27"

PG = "https://freshet.xgrunt.com/history/"
UA = "freshet/1.0 (+https://github.com/aachtenberg/ottawa-river-freshet)"

UTC = timezone.utc
OPEN_UTC = datetime(2026, 12, 15, 16, 0, tzinfo=UTC)   # first non-zero hour
END_UTC = datetime(2026, 12, 27, 0, 0, tzinfo=UTC)     # compile cut-off
CAP_HM3 = 1080.0                                       # decree 1276-2017

# Categorical slots, validated together on a white surface (all pairs).
BLUE = "#257de0"     # Barrière
ORANGE = "#f47230"   # Dozois and its outlet (Bourque)
AQUA = "#00b894"     # Cabonga and its dam
INK = "#191919"
INK2 = "#666666"
GRID = "#e6e6e6"

# The graphic's chart, read off the image by eye: approximate, one point per
# date tick. Plotted at 00:00 UTC of each date.
GRAPHIC = [(15, 5), (16, 17), (17, 33), (18, 63), (19, 92), (20, 90),
           (21, 88), (22, 86), (23, 84), (24, 82), (25, 80), (26, 78)]


def _get(query: str) -> list[dict]:
    req = urllib.request.Request(PG + query, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.load(r)


def release(site_id: str, since: str) -> tuple[list, list]:
    """Hourly total release (m³/s). Spillway-only sites report it as total."""
    rows = _get(f"dam_releases?site_id=eq.{site_id}&time=gte.{since}"
                f"&time=lt.{END_UTC:%Y-%m-%d}"
                "&order=time.asc&select=time,total_cms,spilled_cms&limit=10000")
    t, v = [], []
    for r in rows:
        x = r["total_cms"] if r["total_cms"] is not None else r["spilled_cms"]
        if x is None:
            continue
        t.append(datetime.fromisoformat(r["time"]))
        v.append(float(x))
    return t, v


def daily_level(station_id: str, since: str) -> tuple[list, list]:
    """Daily mean level (m) by UTC day, from the hourly gauge."""
    rows = _get(f"dam_levels?station_id=eq.{station_id}&time=gte.{since}"
                f"&time=lt.{END_UTC:%Y-%m-%d}"
                "&order=time.asc&select=time,level_m&limit=10000")
    days = defaultdict(list)
    for r in rows:
        if r["level_m"] is not None:
            days[r["time"][:10]].append(float(r["level_m"]))
    keys = sorted(days)
    return ([datetime.fromisoformat(k).replace(tzinfo=UTC) for k in keys],
            [sum(days[k]) / len(days[k]) for k in keys])


def mean_between(t, v, a, b):
    xs = [x for ti, x in zip(t, v) if a <= ti < b]
    return sum(xs) / len(xs)


def volume_hm3(t, v, a, b):
    return sum(x * 3600 for ti, x in zip(t, v) if a <= ti < b) / 1e6


def at(t, v, when):
    return next(x for ti, x in zip(t, v) if ti == when)


def style(ax, title):
    ax.set_title(title, fontsize=12.5, fontweight="bold", color=INK, loc="left")
    ax.grid(color=GRID, linewidth=0.8)
    ax.set_axisbelow(True)
    for side in ("top", "right"):
        ax.spines[side].set_visible(False)
    for side in ("left", "bottom"):
        ax.spines[side].set_color("#bbbbbb")
    ax.tick_params(colors=INK2, labelsize=10)


def end_label(ax, t, v, text, dy=0.0):
    ax.annotate(text, xy=(t[-1], v[-1]), xytext=(8, dy),
                textcoords="offset points", fontsize=10, color=INK,
                va="center", ha="left", annotation_clip=False)


def main() -> None:
    bt, bv = release("3-24", "2026-07-01")     # Barrière
    qt, qv = release("3-25", "2026-12-01")     # Bourque (Dozois outlet)
    ct, cv = release("3-62", "2026-12-01")     # Cabonga dam
    cab_t, cab_v = daily_level("1-2944", "2026-12-01")
    doz_t, doz_v = daily_level("1-2943", "2026-12-01")

    day = timedelta(days=1)
    d = lambda n: datetime(2026, 12, n, tzinfo=UTC)

    # ---- numbers the note quotes ------------------------------------------
    peak = max((x, ti) for ti, x in zip(bt, bv) if ti >= OPEN_UTC)
    close = max(ti for ti, x in zip(bt, bv) if x > 0 and ti < d(1))
    aug = volume_hm3(bt, bv, datetime(2026, 7, 1, tzinfo=UTC), d(1))
    dec = volume_hm3(bt, bv, d(1), END_UTC)
    rate = mean_between(bt, bv, d(26), END_UTC)
    left = (datetime(2027, 3, 1, tzinfo=UTC) - END_UTC).days
    print("Barrière, hourly around the opening (UTC):")
    for h in (15, 16, 17, 18):
        when = d(15) + timedelta(hours=h)
        print(f"  {when:%b %d %H:%M}  {at(bt, bv, when):6.2f} m³/s")
    print(f"  peak {peak[0]:.2f} at {peak[1]:%b %d %H:%M}; "
          f"latest {bv[-1]:.2f} at {bt[-1]:%b %d %H:%M}")
    print(f"  daily means: Dec 16 {mean_between(bt, bv, d(16), d(17)):.1f}, "
          f"Dec 26 {rate:.1f}")
    print(f"  last non-zero hour before December: {close:%b %d %H:%M} UTC")
    print(f"Bourque (Dozois outlet): Dec 14 {mean_between(qt, qv, d(14), d(15)):.1f}"
          f" -> Dec 16 {mean_between(qt, qv, d(16), d(17)):.1f}"
          f" -> Dec 26 {mean_between(qt, qv, d(26), END_UTC):.1f} m³/s")
    for h in (13, 14, 15, 16):
        when = d(15) + timedelta(hours=h)
        print(f"  {when:%b %d %H:%M}  {at(qt, qv, when):6.2f} m³/s")
    print(f"Cabonga dam: Dec 14 {mean_between(ct, cv, d(14), d(15)):.2f}"
          f" -> Dec 16 {mean_between(ct, cv, d(16), d(17)):.2f}"
          f" -> Dec 26 {mean_between(ct, cv, d(26), END_UTC):.2f} m³/s")
    for name, t, v in (("Cabonga pool 1-2944", cab_t, cab_v),
                       ("Dozois pool 1-2943", doz_t, doz_v)):
        a, b, c = at(t, v, d(1)), at(t, v, d(15)), v[-1]
        print(f"{name}: Dec 1 {a:.2f}, Dec 15 {b:.2f}, {t[-1]:%b %d} {c:.2f} m"
              f"  ({(b - a) * 100:+.0f} cm over 14 d, then {(c - b) * 100:+.0f} cm"
              f" over {(t[-1] - d(15)).days} d)")
    print(f"Diverted volume: Aug-Sep run {aug:.0f} hm³, since Dec 15 {dec:.0f} hm³,"
          f" total {aug + dec:.0f} hm³ = {(aug + dec) / CAP_HM3:.0%} of {CAP_HM3:.0f}")
    proj = aug + dec + rate * 86400 * left / 1e6
    print(f"  at {rate:.1f} m³/s for the {left} days to Feb 28: {proj:.0f} hm³"
          f" = {proj / CAP_HM3:.0%}")

    # ---- figure ------------------------------------------------------------
    fig, (ax1, ax2, ax3) = plt.subplots(
        3, 1, figsize=(12, 12.5), gridspec_kw={"height_ratios": [3, 2.6, 2.2]})
    x0, x1 = d(13), END_UTC + timedelta(hours=6)

    # 1. Barrière against the graphic's chart
    sel = [(ti, x) for ti, x in zip(bt, bv) if ti >= x0]
    t1, v1 = [p[0] for p in sel], [p[1] for p in sel]
    gx = [d(n) for n, _ in GRAPHIC]
    gy = [y for _, y in GRAPHIC]
    ax1.plot(gx, gy, color=INK2, linewidth=1.2, linestyle=(0, (4, 3)),
             marker="o", markersize=5, markerfacecolor="white",
             label="As drawn in the graphic (read off the image, approximate)")
    ax1.plot(t1, v1, color=BLUE, linewidth=2,
             label="Barrière release, hourly (Hydro-Québec)")
    ax1.fill_between(t1, 0, v1, color=BLUE, alpha=0.10, linewidth=0)
    ax1.annotate(f"Dec 15, 10:00\nto 12:00 EST:\n0 to {peak[0]:.0f} m³/s",
                 xy=(OPEN_UTC + timedelta(hours=1), peak[0]),
                 xytext=(d(13) + timedelta(hours=5), 58),
                 fontsize=10.5, fontweight="bold", color=INK,
                 arrowprops=dict(arrowstyle="-", color=INK2, linewidth=0.9))
    end_label(ax1, t1, v1, f"{v1[-1]:.1f}")
    ax1.set_ylim(0, 100)
    ax1.set_ylabel("release (m³/s)", fontsize=10.5, color=INK2)
    ax1.legend(loc="lower right", fontsize=10, frameon=False)
    style(ax1, "Barrière reached full flow in two hours, not four days")

    # 2. the three outlets
    for t, v, col, text in (
            (qt, qv, ORANGE, "Dozois outlet\n(Bourque)"),
            (bt, bv, BLUE, "Barrière"),
            (ct, cv, AQUA, "Cabonga dam,\nto the Gatineau")):
        s = [(ti, x) for ti, x in zip(t, v) if ti >= x0]
        ts, vs = [p[0] for p in s], [p[1] for p in s]
        ax2.plot(ts, vs, color=col, linewidth=2)
        end_label(ax2, ts, vs, f"{text}: {vs[-1]:.0f}")
    q_before = mean_between(qt, qv, d(14), d(15))
    q_after = mean_between(qt, qv, d(16), d(17))
    ax2.annotate(f"Dozois release doubles, {q_before:.0f} to {q_after:.0f} m³/s,\n"
                 "starting an hour before Barrière opens",
                 xy=(d(15) + timedelta(hours=15), 172),
                 xytext=(d(16) + timedelta(hours=10), 160),
                 fontsize=10.5, fontweight="bold", color=INK,
                 arrowprops=dict(arrowstyle="-", color=INK2, linewidth=0.9))
    ax2.set_ylim(0, 290)
    ax2.set_ylabel("release (m³/s)", fontsize=10.5, color=INK2)
    style(ax2, "Nothing came off the Gatineau side, and Dozois passes on more "
               "than it receives")

    # 3. pool levels, change from the day of the opening
    for t, v, col, text in ((cab_t, cab_v, AQUA, "Cabonga"),
                            (doz_t, doz_v, ORANGE, "Dozois")):
        base = at(t, v, d(15))
        cm = [(x - base) * 100 for x in v]
        ax3.plot(t, cm, color=col, linewidth=2, marker="o", markersize=4)
        end_label(ax3, t, cm, f"{text}: {cm[-1]:+.0f} cm")
    ax3.axhline(0, color="#bbbbbb", linewidth=0.9)
    ax3.axvline(OPEN_UTC, color=INK2, linewidth=0.9, linestyle=(0, (4, 3)))
    ax3.annotate("gate opens", xy=(OPEN_UTC, ax3.get_ylim()[0]),
                 xytext=(4, 6), textcoords="offset points",
                 fontsize=9.5, color=INK2)
    ax3.set_ylabel("change since Dec 15 (cm)", fontsize=10.5, color=INK2)
    ax3.set_xlabel("date (UTC)", fontsize=10.5, color=INK2)
    style(ax3, "Cabonga turned from rising to falling; Dozois is falling faster")

    for ax in (ax1, ax2):
        ax.set_xlim(x0, x1)
        ax.xaxis.set_major_locator(mdates.DayLocator(interval=2))
    ax3.set_xlim(d(1) - timedelta(hours=12), x1)
    ax3.xaxis.set_major_locator(mdates.DayLocator(interval=3))
    for ax in (ax1, ax2, ax3):
        ax.xaxis.set_major_formatter(mdates.DateFormatter("%b %d"))

    fig.text(0.01, 0.006,
             "Sources: Hydro-Québec open data, hourly, through the cluster's "
             "dam_releases (sites 3-24, 3-25, 3-62) and dam_levels (stations "
             "1-2944, 1-2943; daily means). Compiled " + STAMP + ".",
             fontsize=8, color=INK2)

    plt.tight_layout(rect=(0, 0.018, 0.87, 1))
    OUTDIR.mkdir(parents=True, exist_ok=True)
    out = OUTDIR / f"{STAMP}_barriere_diversion_december.png"
    plt.savefig(out, dpi=140)
    plt.close()
    print(f"wrote {out}")


if __name__ == "__main__":
    main()

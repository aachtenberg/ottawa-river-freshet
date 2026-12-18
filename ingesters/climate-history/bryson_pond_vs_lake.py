#!/usr/bin/env python3
"""Is the Bryson dam pond the same water level as Lac Coulonge? (December 2026)

Case-file claim being tested (Exhibit D, May 2026, written from ten days of data):
  * the Bryson headpond is Lac Coulonge ("the lake is its headpond")
  * it is held at the top of a 104.20-104.67 m operating band through peak
    inflow, not drawn down
  * Bryson's 83% spill share shows the pond being held at a ceiling

What this script computes, from the hourly record since 2026-04-22:
  1. Daily mean level of the pond (HQ station 1-2964) and of the lake
     (Vigilance 1195), and the gap between them, by month and by week.
  2. How much of the lake's level river flow explains, and what the pond level
     adds. River flow is ORRPB's daily flow at Chenaux, the next dam down,
     because Bryson's own release is only part of the river.
  3. Bryson's share of the river, and the turbines' capacity, to see what
     spill share the flood forced.
  4. A natural experiment: on 28-30 May the pond rose a metre in two days.
     If the pond set the lake's level, the lake would have risen with it.

Output:
  data/community-notes/figures/2026-12-18_bryson_pond_is_not_the_lake.png
  data/hq-opendata/bryson-pond-vs-lake-daily-2026.csv   (the daily means; the
      series Exhibit D's Figure 5 embeds)
  (and the tables, printed)

Stdlib plus matplotlib. Run: python3 bryson_pond_vs_lake.py
"""
from __future__ import annotations

import json
import math
import statistics as st
import urllib.request
from collections import defaultdict
from datetime import date, timedelta
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.dates as mdates
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[2]
OUTDIR = ROOT / "data" / "community-notes" / "figures"
STAMP = "2026-12-18"
PG = "https://freshet.xgrunt.com/history/"
UA = "freshet/1.0 (+https://github.com/aachtenberg/ottawa-river-freshet)"

OLD_BAND = (104.20, 104.67)   # what the case file called Bryson's operating band
TURBINE_CAP = 300.0           # m³/s: the 95th percentile of hourly turbined flow

BLUE = "#2c6aa0"
RED = "#cc3a21"
GREY = "#8a8a8a"
DARK = "#222222"


def _get(query: str):
    req = urllib.request.Request(PG + query, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=120) as r:
        return json.load(r)


def daily_mean(rows, tcol: str, vcol: str) -> dict[str, float]:
    by = defaultdict(list)
    for r in rows:
        if r[vcol] is not None:
            by[r[tcol][:10]].append(float(r[vcol]))
    return {d: st.mean(v) for d, v in by.items()}


def solve(a, b):
    """Gaussian elimination for the normal equations (a is small and square)."""
    n = len(b)
    m = [row[:] + [b[i]] for i, row in enumerate(a)]
    for i in range(n):
        p = max(range(i, n), key=lambda r: abs(m[r][i]))
        m[i], m[p] = m[p], m[i]
        for r in range(i + 1, n):
            f = m[r][i] / m[i][i]
            for c in range(i, n + 1):
                m[r][c] -= f * m[i][c]
    x = [0.0] * n
    for i in reversed(range(n)):
        x[i] = (m[i][n] - sum(m[i][c] * x[c] for c in range(i + 1, n))) / m[i][i]
    return x


def fit(columns, y):
    """Least squares of y on the given columns plus a constant.
    Columns are centred and scaled first so the squared-flow term stays
    well conditioned. Returns (coefficients in original units, R², RMSE)."""
    mu = [st.mean(c) for c in columns]
    sd = [st.pstdev(c) or 1.0 for c in columns]
    X = [[1.0] + [(c[i] - mu[k]) / sd[k] for k, c in enumerate(columns)] for i in range(len(y))]
    k = len(X[0])
    xtx = [[sum(r[i] * r[j] for r in X) for j in range(k)] for i in range(k)]
    xty = [sum(r[i] * yi for r, yi in zip(X, y)) for i in range(k)]
    beta = solve(xtx, xty)
    pred = [sum(b * v for b, v in zip(beta, r)) for r in X]
    ybar = st.mean(y)
    sse = sum((a - p) ** 2 for a, p in zip(y, pred))
    r2 = 1 - sse / sum((a - ybar) ** 2 for a in y)
    return [b / s for b, s in zip(beta[1:], sd)], r2, math.sqrt(sse / len(y))


def main() -> None:
    pond = daily_mean(_get("dam_levels?station_id=eq.1-2964&select=time,level_m&order=time&limit=200000"), "time", "level_m")
    lake = daily_mean(_get("river_readings?station_id=eq.1195&select=time,level_m&order=time&limit=200000"), "time", "level_m")
    rel_rows = _get("dam_releases?site_id=eq.3-46&select=time,total_cms,turbined_cms&order=time&limit=200000")
    release = daily_mean(rel_rows, "time", "total_cms")
    river = {r["time"][:10]: float(r["observed"]) for r in _get(
        "orrpb_station_history?station=eq.chenaux&metric=eq.flow_cms&select=time,observed&order=time&limit=5000")
        if r["observed"] is not None}

    days = sorted(set(pond) & set(lake) & set(release) & set(river))
    print(f"{len(days)} days with all four series, {days[0]} to {days[-1]}\n")

    ledger = ROOT / "data" / "hq-opendata" / "bryson-pond-vs-lake-daily-2026.csv"
    with open(ledger, "w") as f:
        f.write("date,lac_coulonge_m,bryson_pond_m,chenaux_flow_cms,bryson_release_cms\n")
        for d in days:
            f.write(f"{d},{lake[d]:.3f},{pond[d]:.3f},{river[d]:.0f},{release[d]:.1f}\n")
    print(f"wrote {ledger}\n")

    print("month     lake    pond    gap   Chenaux  Bryson  Bryson share   pond range")
    by_month = defaultdict(list)
    for d in days:
        by_month[d[:7]].append(d)
    for m, ds in sorted(by_month.items()):
        f = lambda s: st.mean(s[d] for d in ds)
        print(f"{m}  {f(lake):7.2f} {f(pond):7.2f} {f(lake) - f(pond):6.2f}  {f(river):7.0f} {f(release):7.0f}"
              f"     {100 * f(release) / f(river):3.0f}%       {min(pond[d] for d in ds):.2f} to {max(pond[d] for d in ds):.2f}")

    flood = [d for d in days if d <= "2026-05-24"]
    since = [d for d in days if d >= "2026-06-15"]
    print(f"\npond, flood weeks (to 2026-05-24): {min(pond[d] for d in flood):.2f} to {max(pond[d] for d in flood):.2f} m, "
          f"mean {st.mean(pond[d] for d in flood):.2f}")
    print(f"pond, since 2026-06-15:            {min(pond[d] for d in since):.2f} to {max(pond[d] for d in since):.2f} m, "
          f"mean {st.mean(pond[d] for d in since):.2f}")
    print(f"days the pond has been above {OLD_BAND[1]} m: {sum(pond[d] > OLD_BAND[1] for d in days)} of {len(days)}")
    gaps = {d: lake[d] - pond[d] for d in days}
    lo, hi = min(gaps, key=gaps.get), max(gaps, key=gaps.get)
    print(f"gap between lake and pond: {gaps[lo]:.2f} m on {lo} to {gaps[hi]:.2f} m on {hi}")

    q = [river[d] for d in days]
    q2 = [v * v for v in q]
    y = [lake[d] for d in days]
    p = [pond[d] for d in days]
    _, r2a, rmse_a = fit([q, q2], y)
    coef, r2b, rmse_b = fit([q, q2, p], y)
    print(f"\nlake level on river flow (quadratic): R² {r2a:.4f}, RMSE {100 * rmse_a:.1f} cm")
    print(f"  adding the pond level:              R² {r2b:.4f}, RMSE {100 * rmse_b:.1f} cm, "
          f"{coef[2]:+.2f} m of lake per m of pond")

    # The pond's refill, 28-30 May. Fit lake on flow without the fortnight
    # around it, then see whether the lake moved off that line when the pond rose.
    window = ("2026-05-24", "2026-06-06")
    rest = [d for d in days if not window[0] <= d <= window[1]]
    qr = [river[d] for d in rest]
    cr, _, rmse_r = fit([qr, [v * v for v in qr]], [lake[d] for d in rest])
    base = st.mean(lake[d] for d in rest) - cr[0] * st.mean(qr) - cr[1] * st.mean(v * v for v in qr)
    off = lambda d: lake[d] - (base + cr[0] * river[d] + cr[1] * river[d] ** 2)
    before = [d for d in days if "2026-05-25" <= d <= "2026-05-28"]
    after = [d for d in days if "2026-05-30" <= d <= "2026-06-02"]
    rise = st.mean(pond[d] for d in after) - st.mean(pond[d] for d in before)
    moved = st.mean(off(d) for d in after) - st.mean(off(d) for d in before)
    print(f"\npond refill: pond {st.mean(pond[d] for d in before):.2f} m (25-28 May) to "
          f"{st.mean(pond[d] for d in after):.2f} m (30 May-2 Jun), a rise of {rise:.2f} m")
    print(f"  lake, relative to what river flow predicts: {100 * st.mean(off(d) for d in before):+.0f} cm before, "
          f"{100 * st.mean(off(d) for d in after):+.0f} cm after; moved {100 * moved:+.0f} cm "
          f"({100 * moved / rise:+.0f}% of the pond's rise; fit RMSE {100 * rmse_r:.0f} cm)")
    print(f"  river over those days: {st.mean(river[d] for d in before):.0f} to {st.mean(river[d] for d in after):.0f} m³/s")

    turb = sorted(float(r["turbined_cms"]) for r in rel_rows if r["turbined_cms"] is not None)
    pct = lambda f: turb[int(len(turb) * f)]
    print(f"\nBryson turbined flow, hourly: median {pct(.5):.0f}, 95th percentile {pct(.95):.0f}, "
          f"99th {pct(.99):.0f} m³/s")
    peak = [d for d in days if d <= "2026-05-03"]
    rel_peak = st.mean(release[d] for d in peak)
    print(f"flood peak ({peak[0]} to {peak[-1]}): Bryson released {rel_peak:.0f} of {st.mean(river[d] for d in peak):.0f} m³/s "
          f"at Chenaux; with turbines at {TURBINE_CAP:.0f}, at least {100 * (rel_peak - TURBINE_CAP) / rel_peak:.0f}% must spill")

    # ---- figure: one unit per panel, no second axis
    x = [date.fromisoformat(d) for d in days]
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6), gridspec_kw={"width_ratios": [1.55, 1]})
    ax1.axhspan(*OLD_BAND, color=GREY, alpha=0.25, linewidth=0)
    ax1.plot(x, y, color=BLUE, linewidth=2.2)
    ax1.plot(x, p, color=DARK, linewidth=2.2)
    ax1.text(x[-1] + timedelta(days=3), y[-1], "Lac Coulonge", color=DARK, fontsize=10, va="center")
    ax1.text(x[-1] + timedelta(days=3), p[-1], "Bryson dam pond", color=DARK, fontsize=10, va="center")
    ax1.annotate('104.20 to 104.67 m: the "operating band"\nis the range of the first ten days of readings',
                 xy=(date(2026, 8, 1), 104.44), xytext=(date(2026, 7, 5), 104.95), fontsize=9, color=DARK,
                 arrowprops=dict(arrowstyle="-", color=GREY))
    ax1.annotate("29 to 30 May: the pond\nrises a metre in two days", xy=(date(2026, 5, 30), 104.6),
                 xytext=(date(2026, 6, 12), 103.92), fontsize=9, color=DARK, arrowprops=dict(arrowstyle="-", color=GREY))
    ax1.annotate(f"flood peak: lake {gaps[hi]:.1f} m\nabove the pond", xy=(x[0], y[0]),
                 xytext=(date(2026, 5, 20), 108.2), fontsize=9, color=DARK, arrowprops=dict(arrowstyle="-", color=GREY))
    ax1.set_ylabel("Level (m)")
    ax1.set_xlim(x[0], x[-1] + timedelta(days=58))
    ax1.xaxis.set_major_formatter(mdates.DateFormatter("%b"))
    ax1.xaxis.set_major_locator(mdates.MonthLocator())
    ax1.set_xticks([t for t in ax1.get_xticks() if mdates.num2date(t).date() <= x[-1]])
    ax1.set_title("Two different water levels", fontsize=12, fontweight="bold", loc="left")
    ax1.grid(alpha=0.25)

    ax2.scatter(q, [gaps[d] for d in days], s=14, color=BLUE, alpha=0.7, linewidths=0)
    ax2.set_xlabel("River flow at Chenaux (m³/s)")
    ax2.set_ylabel("Lac Coulonge above the Bryson dam pond (m)")
    ax2.set_ylim(0, None)
    ax2.set_title("The gap grows with the river", fontsize=12, fontweight="bold", loc="left")
    ax2.grid(alpha=0.25)

    fig.suptitle("The Bryson dam pond is not Lac Coulonge", fontsize=14, fontweight="bold", x=0.01, ha="left")
    fig.text(0.01, 0.005,
             "Daily means, " + days[0] + " to " + days[-1] + ". Sources: Hydro-Québec open data via cluster PostgREST "
             "(dam_levels 1-2964, dam_releases 3-46); Quebec MSP Vigilance (river_readings 1195);\n"
             "ORRPB daily flow at Chenaux (orrpb_station_history). Compiled " + STAMP + ".",
             fontsize=8, color=GREY)
    plt.tight_layout(rect=(0, 0.05, 1, 0.95))
    OUTDIR.mkdir(parents=True, exist_ok=True)
    out = OUTDIR / f"{STAMP}_bryson_pond_is_not_the_lake.png"
    plt.savefig(out, dpi=140)
    plt.close()
    print(f"\nwrote {out}")


if __name__ == "__main__":
    main()

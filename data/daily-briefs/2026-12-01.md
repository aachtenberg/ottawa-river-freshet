# Daily brief — 2026-12-01

*Generated automatically at 22:00 UTC. See `freshet-public/docs/analysis/Freshet_2026_Complete_Summary.md` for project context.*

*Data sources: cluster proxy (`freshet.xgrunt.com/history/`) HTTP 200 ✓ (probed: proxy HTTP 200/116b, upstream HTTP 200 ✓). ORRPB conditions forecast HTTP 200 ✓ (probed: HTTP 200/128,658b; forecast UPDATED Dec 1 3:16 PM EST; next Dec 8). Vigilance 1195: proxy ingest T21 UTC Dec 1 fresh. V3 posterior: ran successfully (exit 0; anchors on asof 2026-06-07 — 177 days stale, unchanged). Pipeline: detached HEAD (tenth consecutive episode); resolved via `git checkout main` + `git pull --ff-only` before commit.*

---

## In plain language

### Upstream — the upper basin

Day 213 of post-peak recession. Two corrections are owed from yesterday's brief.

The Témiscaming outflow for November 30 finalized at 409 cubic metres per second — the provisional figure of 450 overstated the magnitude by 10%, though the core conclusion was correct: the sub-400 streak ended at Day 14 (November 16–29) as the provisional indicated. Today's preferred figure is 418 cubic metres per second (the midnight PSPC snapshot), consistent with the November 30 finalized 409. The database's ORRPB-sourced provisional for today shows 569 — but it disagrees with PSPC by 151 cubic metres per second (more than the 50 m³/s threshold requiring PSPC precedence), and both the Témiscaming reservoir level (down only 1 centimetre overnight) and downstream stations (Mattawa trending slightly down) are inconsistent with a surge to 569. The PSPC midnight figure of 418 is the reliable anchor for today; the ORRPB provisional is flagged as likely inflated and will be confirmed tomorrow.

The Témiscaming outflow is modestly above its recent post-freshet lows: 409–418 cubic metres per second represents 213 days of recession since the May 2 peak of 2,741. Mid-valley levels at Mattawa and Pembroke edged down slightly (3 cm and 2 cm respectively), consistent with continued post-peak recession. All major reservoirs were essentially flat overnight, with only two showing modest drawdown (Kipawa −4 cm, Lady Evelyn −3 cm). Normal late-autumn holding posture; no retention event.

### At the property — Lac Coulonge / Mansfield

The gauge at Fort-Coulonge held essentially flat at 106.022 metres — up just 0.1 centimetres from the same hour yesterday. This is consistent with the ORRPB's updated weekly forecast (released this afternoon), which now calls for flows and levels to "remain fairly stable or slightly decrease" — a direction change from last week's "slightly increase" language.

The dam pond at the Bryson Generating Station, located well downstream of Lac Coulonge at the end of a winding reach past the south end of the lake, edged down 5 centimetres to 105.54 metres — now Day 187 outside the normal operating band, still roughly 87 centimetres above the band ceiling. Spillway flow ticked up modestly (63 versus 54 cubic metres per second). No anomalous posture. The basin remains fully normal with no flood concerns anywhere.

---

## TL;DR

**CORRECTION (Nov 30 Témiscaming prov magnitude):** prov 450 → final **409 m³/s** (above 400; streak-break conclusion correct; magnitude overstated ~10%). Sub-400 streak D14 confirmed ended Nov 29.

**CORRECTION (Nov 30 Carillon projection):** Yesterday projected ~1,500–1,600 m³/s based on HQ hourly run-of-day extrapolation (T16–T17 data was initially missing). ORRPB finalized: **1,244 m³/s**. HQ turbined-dispatch hourly mean (all 24h now in DB) = **1,486 m³/s** — systematic ~16% offset vs ORRPB daily confirmed. HQ hourly → ORRPB daily projection methodology should not be used for Carillon.

**Today (Day 213):** Lac Coulonge T21 **106.022 m** (+0.1 cm vs T21 Nov 30 106.021; etat 0, 98 cm below pre-alert). ORRPB daily Dec 1 **106.02 m** (matches ✓). Bryson T19: total **360.89 m³/s** (+2.75%), spill **63.14 m³/s** (+16.1% — flag); spill share **17.49%** (+2.0 pp); headpond T20 **105.54 m** (−5 cm; Day 187 above band). Hull dock T20 **41.31 m** (INACTIVE Day 190; 130 cm below trigger). Carillon T20 **1,413.86 m³/s**; ORRPB prov **1,474** (D1 partial). Témiscaming PSPC T00 **418 m³/s** (pref; ORRPB prov 569 disagrees 151 m³/s — PSPC preferred per protocol; both above 400, Day 2 since streak ended). Paugan **196.33 m³/s** (−8.9% — flag). Reservoir balance: **2 falling · 12 steady · 0 rising**. ORRPB forecast UPDATED Dec 1: "stable or slightly **decrease**" (prev "slightly increase") — direction change; next Dec 8.

---

## Lac Coulonge (the property gauge, Vigilance 1195)

*Source: proxy `river_readings` station 1195 T21 UTC Dec 1 (PRIMARY); `orrpb_river_levels lake-coulonge` Dec 1 (cross-check).*

| Metric | Value |
|---|---|
| Current level (Vigilance T21 UTC Dec 1) | **106.022 m** |
| ORRPB daily Dec 1 | 106.02 m |
| ORRPB daily Nov 30 (finalized) | 106.00 m |
| 24h delta (T21 Dec 1 vs T21 Nov 30 106.021) | **+0.1 cm (flat)** |
| Flood state | **etat 0 — fully normal** |
| Distance to pre-alert (107.00 m) | 97.8 cm below |
| Distance to minor flood (107.50 m) | 147.8 cm below |

---

## Bryson operating posture (HQ open-data)

*Source: `dam_releases?site_id=eq.3-46` + `dam_levels?station_id=eq.1-2964` and `eq.1-2965`. Today: T19 (releases) / T20 (levels) UTC Dec 1. Yesterday: T19/T20 Nov 30 as reported.*

| Metric | Today (T19/T20 Dec 1) | Yesterday (T19/T20 Nov 30) | Δ |
|---|---|---|---|
| Total release (m³/s) | **360.89** | 351.24 | +9.65 (+2.75%) |
| Turbined (m³/s) | **297.75** | 296.84 | +0.91 (flat) |
| Spilled (m³/s) | **63.14** | 54.40 | **+8.74 (+16.1% — flag >5%)** |
| Spill share (%) | **17.49%** | 15.49% | +2.0 pp |
| Headpond / amont (m) | **105.54** (T20) | 105.59 (T20 Nov 30) | −5 cm |
| Tailwater / aval (m) | **86.99** (T20) | 86.99 (T20 Nov 30) | flat |
| Δh (head differential, m) | **18.55** | 18.60 | −5 cm |

Headpond 105.54 m — 87 cm above the 104.67 m band ceiling. Day 187 above operating band. No change in breach trajectory; ongoing status.

---

## Main-stem cascade (HQ centrales, m³/s total release)

*Source: `latest_dam_releases` T19–T20 UTC Dec 1.*

| Site | Total (m³/s) | Spill % | Δ vs yesterday |
|---|---|---|---|
| Première-Chute (3-33) | **250.22** | 0% | −1.7% (flat) |
| Quinze (3-31) | **246.84** | 0.4% (1.00 m³/s) | −1.7% (flat) |
| Îles (3-32) | **241.15** | 0% | −3.2% (flat) |
| Rapide-2 (3-29) | **159.34** | 0% | +1.5% (flat) |
| Rapide-7 (3-28) | **158.40** | 0% | flat |
| Bryson (3-46) | **360.89** | **17.49%** | +2.75%; spill +16.1% (see above) |
| Paugan — Gatineau R. (3-65) | **196.33** | 0% | **−8.9% — flag >5%** |
| Rapides-Farmers — Gatineau mouth (3-67) | **228.48** | 0% | +0.7% (flat) |
| **Carillon — basin terminal (3-60)** | **1,413.86** T20 | 0% | ORRPB prov Dec 1 = 1,474 m³/s (Day 1 partial); Nov 30 final = 1,244 m³/s |

### Carillon retro check (Nov 30)

Yesterday predicted Carillon Nov 30 final ~1,500–1,600 m³/s based on HQ hourly run-of-day extrapolation (T16–T17 data was absent at brief time; T18 HQ reading showed 2,219 m³/s). Full 24-hour HQ hourly data now in DB: T16=1,638, T17=1,870, T18=2,034, T19=1,985, T20=1,868, T21=1,783, T22=1,783, T23=1,695 m³/s. HQ hourly mean = **1,486 m³/s**. ORRPB finalized: **1,244 m³/s** (Δ −242 m³/s, −16%).

**Methodology correction:** HQ turbined-dispatch hourly values at Carillon systematically exceed the ORRPB daily average by ~15–20%. The two are different metrics (HQ: instantaneous turbine discharge; ORRPB: computed daily river flow including storage/routing effects). Projecting ORRPB daily from HQ hourly run-of-day at Carillon is unreliable. This methodology is retired; Carillon daily totals will be reported as ORRPB figures only, without run-of-day projection.

---

## Upper basin watch (Témiscaming + mid-valley)

*Sources: `orrpb_river_flows` (temiscaming); `reservoir_readings` (timiskaming PSPC cross-check); `orrpb_river_levels` (mattawa, pembroke). All cluster proxy HTTP 200 ✓.*

| Metric | Today / Latest | 7 d ago (Nov 24) | Δ | Milestone |
|---|---|---|---|---|
| Témiscaming Dec 1 — PSPC T00 (preferred, m³/s) | **418** | 358 (Nov 24 fin) | +60 (+16.8%) | Day 2 above 400; sub-400 streak D14 ended Nov 29 |
| Témiscaming Dec 1 — ORRPB prov (m³/s) | **569** | — | — | **Disagrees with PSPC by 151 m³/s — PSPC preferred; prov likely inflated (see guardrail note below)** |
| Témiscaming Nov 30 — ORRPB finalized (m³/s) | **409** | — | — | Above 400; prov was 450 (overstated by 41) |
| Quinze release → into lake (m³/s) | **246.84** (T19) | 251.15 (Nov 24) | −1.7% | Slight decline; flat |
| Barrière 3-24 / Cabonga 3-62 (m³/s) | 0 / 6.37 | 0 / ~6 | unchanged | No diversion state change |
| Mattawa level (m) | **152.31** (Dec 1) | 152.33 (Nov 24 fin) | −2 cm | −3 cm vs Nov 30 (152.34); steady decline |
| Pembroke level (m) | **111.10** (Dec 1) | 111.08 (Nov 24 fin) | +2 cm | −2 cm vs Nov 30 (111.12); direction only |

**Provisional sanity check (Témiscaming ORRPB prov 569 vs PSPC T00 418):**
Per guardrail (≥25% change and ≥150 m³/s above finalized Nov 30 = 409): (1) PSPC T00 is 418 — directly contradicts 569 (disagrees by 151 m³/s, within same 24-h window); (2) Témiscaming PSPC reservoir level T00 Dec 1 = 178.63 m (down 1 cm from 178.64 Nov 30) — consistent with outflow ~418, not 569; (3) Mattawa Dec 1 = 152.31 m (down 3 cm) — no surge signal; (4) downstream stations flat-to-declining throughout. All four checks fail to corroborate 569. PSPC T00 = 418 is the preferred today figure; ORRPB provisional 569 is not headlined and is confirmed tomorrow per standard protocol.

**Reservoir balance (Nov 30 T00 → Dec 1 T00):**

| Reservoir | Nov 30 (T00) | Dec 1 (T00) | Δ | Status |
|---|---|---|---|---|
| Baskatong | 219.15 m | **219.14 m** | −1 cm | Steady |
| Dozois | 341.94 m | **341.94 m** | 0 cm | Steady |
| Rapide-7 | 308.94 m | **308.94 m** | 0 cm | Steady |
| Quinze | 262.85 m | **262.84 m** | −1 cm | Steady |
| Kipawa | 268.89 m | **268.85 m** | −4 cm | Falling |
| Témiscaming (PSPC) | 178.64 m | **178.63 m** | −1 cm | Steady |
| Des Joachims | 152.14 m | **152.14 m** | 0 cm | Steady |
| Cabonga | 359.68 m | **359.68 m** | 0 cm | Steady |
| Mitchinamecus | 379.21 m | **379.21 m** | 0 cm | Steady |
| Kiamika | 266.48 m | **266.48 m** | 0 cm | Steady |
| Poisson Blanc | 200.69 m | **200.70 m** | +1 cm | Steady |
| Lady Evelyn | 288.99 m | **288.96 m** | −3 cm | Falling |
| Bark Lake (OPG) | 313.31 m | **313.29 m** | −2 cm | Steady (boundary) |
| Timiskaming (WSC) | 178.55 m | **178.55 m** | 0 cm | Steady |

**Balance: 2 falling · 12 steady · 0 rising** (Kipawa −4 cm, Lady Evelyn −3 cm). No reservoir rising >10 cm/day. Normal late-autumn drawdown posture.

**Milestone bookkeeping (W48 rollup Nov 29 anchor + DB-verified chain):**

| Milestone | W48 close (Nov 29) | Nov 30 | **Dec 1** |
|---|---|---|---|
| Days since May 2 peak (2,741 m³/s) | 211 | 212 | **213** |
| Bryson amont above band (104.67 m) | 185 | 186 | **187** |
| §15.3.5.1 trigger INACTIVE | 188 | 189 | **190** |
| Témiscaming sub-400 streak | D14 final 373 ✓ (streak complete) | D15 final 409 — streak ended (above 400; prov 450 overstated by 41 m³/s) | PSPC T00 418 — Day 2 above 400; ORRPB prov 569 unreliable, confirm tomorrow |

---

## Carillon §15.3.5.1 directive check

*Source: `dam_levels?station_id=eq.1-3675` and `eq.1-2968` — cluster proxy HTTP 200 ✓, T20 UTC Dec 1.*

| Metric | Value | Threshold | Status |
|---|---|---|---|
| Hull dock (Gatineau, 1-3675) | **41.31 m** | 42.61 m servitude | **BELOW — trigger INACTIVE Day 190** (130 cm below trigger; −3 mm vs T20 Nov 30 41.34 m) |
| Carillon amont (1-2968) | **41.12 m** | 40.08 m spring-flood ceiling (when Hull > 42.61) | Ceiling NOT in effect — trigger inactive |

§15.3.5.1 continuously inactive. Hull dock holding steady at ~41.31–41.34 m.

---

## Reservoir storage (latest_reservoir_readings)

*Source: cluster proxy `reservoir_readings` HTTP 200 ✓ — T00 UTC Dec 1.*

| Reservoir | Nov 30 (T00) | Dec 1 (T00) | Δ | Note |
|---|---|---|---|---|
| Baskatong | 219.15 m | **219.14 m** | −1 cm | Steady |
| Témiscaming (PSPC) | 178.64 m | **178.63 m** | −1 cm | Steady (level consistent with ~418 m³/s outflow, not 569) |
| Dozois | 341.94 m | **341.94 m** | 0 cm | Steady |
| Bark Lake (OPG) | 313.31 m | **313.29 m** | −2 cm | Steady |

No reservoir rising >10 cm/day. No active retention posture.

---

## ORRPB forecast (today vs Nov 30 brief)

*Source: `ottawariver.ca/conditions/?display=forecast` — HTTP 200 ✓ (probed: HTTP 200/128,658b). Last Update: 2026-12-01 3:16 PM EST (2026-12-01T20:16:00Z UTC). Next Update: 2026-12-08 4:00 PM EST (2026-12-08T21:00:00Z UTC). Cadence: weekly. `forecast/latest.json` mode=`weekly-notice`.*

**UPDATED from Nov 24 (this is the expected Dec 1 update):**

> *"Flows and water levels along the main stem of the Ottawa River are close to seasonal values for this time of year. Flows and levels are expected to remain fairly stable or slightly decrease over the coming week, depending on locations. At some locations, water levels are below navigational chart datums. See the SPECIAL FEATURE section on our Home Page for our summertime message."*

**Change from prior week:** "slightly **decrease**" replaces "slightly **increase**" — forecast direction reversed from last week. No flood-watch language. No change to Lac Coulonge / Britannia / Carillon-specific numeric forecasts (none given; seasonal-language-only mode). Next update Dec 8.

---

## Anomaly flags

1. **CORRECTION: Témiscaming Nov 30 prov 450 → final 409 m³/s.** Magnitude overstated by ~10% (41 m³/s). The streak-break conclusion was correct (409 > 400), but the specific value was wrong. Standard retro correction.
2. **CORRECTION: Carillon Nov 30 projection ~1,500–1,600 → actual ORRPB daily 1,244 m³/s.** HQ hourly mean for full day = 1,486 m³/s — the ORRPB daily value is ~16% lower. Run-of-day projection methodology from HQ hourly data retired for Carillon (see cascade section).
3. **Témiscaming ORRPB/PSPC discrepancy: 569 vs 418 m³/s (151 m³/s gap).** PSPC is preferred per protocol. ORRPB prov 569 fails all four sanity checks. Confirm tomorrow.
4. **ORRPB forecast direction change:** "slightly decrease" (was "slightly increase") — first direction reversal in the forecast since mid-November.
5. **Paugan −8.9%:** Gatineau dispatch reduced from 215.51 to 196.33 m³/s. Flaggable per threshold (>5%). Likely dispatch scheduling; no hydrological anomaly.
6. **Bryson spill +16.1%:** From 54.40 to 63.14 m³/s. Flaggable per threshold. Total release only +2.75%; headpond ticked down 5 cm. No threshold implications.

No flood-risk implications at any point in the basin. Lac Coulonge etat 0, 98 cm below pre-alert. §15.3.5.1 trigger inactive Day 190.

---

## Notes

- **Day 213** since the May 2 freshet peak (2,741 m³/s).
- **Témiscaming sub-400 streak ended D14:** Sub-400 period confirmed November 16–29 (14 days). The pattern of PSPC T00 provisional inflation continues: Nov 30 prov 450 overstated final 409 by 41 m³/s. For Dec 1, the ORRPB prov (569) is likely similarly inflated; PSPC T00 (418) is the reliable anchor.
- **Carillon methodology update:** HQ hourly turbined dispatch at Carillon is not equivalent to ORRPB daily average river flow. The gap (~16% = ~240 m³/s) makes extrapolation unreliable. Carillon daily values are ORRPB-sourced only going forward; no run-of-day HQ projection.
- **V3 posterior CSV stale:** anchors on asof 2026-06-07 (177 days stale). `freshet-forecast.json` regenerated without change. Human queue item 5 (W47 rollup / V3 CSV update) remains unresolved.
- **Pipeline: detached HEAD (tenth consecutive episode).** Resolved as usual. Root cause unresolved — the weekly rollup routine (which committed W48 to main) apparently left this session's git state detached.
- **ORRPB next update Dec 8.** Weekly schedule (Nov 24 → Dec 1 → Dec 8).

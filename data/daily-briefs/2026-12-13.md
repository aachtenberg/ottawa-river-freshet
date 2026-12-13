# Daily brief — 2026-12-13

*Generated automatically at 23:00 UTC. See `freshet-public/docs/analysis/Freshet_2026_Complete_Summary.md` for project context.*

*Data sources: cluster proxy (`freshet.xgrunt.com/history/`) HTTP 200 ✓. ORRPB forecast HTTP 200 ✓ (unchanged from Dec 8; next update Dec 15). Vigilance 1195: proxy ingest T21 UTC Dec 13 fresh. V3 posterior: ran successfully (exit 0; anchors on asof 2026-06-07 — 189 days stale, unchanged — W50 human-queue item #5 unresolved).*

---

## In plain language

### Upstream — the upper basin

The water draining from Lake Témiscaming has been holding in the 400–460 cubic-metre-per-second range for the past seven days — routine late-autumn flow, neither rising sharply nor falling off. Yesterday's provisional reading of 519 m³/s has finalized at 449 m³/s (see correction below), which keeps the seventh-consecutive above-400-flow day on track. Today's figure sits at 399 m³/s in the ORRPB table — a partial-day running average — while the PSPC operator level reads 461 m³/s at the same time; the two sources disagree by 62 m³/s, so the true daily average will land somewhere between those figures when finalized. The upper-basin reservoirs are mostly steady, with three mid-valley operator pools (Dozois, Quinze, and Des Joachims) each rising a few centimetres — a normal refill posture for winter operations.

### At the property — Lac Coulonge / Mansfield

The gauge at Fort-Coulonge, which measures water levels at the property reach, read 106.22 metres at 9 PM Eastern time — essentially flat relative to yesterday, with less than a centimetre of change over the past 24 hours. The property is sitting nearly 78 centimetres below the pre-alert level and more than 128 centimetres below the minor-flood threshold. Fully normal off-season conditions. The dam pond at the Bryson Generating Station — well downstream along the lake's south outlet — is holding the same mostly-turbine operating posture as the past several days, with no meaningful change in total discharge or spill share.

---

## TL;DR

**CORRECTION: Dec 12 Témiscaming prov 519 → final 449 m³/s (−70 m³/s, outside 50 m³/s band; D6 above-400 confirmed, 449 > 400).**

**Day 225.** Steady state. Lac Coulonge T21 **106.221 m** (+0.8 cm vs T21 Dec 12; etat 0, 77.9 cm below pre-alert). Bryson posture unchanged (<5% change in all series). Headpond **105.57 m** (D199 above band). Hull **41.48 m** INACTIVE D202. Carillon T19 **1590.11 m³/s** (0% spill). Témiscaming D7 orrpb prov **399 m³/s** / PSPC T00 **461 m³/s** (discrepancy 62 m³/s, >50 flag; prefer PSPC direction; above-400 D7 prov likely). Reservoir: **2 falling · 9 steady · 3 rising**. ORRPB forecast unchanged (next Dec 15).

---

## Lac Coulonge (the property gauge, Vigilance 1195)

*Source: proxy `river_readings` station 1195 T21 UTC Dec 13 (PRIMARY).*

| Metric | Value |
|---|---|
| Current level (Vigilance T21 UTC Dec 13) | **106.221 m** |
| 24h delta (T21 Dec 13 vs T21 Dec 12 106.213 m — exact 24h match) | **+0.8 cm** |
| Flood state | **etat 0 — fully normal** |
| Distance to pre-alert (107.00 m) | 77.9 cm below |
| Distance to minor flood (107.50 m) | 127.9 cm below |

---

## Bryson operating posture (HQ open-data)

*Source: `dam_releases?site_id=eq.3-46` + `dam_levels?station_id=eq.1-2964/1-2965`. Today: T19/T20 UTC Dec 13. Yesterday: T19/T20 UTC Dec 12 (precise 24h match).*

| Metric | Today (T19/T20 Dec 13) | Yesterday (T19/T20 Dec 12) | Δ |
|---|---|---|---|
| Total release (m³/s) | **451.18** | 447.10 | +4.08 (+0.9%) |
| Turbined (m³/s) | **296.85** | 296.98 | −0.13 (−0.04%) |
| Spilled (m³/s) | **154.33** | 150.12 | +4.21 (+2.8%) |
| Spill share (%) | **34.2%** | 33.6% | +0.6 pp |
| Headpond / amont (m) | **105.57** (T20) | 105.58 (T20 Dec 12) | −1 cm |
| Tailwater / aval (m) | **87.25** (T20) | 87.24 (T20 Dec 12) | +1 cm |
| Δh (head differential, m) | **18.32** | 18.34 | −0.02 m |

No change exceeds the 5% flag threshold in any series. Posture unchanged from prior days. Headpond 105.57 m — 90 cm above the 104.67 m band ceiling; Day 199 above operating band.

---

## Main-stem cascade (HQ centrales, m³/s total release)

*Source: `latest_dam_releases` T19/T20 UTC Dec 13.*

| Site | Total (m³/s) | Spill % |
|---|---|---|
| Première-Chute (3-33) | **284.96** | 0% |
| Quinze (3-31) | **277.86** | 0.4% (1.1 m³/s, trace) |
| Îles (3-32) | **284.73** | 0% |
| Rapide-2 (3-29) | **239.22** | 0% |
| Rapide-7 (3-28) | **240.46** | 0% |
| Bryson (3-46) | **451.18** | **34.2%** (154.33 m³/s spill; +0.6 pp from yesterday) |
| Paugan — Gatineau R. (3-65) | **268.82** | 0% |
| Rapides-Farmers — Gatineau mouth (3-67) | **276.44** | 0% |
| **Carillon — basin terminal (3-60)** | **1590.11** | 0% |

---

## Upper basin watch (Témiscaming + mid-valley)

*Sources: `orrpb_river_flows` (temiscaming); `reservoir_readings` (timiskaming PSPC cross-check); `orrpb_river_levels` (mattawa, pembroke). All cluster proxy HTTP 200 ✓.*

| Metric | Today / Latest | 7 d ago (Dec 6) | Δ | Milestone / Note |
|---|---|---|---|---|
| Témiscaming Dec 13 — orrpb prov | **399 m³/s** | 385 (Dec 6 final) | +14 (7-day, prov) | Provisional partial-day; +14 m³/s vs Dec 6; −50 m³/s vs Dec 12 final 449 (−11%, below 25%/150 threshold; no mandatory sanity check) |
| Témiscaming Dec 13 — PSPC T00 cross-check | **461 m³/s** | — | — | **Discrepancy 62 m³/s vs orrpb prov 399 (>50 m³/s flag; prefer PSPC direction for today)**; flow likely 420–460 m³/s when finalized |
| Témiscaming Dec 12 — FINALIZED | **449 m³/s** | — | — | **D6 above-400 CONFIRMED.** Prov was 519; final 449 (−70 m³/s, outside 50 m³/s band — REVISED; see correction in TL;DR). |
| Quinze release → into lake (m³/s) | **277.86** (T19) | — | — | Modest increase from Dec 12 266.62; trace spill (1.1 m³/s, 0.4%) |
| Barrière 3-24 / Cabonga 3-62 (m³/s) | 0 / 6.4 | 0 / ~6 | unchanged | Barrière closed; no diversion state change |
| Mattawa level (m) | **152.57** (Dec 13, prov) | 152.35 (Dec 6) | +22 cm (7-day) | Dec 12 final 152.45; Dec 13 prov +12 cm vs Dec 12 final. **Treat as provisional** per T00 artifact pattern (W49 item #3: ≥5 cm prov moves unconfirmed until next day); +12 cm is above the ARTIFACT signature threshold, so held from TL;DR headline. |
| Pembroke level (m) | **111.13** (Dec 13) | 111.13 (Dec 6) | 0 cm (7-day) | Dec 12: 111.22; Dec 13: −9 cm. Direction: falling. No flood threshold data. |

**Dec 12 retro-checks (mandatory):**

| Metric | Dec 12 prov (yesterday's brief) | Dec 12 final (DB) | Δ | Verdict |
|---|---|---|---|---|
| Témiscaming PSPC | 519 m³/s | **449 m³/s** | −70 m³/s | **REVISED** (outside 50 m³/s band; D6 above-400 unaffected, 449 > 400) |
| Mattawa | 152.41 m (held as provisional) | **152.45 m** | +4 cm | **CONFIRMED** (clean; brief correctly held provisional; +4 cm diff normal) |

**Above-400 streak (D1–D7):**

| Day | Date | Flow (m³/s) | Status |
|---|---|---|---|
| Last sub-400: Dec 6 (D21): 385 final | — | — | — |
| D1 above-400 | Dec 7 | 407 (DB final) | Confirmed |
| D2 | Dec 8 | 419 (DB final) | Confirmed |
| D3 | Dec 9 | 419 (DB final) | Confirmed |
| D4 | Dec 10 | 425 (DB final) | Confirmed |
| D5 | Dec 11 | 415 (DB final) | Confirmed |
| D6 | Dec 12 | 449 (DB final; prov 519 → 449, REVISED outside band; above-400 unaffected) | Confirmed |
| D7 prov | Dec 13 | 399 (orrpb prov) / 461 (PSPC T00) | Provisional — PSPC direction suggests above-400; orrpb partial-day likely understated |

*Note: Dec 11 orrpb_river_flows DB now reads 415 m³/s (yesterday's brief reported 455 from PSPC T00 cross-check). Discrepancy 40 m³/s is below the 50 m³/s flag threshold; no correction required.*

**Reservoir balance (Dec 12 T00 → Dec 13 T00):**

| Reservoir | Dec 12 (T00) | Dec 13 (T00) | Δ | Status |
|---|---|---|---|---|
| Baskatong | 219.09 m | **219.08 m** | −1 cm | Steady |
| Dozois | 341.86 m | **341.90 m** | +3 cm | Rising |
| Rapide-7 | 308.96 m | **308.95 m** | −1 cm | Steady |
| Quinze | 262.98 m | **263.02 m** | +3 cm | Rising |
| Kipawa | 268.86 m | **268.88 m** | +1 cm | Steady |
| Témiscaming (PSPC) | 178.76 m | **178.74 m** | −2 cm | Steady |
| Timiskaming Haileybury | 178.74 m | **178.73 m** | −1 cm | Steady |
| Des Joachims | 152.22 m | **152.22 m** | +3 cm | Rising |
| Cabonga | 359.73 m | **359.70 m** | −3 cm | Falling |
| Mitchinamecus | 379.13 m | **379.11 m** | −2 cm | Steady |
| Kiamika | 266.50 m | **266.50 m** | 0 cm | Steady |
| Lady Evelyn | 288.76 m | **288.77 m** | +1 cm | Steady |
| Bark Lake (OPG) | 313.04 m | **313.03 m** | −1 cm | Steady |
| Poisson Blanc | 201.19 m | **201.16 m** | −3 cm | Falling |

**Balance: 2 falling · 9 steady · 3 rising** (Cabonga −3 cm, Poisson Blanc −3 cm falling; Dozois, Quinze, Des Joachims +3 cm rising). The three rising reservoirs are mid-valley operator pools — normal refill / dispatch posture for winter operations, not an anomaly.

**Milestone bookkeeping (W49 rollup Dec 6 anchor + DB-verified extension):**

| Milestone | W49 anchor (Dec 6) | Dec 7 | Dec 8 | Dec 9 | Dec 10 | Dec 11 | Dec 12 | **Dec 13** |
|---|---|---|---|---|---|---|---|---|
| Days since May 2 peak (2,741 m³/s) | 218 | 219 | 220 | 221 | 222 | 223 | 224 | **225** |
| Bryson amont above band (104.67 m) | 192 | 193 | 194 | 195 | 196 | 197 | 198 | **199** |
| §15.3.5.1 trigger INACTIVE | 195 | 196 | 197 | 198 | 199 | 200 | 201 | **202** |
| Above-400 streak | D21 (last sub-400) | D1 | D2 | D3 | D4 | D5 (confirmed) | D6 (confirmed) | **D7 prov** |

---

## Carillon §15.3.5.1 directive check

*Source: `dam_levels?station_id=eq.1-3675` and `eq.1-2968` — cluster proxy HTTP 200 ✓, T20 UTC Dec 13.*

| Metric | Value | Threshold | Status |
|---|---|---|---|
| Hull dock (Gatineau, 1-3675) | **41.48 m** | 42.61 m servitude | **BELOW — trigger INACTIVE Day 202** (113 cm below trigger; +10 cm from yesterday 41.38 m) |
| Carillon amont (1-2968) | **41.13 m** | 40.08 m spring-flood ceiling (when Hull > 42.61) | Ceiling NOT in effect — trigger inactive |

§15.3.5.1 continuously inactive. Day 202 without the trigger active.

---

## Reservoir storage (latest_reservoir_readings)

*Source: cluster proxy `reservoir_readings` HTTP 200 ✓ — T00 UTC Dec 13.*

| Reservoir | Dec 12 (T00) | Dec 13 (T00) | Δ | Note |
|---|---|---|---|---|
| Baskatong | 219.09 m | **219.08 m** | −1 cm | Steady |
| Témiscaming (PSPC) | 178.76 m | **178.74 m** | −2 cm | Steady |
| Dozois | 341.86 m | **341.90 m** | +3 cm | Rising — mid-valley refill, normal posture |
| Bark Lake (OPG) | 313.04 m | **313.03 m** | −1 cm | Steady |

No reservoir rising >10 cm/day. No active retention posture signal. Three mid-valley pools rising modestly (+3 cm each) is consistent with normal winter dispatch posture.

---

## ORRPB forecast (today vs yesterday)

*Source: `ottawariver.ca/conditions/?display=forecast` — HTTP 200 ✓. Last Update: 2026-12-08 3:08 PM EST (2026-12-08T20:08:00Z). Next Update: 2026-12-15 4:00 PM EST (2026-12-15T21:00:00Z). Cadence: weekly.*

**Unchanged from Dec 8 / Dec 9 / Dec 10 / Dec 11 / Dec 12 / today.** Forecast text:

> *"Flows and water levels along the main stem of the Ottawa River are below average at most locations for this time of year. Flows and levels are expected to remain fairly stable over the coming week."*

No new flood-risk language; stable outlook. Next update expected Dec 15.

---

## Anomaly flags

1. **CORRECTION: Dec 12 Témiscaming REVISED — prov 519 → final 449 m³/s (−70 m³/s, outside 50 m³/s band).** D6 above-400 confirmed (449 > 400); streak claim from yesterday's brief stands. No property-risk or property-reach implications. Noted in TL;DR.

2. **Dec 13 Témiscaming orrpb/PSPC discrepancy: 62 m³/s (>50 m³/s flag).** orrpb prov 399 vs PSPC T00 461 — partial-day averaging artifact likely. Final will resolve this. Preferred direction (PSPC 461) is above 400, consistent with the ongoing above-400 streak.

3. **§15.3.5.1 trigger INACTIVE Day 202; Bryson amont above band Day 199.** Ongoing status; no new change.

No flood-risk implications. Lac Coulonge etat 0, 77.9 cm below pre-alert.

---

## Notes

- **Day 225** since the May 2 freshet peak (2,741 m³/s).
- **§15.3.5.1 trigger INACTIVE Day 202.**
- **Dec 12 Témiscaming REVISED:** prov 519 → final 449 m³/s (−70 m³/s, outside 50 m³/s band; D6 above-400 unaffected). Mandatory correction opened the TL;DR.
- **Dec 12 Mattawa final 152.45 m:** prov 152.41 → final 152.45 (brief correctly held provisional; +4 cm diff, clean).
- **Dec 13 Mattawa prov 152.57 m:** +12 cm vs Dec 12 final 152.45. Per W49 item #3, moves ≥5 cm must be treated as provisional and are excluded from TL;DR headline band until confirmed in the next run. Reported in data table as provisional.
- **Dec 11 orrpb_river_flows DB revised:** now reads 415 m³/s (yesterday's brief reported Dec 11 at 455 from PSPC T00 cross-check). 40 m³/s discrepancy below 50 m³/s threshold; no correction chain required.
- **V3 posterior CSV stale (189 days at Dec 13 — W50; item #5 unresolved).** `freshet-forecast.json` regenerated (exit 0); thresholds remain at 1.0.
- **Pipeline:** Dec 13 is episode 17.

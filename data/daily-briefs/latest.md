# Daily brief — 2026-12-14

*Generated automatically at 23:00 UTC. See `freshet-public/docs/analysis/Freshet_2026_Complete_Summary.md` for project context.*

*Data sources: cluster proxy (`freshet.xgrunt.com/history/`) HTTP 200 ✓. ORRPB forecast HTTP 200 ✓ (unchanged from Dec 8; next update Dec 15). Vigilance 1195: proxy ingest T21 UTC Dec 14 fresh. V3 posterior: ran successfully (exit 0; anchors on asof 2026-06-07 — 190 days stale, unchanged — W50 rollup not yet published; using W49 anchor + daily chain).*

---

## In plain language

### Upstream — the upper basin

Water draining from Lake Témiscaming finalized at 440 cubic metres per second for December 13 — confirming the eighth consecutive day above the 400 m³/s mark. Today's provisional reading sits at 523 m³/s, a step up from yesterday's final that reflects a partial-day running average and will be revised when finalized tomorrow. That figure alone doesn't trigger the mandatory sanity-check thresholds (the increase is about 83 m³/s or 19% — below both the 25% and 150 m³/s thresholds), and the lake level at Témiscaming is rising slightly, consistent with the inflow running a bit higher than outflow. Upper-basin and mid-valley reservoirs are almost universally steady — thirteen of fourteen pools changed by two centimetres or less overnight, with only the Témiscaming reservoir itself showing a modest three-centimetre rise. That's a normal winter dispatch posture, not an accumulation event.

A note of caution on the Mattawa gauge: today's reading is 152.66 metres, up 14 centimetres from yesterday's finalized level. Per a well-documented artifact pattern at that gauge, single-day moves of this size routinely over-report on provisional data and are excluded from today's summary until tomorrow's finalization confirms the direction.

### At the property — Lac Coulonge / Mansfield

The gauge at Fort-Coulonge, which measures the water level at the property reach, read 106.220 metres at 9 PM Eastern time — essentially unchanged from 24 hours earlier (less than a tenth of a centimetre of change). The property sits 78 centimetres below the pre-alert level and 128 centimetres below the minor-flood threshold, fully in normal off-season territory.

The dam pond at the Bryson Generating Station — well downstream of the lake's south outlet, not visible from or adjacent to the Mansfield properties — is running at a slightly higher spill share today: 36.2% of outflow through the spillway versus 34.2% yesterday. The total release is up about 3% (from 451 to 465 cubic metres per second). The dam pond level itself is essentially unchanged at 105.56 metres. This is a minor operational adjustment, not a posture change with property implications. The ORRPB forecast remains unchanged, calling for stable conditions through the coming week.

---

## TL;DR

**Dec 13 retro: D7 above-400 CONFIRMED at 440 m³/s (prov 399/PSPC 461 → final 440; correctly held provisional, within PSPC direction band). D7 confirmed. Dec 13 Mattawa final 152.52 m (+7 cm vs Dec 12; prov 152.57 — brief correctly held provisional, +5 cm over-report clean).**

**Day 226.** Steady state. Lac Coulonge T21 **106.220 m** (−0.1 cm vs T21 Dec 13; etat 0, 78.0 cm below pre-alert). Bryson: spilled m³/s **+9.0%** (154.33→168.29; flag, see Anomaly 1); total +3.1%; headpond **105.56 m** (D200 above band). Hull **41.49 m** INACTIVE D203. Carillon T19 **1555.13 m³/s** (0% spill). Témiscaming D8 prov **523 m³/s** (PSPC T00; below 25%/150 sanity-check thresholds; D8 above-400 provisional). PSPC/orrpb aligned (no discrepancy). Reservoir: **0 falling · 13 steady · 1 rising** (Timiskaming PSPC +3 cm). ORRPB forecast unchanged (next Dec 15 — today's run precedes the update).

---

## Lac Coulonge (the property gauge, Vigilance 1195)

*Source: proxy `river_readings` station 1195 T21 UTC Dec 14 (PRIMARY).*

| Metric | Value |
|---|---|
| Current level (Vigilance T21 UTC Dec 14) | **106.220 m** |
| 24h delta (T21 Dec 14 vs T21 Dec 13 106.221 m — exact 24h match) | **−0.1 cm** |
| Flood state | **etat 0 — fully normal** |
| Distance to pre-alert (107.00 m) | 78.0 cm below |
| Distance to minor flood (107.50 m) | 128.0 cm below |

---

## Bryson operating posture (HQ open-data)

*Source: `dam_releases?site_id=eq.3-46` + `dam_levels?station_id=eq.1-2964/1-2965`. Today: T19/T20 UTC Dec 14. Yesterday: T19/T20 UTC Dec 13 (precise 24h match).*

| Metric | Today (T19/T20 Dec 14) | Yesterday (T19/T20 Dec 13) | Δ |
|---|---|---|---|
| Total release (m³/s) | **465.05** | 451.18 | +13.87 (+3.1%) |
| Turbined (m³/s) | **296.75** | 296.85 | −0.10 (−0.03%) |
| Spilled (m³/s) | **168.29** | 154.33 | **+13.96 (+9.0%) ⚠** |
| Spill share (%) | **36.2%** | 34.2% | +2.0 pp |
| Headpond / amont (m) | **105.56** (T20) | 105.57 (T20 Dec 13) | −1 cm |
| Tailwater / aval (m) | **87.30** (T20) | 87.25 (T20 Dec 13) | +5 cm |
| Δh (head differential, m) | **18.26** | 18.32 | −0.06 m |

Spilled m³/s exceeded the 5% flag threshold (+9.0%). Total release and turbined unchanged (< 5%). Headpond 105.56 m — 89 cm above the 104.67 m band ceiling; Day 200 above operating band. No headpond breach.

---

## Main-stem cascade (HQ centrales, m³/s total release)

*Source: `latest_dam_releases` T19/T20 UTC Dec 14.*

| Site | Total (m³/s) | Spill % |
|---|---|---|
| Première-Chute (3-33) | **285.04** | 0% |
| Quinze (3-31) | **278.05** | 0.4% (1.1 m³/s, trace) |
| Îles (3-32) | **283.37** | 0% |
| Rapide-2 (3-29) | **238.68** | 0% |
| Rapide-7 (3-28) | **155.30** | 0% |
| Bryson (3-46) | **465.05** | **36.2%** (168.29 m³/s spill; +2.0 pp from yesterday) |
| Paugan — Gatineau R. (3-65) | **277.40** | 0% |
| Rapides-Farmers — Gatineau mouth (3-67) | **305.16** | 0% |
| **Carillon — basin terminal (3-60)** | **1555.13** | 0% |

---

## Upper basin watch (Témiscaming + mid-valley)

*Sources: `orrpb_river_flows` (temiscaming); `reservoir_readings` (timiskaming PSPC cross-check); `orrpb_river_levels` (mattawa, pembroke). All cluster proxy HTTP 200 ✓.*

| Metric | Today / Latest | 7 d ago (Dec 7) | Δ | Milestone / Note |
|---|---|---|---|---|
| Témiscaming Dec 14 — orrpb/PSPC prov | **523 m³/s** | 407 (Dec 7 final) | +116 (7-day, prov) | Provisional partial-day T00; +83 m³/s vs Dec 13 final 440 (+18.9%; below 25%/150 sanity-check thresholds — no mandatory check required) |
| Témiscaming Dec 14 — PSPC T00 cross-check | **523 m³/s** | — | — | Same source as orrpb_river_flows; no discrepancy. Level 178.77 m (+3 cm vs Dec 13 T00 178.74 m). |
| Témiscaming Dec 13 — FINALIZED | **440 m³/s** | — | — | **D7 above-400 CONFIRMED.** Prov range 399–461; final 440 within PSPC direction band (−21 from PSPC 461). Correctly held provisional yesterday. |
| Quinze release → into lake (m³/s) | **278.05** (T19) | — | — | Steady; trace spill 1.1 m³/s (0.4%) |
| Barrière 3-24 / Cabonga 3-62 (m³/s) | 0 / 6.37 | 0 / ~6 | unchanged | Barrière closed; no diversion state change |
| Mattawa level (m) | **152.66** (Dec 14, prov) | 152.38 (Dec 7) | +28 cm (7-day, prov) | Dec 13 final 152.52 m (+7 cm vs Dec 12); Dec 14 prov +14 cm vs Dec 13 final. **Hold provisional** per W49 artifact pattern (≥5 cm single-day moves unconfirmed until next run). |
| Pembroke level (m) | **111.17** (Dec 14) | 111.19 (Dec 7) | −2 cm (7-day) | Dec 13: 111.17; Dec 14: 111.17 — flat. No flood threshold data. |

**Dec 13 retro-checks (mandatory):**

| Metric | Dec 13 figure (yesterday's brief) | Dec 13 final (DB) | Δ | Verdict |
|---|---|---|---|---|
| Témiscaming PSPC/orrpb | prov 399 (orrpb) / PSPC T00 461 — stated "above-400 prov likely, prefer PSPC" | **440 m³/s** | −21 m³/s from PSPC direction | **CONFIRMED** (within 50 m³/s of PSPC direction; above-400 D7 confirmed; brief correctly deferred conclusion) |
| Mattawa | 152.57 m (held as provisional — brief correctly excluded from TL;DR) | **152.52 m** | +5 cm over-report | **CONFIRMED** (direction: +7 cm vs Dec 12 final 152.45; brief correctly held provisional; over-report at threshold, clean) |

**Above-400 streak (D1–D8):**

| Day | Date | Flow (m³/s) | Status |
|---|---|---|---|
| Last sub-400: Dec 6 (D21): 375 final | — | — | — |
| D1 above-400 | Dec 7 | 407 (DB final) | Confirmed |
| D2 | Dec 8 | 419 (DB final) | Confirmed |
| D3 | Dec 9 | 419 (DB final) | Confirmed |
| D4 | Dec 10 | 425 (DB final) | Confirmed |
| D5 | Dec 11 | 455 (DB final; see note on revision below) | Confirmed |
| D6 | Dec 12 | 449 (DB final) | Confirmed |
| D7 | Dec 13 | 440 (DB final; prov 399/461 → 440, CONFIRMED; above-400 unaffected) | **Confirmed** |
| D8 prov | Dec 14 | 523 (PSPC T00, prov) | Provisional — below sanity-check thresholds |

**Reservoir balance (Dec 13 T00 → Dec 14 T00):**

| Reservoir | Dec 13 (T00) | Dec 14 (T00) | Δ | Status |
|---|---|---|---|---|
| Baskatong | 219.08 m | **219.07 m** | −1 cm | Steady |
| Dozois | 341.88 m | **341.86 m** | −2 cm | Steady |
| Rapide-7 | 308.94 m | **308.92 m** | −2 cm | Steady |
| Quinze | 263.01 m | **263.02 m** | +1 cm | Steady |
| Kipawa | 268.87 m | **268.87 m** | 0 cm | Steady |
| Témiscaming (Haileybury) | 178.74 m | **178.75 m** | +1 cm | Steady |
| Témiscaming (PSPC) | 178.74 m | **178.77 m** | +3 cm | Rising |
| Des Joachims | 152.22 m | **152.22 m** | 0 cm | Steady |
| Cabonga | 359.72 m | **359.73 m** | +1 cm | Steady |
| Mitchinamecus | 379.11 m | **379.10 m** | −1 cm | Steady |
| Kiamika | 266.49 m | **266.50 m** | +1 cm | Steady |
| Lady Evelyn | 288.77 m | **288.75 m** | −2 cm | Steady |
| Bark Lake (OPG) | 313.02 m | **313.02 m** | 0 cm | Steady |
| Poisson Blanc | 201.18 m | **201.18 m** | 0 cm | Steady |

**Balance: 0 falling · 13 steady · 1 rising** (Timiskaming PSPC +3 cm rising; all others within ±2 cm). The single rising reservoir (Timiskaming headwater) is consistent with slightly elevated inflow (523 m³/s prov outflow through slightly rising lake). Normal for this flow regime.

**Milestone bookkeeping (W49 rollup Dec 6 anchor + DB-verified extension):**

| Milestone | W49 anchor (Dec 6) | Dec 7 | Dec 8 | Dec 9 | Dec 10 | Dec 11 | Dec 12 | Dec 13 | **Dec 14** |
|---|---|---|---|---|---|---|---|---|---|
| Days since May 2 peak (2,741 m³/s) | 218 | 219 | 220 | 221 | 222 | 223 | 224 | 225 | **226** |
| Bryson amont above band (104.67 m) | 192 | 193 | 194 | 195 | 196 | 197 | 198 | 199 | **200** |
| §15.3.5.1 trigger INACTIVE | 195 | 196 | 197 | 198 | 199 | 200 | 201 | 202 | **203** |
| Above-400 streak | D21 (last sub-400) | D1 | D2 | D3 | D4 | D5 (confirmed) | D6 (confirmed) | D7 (confirmed) | **D8 prov** |

---

## Carillon §15.3.5.1 directive check

*Source: `dam_levels?station_id=eq.1-3675` and `eq.1-2968` — cluster proxy HTTP 200 ✓, T20 UTC Dec 14.*

| Metric | Value | Threshold | Status |
|---|---|---|---|
| Hull dock (Gatineau, 1-3675) | **41.49 m** | 42.61 m servitude | **BELOW — trigger INACTIVE Day 203** (112 cm below trigger; +1 cm from yesterday 41.48 m) |
| Carillon amont (1-2968) | **41.12 m** | 40.08 m spring-flood ceiling (when Hull > 42.61) | Ceiling NOT in effect — trigger inactive |

§15.3.5.1 continuously inactive. Day 203 without the trigger active.

---

## Reservoir storage (latest_reservoir_readings)

*Source: cluster proxy `reservoir_readings` HTTP 200 ✓ — T00 UTC Dec 14.*

| Reservoir | Dec 13 (T00) | Dec 14 (T00) | Δ | Note |
|---|---|---|---|---|
| Baskatong | 219.08 m | **219.07 m** | −1 cm | Steady |
| Témiscaming (PSPC) | 178.74 m | **178.77 m** | +3 cm | Rising — headwater absorption consistent with prov inflow step-up |
| Dozois | 341.88 m | **341.86 m** | −2 cm | Steady |
| Bark Lake (OPG) | 313.02 m | **313.02 m** | 0 cm | Steady |

No reservoir rising >10 cm/day. No active retention posture signal. Single rising reservoir (Timiskaming PSPC +3 cm) consistent with higher provisional inflow (523 m³/s).

---

## ORRPB forecast (today vs yesterday)

*Source: `ottawariver.ca/conditions/?display=forecast` — HTTP 200 ✓. Last Update: 2026-12-08 3:08 PM EST (2026-12-08T20:08:00Z). Next Update: 2026-12-15 4:00 PM EST (2026-12-15T21:00:00Z). Cadence: weekly.*

**Unchanged from Dec 8 / through today (seven days).** Forecast text:

> *"Flows and water levels along the main stem of the Ottawa River are below average at most locations for this time of year. Flows and levels are expected to remain fairly stable over the coming week."*

No new flood-risk language; stable outlook. Next update expected Dec 15 (tomorrow) — today's run precedes that update.

---

## Anomaly flags

1. **Bryson spilled m³/s +9.0% (154.33 → 168.29 m³/s; +13.96 m³/s).** Exceeds the 5% flag threshold. Total release +3.1% and spill share +2.0 pp (34.2% → 36.2%). Headpond essentially unchanged (105.56 m, −1 cm). Carillon dropped slightly (1590 → 1555 m³/s, −35 m³/s, −2.2% — not independently flaggable). Consistent with routine operational adjustment at high-headpond conditions; no headpond breach. No property-reach implication.

2. **§15.3.5.1 trigger INACTIVE Day 203; Bryson amont above band Day 200.** Ongoing status; no new change. Day 200 above band is a round-number milestone — no operational significance but worth noting for the record.

No flood-risk implications. Lac Coulonge etat 0, 78.0 cm below pre-alert.

---

## Notes

- **Day 226** since the May 2 freshet peak (2,741 m³/s).
- **§15.3.5.1 trigger INACTIVE Day 203; Bryson amont above band Day 200** (milestone).
- **Dec 13 Témiscaming CONFIRMED:** prov 399/PSPC 461 → final 440 m³/s. Within PSPC direction band (−21 m³/s). D7 above-400 confirmed. Yesterday's brief correctly held provisional.
- **Dec 13 Mattawa final 152.52 m:** prov 152.57 → final 152.52 (brief correctly held provisional; +5 cm over-report at threshold; +7 cm vs Dec 12 final 152.45 real). Clean.
- **Dec 14 Mattawa prov 152.66 m:** +14 cm vs Dec 13 final 152.52. Per W49 artifact pattern, hold provisional — excluded from TL;DR headline band until confirmed in next run.
- **Dec 11 orrpb_river_flows DB revised again:** yesterday's brief noted DB read 415 m³/s; today's DB query returns 455 m³/s. Second revision. 455 − 415 = 40 m³/s, below 50 m³/s correction threshold; above-400 either way. No correction required. This DB instability in the Dec 11 value is noted for the W50 rollup audit.
- **Des Joachims flow discrepancy:** DB `orrpb_river_flows` (OPG agency) shows 763 m³/s for Dec 14, while ORRPB conditions page shows 468 m³/s. The OPG source appears to reflect a real-time snapshot rather than a daily average; the ORRPB-page daily average (468 m³/s) is used as authoritative. Level (152.22–152.23 m) confirms pool is stable. Not headlined; data quality observation for the ingester.
- **V3 posterior CSV stale (190 days at Dec 14 — W50; item #5 unresolved).** `freshet-forecast.json` regenerated (exit 0); thresholds remain at 1.0.
- **Pipeline:** Dec 14 is episode 18. W50 rollup not yet published; using W49 anchor + Dec 7–13 brief chain.

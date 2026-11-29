# Daily brief — 2026-11-29

*Generated automatically at 23:02 UTC. See `freshet-public/docs/analysis/Freshet_2026_Complete_Summary.md` for project context.*

*Data sources: cluster proxy (`freshet.xgrunt.com/history/`) HTTP 200 ✓ (probed: HTTP 200). ORRPB conditions forecast HTTP 200 ✓ (probed: HTTP 200; forecast UNCHANGED from Nov 24 3:17 PM update; next Dec 1). Vigilance 1195: proxy ingest T21 UTC Nov 29 fresh. V3 posterior: ran successfully (exit 0; anchors on asof 2026-06-07 — 175 days stale, unchanged). Bryson/Carillon/cascade: `dam_releases` + `dam_levels` T19–T20 UTC Nov 29. Pipeline: detached HEAD (eighth consecutive episode); resolved via `git checkout main` + `git pull --ff-only` before commit.*

---

## In plain language

### Upstream — the upper basin

Day 211 of post-peak recession. Two corrections from yesterday's brief are required today.

First, the Témiscaming outflow for November 28 finalized at 391 cubic metres per second — still below 400 — extending the sub-400 streak to thirteen confirmed consecutive days (November 16 through 28). Yesterday's brief predicted "streak break highly likely" based on a provisional reading of 438 and a calculated minimum possible final of 401. Both turned out wrong: the final came in at 391, below even the calculated floor. This is now the third time in a row that the PSPC midnight-snapshot value has overpredicted the final daily average (November 15: prov 401 → final 375; November 27: prov 432 → final 395; November 28: prov 438 → final 391). The floor formula used in recent briefs assumed the midnight reading was a 22-hour running average, but it appears to be a point-in-time snapshot. That methodology has been retired; future streak-break claims will not use it.

Second, the Mattawa level for November 28 revised from the provisional 152.22 metres to a final of 152.36 — a 14-centimetre upward revision, consistent with the artifact pattern documented in the weekly rollup. This matches the expected correction that yesterday's brief explicitly flagged.

For today (November 29), the provisional Témiscaming daily flow is 405 cubic metres per second — above 400. Given the three-peat of false-break signals from midnight provisional readings, this is reported as provisional only. Confirmation comes tomorrow when the finalized daily value is published. Mid-valley levels at both Mattawa (152.33 m) and Pembroke (111.05 m) edged down a few centimetres from the November 28 finalized values. All major reservoirs stayed within two centimetres of their previous day's levels — normal late-autumn holding posture.

### At the property — Lac Coulonge / Mansfield

Fully normal. The gauge at Fort-Coulonge edged back down 1.6 centimetres from yesterday's reading to 105.980 metres — erasing the slight uptick of the prior two days. Still more than a metre below the first alert threshold, with no flood concern whatsoever.

The dam pond at the Bryson Generating Station, located well downstream of Lac Coulonge at the end of a winding reach past the south end of the lake, reduced its spillway flow from 42 to 32 cubic metres per second today — a partial reversal of the two-day spill-rise trend. The dam pond level slipped a centimetre to 105.54 metres, 87 centimetres above the top of the normal operating band. No change in Carillon's regulatory posture; the Hull dock gauge remains more than a metre below the trigger that would activate the spring-flood ceiling.

The ORRPB weekly forecast is unchanged from the November 24 update: flows and levels expected to remain fairly stable or slightly increase. Next update December 1.

---

## TL;DR

**CORRECTION (Nov 28 Témiscaming prov):** Yesterday's brief predicted D13 prov 438 → floor 401 → "streak break highly likely." Nov 28 finalized at **391 m³/s** (sub-400) — streak D13 also confirmed. Floor calculation methodology (treating PSPC midnight snapshot as 22-h running mean) has failed on three consecutive provisionals (Nov 15, Nov 27, Nov 28); methodology retired.

**CORRECTION (Nov 28 Mattawa):** Yesterday's Nov 28 prov = 152.22 m; final = **152.36 m** (+14 cm, artifact revision as flagged).

**Today (Day 211):** Lac Coulonge T21 **105.980 m** (−1.6 cm vs T21 Nov 28 105.996; etat 0, 102 cm below pre-alert). ORRPB daily Nov 29 **105.99 m** (matches ✓). Bryson T19: total **329.23 m³/s**, spill **9.76%** (32.14 m³/s; was 12.47% / 42.19 — reversal of recent rise); headpond **105.54 m** (−2 cm; Day 185 above band). Hull dock T20 **41.33 m** (+3 cm; INACTIVE **Day 188**, 128 cm below trigger). Carillon mean-through-T20 = **1,324.5 m³/s** (ORRPB prov 1,266 = T12 snapshot; Nov 28 final = 1,329; expected final today ~1,310–1,325 m³/s). Témiscaming **D14 prov 405 m³/s** (ORRPB/PSPC T00; above 400; floor calc retired — CONFIRM TOMORROW per standard retro). Rapide-2 **76.45 m³/s** / Rapide-7 **78.07 m³/s** (Day 3 at reduced level — stabilized, not flagging as new). Reservoir balance: **0 falling · 14 steady · 0 rising** (all ±2 cm). Forecast UNCHANGED (last Nov 24; next Dec 1).

---

## Lac Coulonge (the property gauge, Vigilance 1195)

*Source: proxy `river_readings` station 1195 T21 UTC Nov 29 (PRIMARY); `orrpb_river_levels lake-coulonge` Nov 29 (cross-check).*

| Metric | Value |
|---|---|
| Current level (Vigilance T21 UTC Nov 29) | **105.980 m** |
| ORRPB daily Nov 29 | 105.99 m |
| ORRPB daily Nov 28 (finalized) | 105.99 m |
| 24h delta (Vigilance T21 Nov 29 vs T21 Nov 28 105.996) | **−1.6 cm** |
| Flood state | **etat 0 — fully normal** |
| Distance to pre-alert (107.00 m) | 102.0 cm below |
| Distance to minor flood (107.50 m) | 152.0 cm below |

---

## Bryson operating posture (HQ open-data)

*Source: `dam_releases?site_id=eq.3-46` + `dam_levels?station_id=in.(1-2964,1-2965)`. Today: T19 (releases) / T20 (levels) UTC Nov 29. Yesterday: T19/T20 Nov 28.*

| Metric | Today (T19/T20 Nov 29) | Yesterday (T19/T20 Nov 28) | Δ |
|---|---|---|---|
| Total release (m³/s) | **329.23** | 338.76 | −9.53 (−2.8% — flat) |
| Turbined (m³/s) | **297.10** | 296.57 | +0.53 (+0.2% — flat) |
| Spilled (m³/s) | **32.14** | 42.19 | **−10.05 (−23.8% — flag; spill reversal)** |
| Spill share (%) | **9.76%** | 12.47% | **−2.71 pp (flag)** |
| Headpond / amont (m) | **105.54** (T20) | 105.56 (T20 Nov 28) | −2 cm |
| Tailwater / aval (m) | **86.95** (T20) | 86.96 (T20 Nov 28) | −1 cm |
| Δh (head differential, m) | **18.59** | 18.60 | −1 cm |

Spill decreased from 42.19 to 32.14 m³/s (−23.8%) — partial reversal of the three-day rise (Nov 26: 0% → Nov 27: 8.62% → Nov 28: 12.47% → Nov 29: 9.76%). Total release slightly lower (−2.8%). Headpond held essentially flat at 105.54 m (87 cm above the 104.67 m band ceiling, Day 185).

---

## Main-stem cascade (HQ centrales, m³/s total release)

*Source: `latest_dam_releases` T19–T20 UTC Nov 29. Yesterday = T19–T20 Nov 28.*

| Site | Total (m³/s) | Spill % | Δ vs yesterday |
|---|---|---|---|
| Première-Chute (3-33) | **246.36** | 0% | −3.5% (flat) |
| Quinze (3-31) | **246.39** | 0.4% (1.03 m³/s) | −1.9% (flat) |
| Îles (3-32) | **245.22** | 0% | −2.8% (flat) |
| Rapide-2 (3-29) | **76.45** | 0% | −0.2% (flat — Day 3 at reduced level; stabilized) |
| Rapide-7 (3-28) | **78.07** | 0% | +0.1% (flat — Day 3 at reduced level; stabilized) |
| Bryson (3-46) | **329.23** | **9.76%** | −2.8%; spill reversed (see above) |
| Paugan — Gatineau R. (3-65) | **162.21** | 0% | −0.3% (flat) |
| Rapides-Farmers — Gatineau mouth (3-67) | **184.76** | 0% | −2.3% (flat) |
| **Carillon — basin terminal (3-60)** | **1,245.57** T20 | 0% | mean-through-T20 = **1,324.5 m³/s**; ORRPB prov 1,266 = T12 snapshot; Nov 28 final = 1,329; expected final today ~1,310–1,325 m³/s |

### Carillon retro check (Nov 28)

Yesterday predicted Nov 28 final ~1,344–1,353 m³/s. ORRPB finalized: **1,329 m³/s** (Δ −15 to −24 m³/s, −1.1 to −1.8%). Within normal uncertainty — no correction warranted.

### Carillon intraday pattern (HQ hourly, UTC Nov 29)

| UTC hour | m³/s | | UTC hour | m³/s |
|---|---|---|---|---|
| T00 | 1,302.43 | | T10 | 1,301.16 |
| T01 | 1,338.72 | | T11 | 1,264.68 |
| T02 | 1,511.63 | | T12 | 1,265.20 |
| T03 | 1,544.33 | | T13 | 1,211.53 |
| T04 | 1,460.81 | | T14 | 1,155.16 |
| T05 | 1,441.85 | | T15 | 1,171.48 |
| T06 | 1,437.87 | | T16 | 1,196.93 |
| T07 | 1,412.89 | | T17 | 1,244.29 |
| T08 | 1,411.32 | | T18 | 1,243.53 |
| T09 | 1,410.60 | | T19 | 1,243.24 |
| — | — | | T20 | 1,245.57 |

Pattern: high overnight/early-morning (1,303–1,544 T00–T09), midday taper (1,155–1,301 T10–T14), afternoon plateau (~1,196–1,245 T15–T20). ORRPB prov 1,266 = T12 snapshot (1,265.20). Mean-through-T20 = **1,324.5 m³/s**. Expected final with T21–T23 continuing plateau (~1,245): **~1,310–1,325 m³/s**.

---

## Upper basin watch (Témiscaming + mid-valley)

*Sources: `orrpb_river_flows` (temiscaming); `reservoir_readings` (timiskaming PSPC cross-check); `orrpb_river_levels` (mattawa, pembroke). All cluster proxy HTTP 200 ✓.*

| Metric | Today / Latest | 7 d ago (Nov 22) | Δ | Milestone |
|---|---|---|---|---|
| Témiscaming Nov 29 — ORRPB prov (m³/s) | **405** | 349 (Nov 22 fin) | +56 (+16%) | **D14 prov above 400; floor calc retired; CONFIRM TOMORROW** |
| Témiscaming PSPC T00 cross-check (m³/s) | **405** | — | — | Exact match ✓ |
| Témiscaming Nov 28 — ORRPB finalized (m³/s) | **391** | — | — | **D13 CONFIRMED sub-400** (see corrections above) |
| Quinze release → into lake (m³/s) | **246.39** (T20) | — | flat | Upper cascade flat |
| Barrière 3-24 / Cabonga 3-62 (m³/s) | 0 / 6.37 | — | closed/steady | No diversion state change |
| Mattawa level (m) | **152.33** (Nov 29 prov) | 152.07 (Nov 22 fin) | +26 cm | Nov 28 revised 152.22→**152.36** (+14 cm, artifact as expected); Nov 29 prov treat directionally |
| Pembroke level (m) | **111.05** (Nov 29) | 111.11 (Nov 22) | −6 cm | Direction only |

**Reservoir balance (Nov 28 T00 → Nov 29 T00):**

| Reservoir | Nov 28 (T00) | Nov 29 (T00) | Δ | Status |
|---|---|---|---|---|
| Baskatong | 219.17 m | **219.16 m** | −1 cm | Steady |
| Dozois | 341.98 m | **341.97 m** | −1 cm | Steady |
| Rapide-7 | 308.90 m | **308.92 m** | +2 cm | Steady (boundary) |
| Quinze | 262.90 m | **262.88 m** | −2 cm | Steady (boundary) |
| Kipawa | 268.86 m | **268.86 m** | 0 cm | Steady |
| Témiscaming (PSPC) | 178.63 m | **178.61 m** | −2 cm | Steady (boundary) |
| Des Joachims | 152.15 m | **152.17 m** | +2 cm | Steady (boundary) |
| Cabonga | 359.66 m | **359.66 m** | 0 cm | Steady |
| Mitchinamecus | 379.25 m | **379.23 m** | −2 cm | Steady (boundary) |
| Kiamika | 266.50 m | **266.49 m** | −1 cm | Steady |
| Poisson Blanc | 200.60 m | **200.62 m** | +2 cm | Steady (boundary) |
| Lady Evelyn | 289.02 m | **289.01 m** | −1 cm | Steady |
| Bark Lake (OPG) | 313.35 m | **313.33 m** | −2 cm | Steady (boundary) |
| Timiskaming (WSC) | 178.55 m | **178.55 m** | 0 cm | Steady |

**Balance: 0 falling · 14 steady · 0 rising** (all within ±2 cm). No reservoir rising >10 cm/day. Normal late-autumn holding posture.

**Milestone bookkeeping (W47 rollup Nov 22 anchor + DB-verified chain):**

| Milestone | W47 close (Nov 22) | Nov 23 | Nov 24 | Nov 25 | Nov 26 | Nov 27 | Nov 28 | **Nov 29** |
|---|---|---|---|---|---|---|---|---|
| Days since May 2 peak (2,741 m³/s) | 204 | 205 | 206 | 207 | 208 | 209 | 210 | **211** |
| Bryson amont above band (104.67 m) | 178 | 179 | 180 | 181 | 182 | 183 | 184 | **185** |
| §15.3.5.1 trigger INACTIVE | 181 | 182 | 183 | 184 | 185 | 186 | 187 | **188** |
| Témiscaming sub-400 streak | D7 (349 fin) | D8 (373 fin ✓) | D9 (358 fin ✓) | D10 (375 fin ✓) | D11 (394 fin ✓) | D12 (395 fin ✓) | D13 (**391 fin ✓ — CORRECTED: prov 438 was false signal; streak D13 also confirmed sub-400**) | **D14 prov: 405 (above 400; floor calc retired; CONFIRM TOMORROW)** |

---

## Carillon §15.3.5.1 directive check

*Source: `dam_levels?station_id=in.(1-2968,1-3675)` — cluster proxy HTTP 200 ✓, T20 UTC Nov 29.*

| Metric | Value | Threshold | Status |
|---|---|---|---|
| Hull dock (Gatineau, 1-3675) | **41.33 m** | 42.61 m servitude | **BELOW — trigger INACTIVE Day 188** (128 cm below trigger; +3 cm vs T20 Nov 28 41.30 m) |
| Carillon amont (1-2968) | **41.12 m** | 40.08 m spring-flood ceiling (when Hull > 42.61) | Ceiling NOT in effect — trigger inactive |

§15.3.5.1 continuously inactive. Hull dock held 41.30–41.33 m through the day — slight rise from yesterday's late-day drawdown.

---

## Reservoir storage (latest_reservoir_readings)

*Source: cluster proxy `reservoir_readings` HTTP 200 ✓ — T00 UTC Nov 29.*

| Reservoir | Nov 28 (T00) | Nov 29 (T00) | Δ | Note |
|---|---|---|---|---|
| Baskatong | 219.17 m | **219.16 m** | −1 cm | Steady |
| Témiscaming (PSPC) | 178.63 m | **178.61 m** | −2 cm | Steady (boundary) |
| Dozois | 341.98 m | **341.97 m** | −1 cm | Steady |
| Bark Lake (OPG) | 313.35 m | **313.33 m** | −2 cm | Steady (boundary) |

No reservoir rising >10 cm/day. No active retention posture.

---

## ORRPB forecast (today vs Nov 28 brief)

*Source: `ottawariver.ca/conditions/?display=forecast` — HTTP 200 ✓ (probed: HTTP 200). Last Update: 2026-11-24 3:17 PM EST (2026-11-24T20:17:00Z UTC). Next Update: 2026-12-01 4:00 PM EST (2026-12-01T21:00:00Z UTC). Cadence: weekly. `forecast/latest.json` mode=`weekly-notice`.*

**UNCHANGED from Nov 24 update** (also unchanged from Nov 25, Nov 26, Nov 27, and Nov 28 briefs):

> *"Flows and water levels along the main stem of the Ottawa River are close to seasonal values for this time of year. Flows and levels are expected to remain fairly stable or slightly increase over the coming week, depending on locations. At some locations, water levels are below navigational chart datums. See the SPECIAL FEATURE section on our Home Page for our summertime message."*

No flood-watch language. No change to Lac Coulonge / Britannia / Carillon-specific numeric forecasts (none given; seasonal-language-only mode).

---

## Anomaly flags

1. **CORRECTION: Témiscaming Nov 28 prov 438 → final 391 m³/s (sub-400; D13 confirmed).** Third consecutive false-break signal from PSPC midnight provisional values (Nov 15 prov 401 → final 375; Nov 27 prov 432 → final 395; Nov 28 prov 438 → final 391). The floor formula assumed the PSPC T00 value was a 22-hour running mean; it appears to be a point-in-time midnight snapshot. Floor calculation methodology retired for PSPC T00 provisionals.
2. **CORRECTION: Mattawa Nov 28 prov 152.22 → final 152.36 m (+14 cm).** Expected artifact revision, correctly flagged in yesterday's brief. Continue treating Mattawa provisionals directionally only.
3. **Bryson spill reversal: −23.8% (42.19→32.14 m³/s), spill share −2.71 pp (12.47%→9.76%).** Partial reversal of the three-day spill-rise trend. Total release flat (−2.8%). Headpond held essentially flat. Routine dispatch adjustment; no threshold implications.

No flood-risk implications at any point in the basin. Lac Coulonge etat 0, 102 cm below pre-alert. §15.3.5.1 trigger inactive Day 188.

---

## Notes

- **Day 211** since the May 2 freshet peak (2,741 m³/s).
- **PSPC T00 floor methodology retired:** Three consecutive false-break signals confirm the PSPC midnight outflow snapshot cannot be used in a floor calculation of the form (h/24)×P. The T00 reading is a point flow at midnight, not a 22-hour running mean. Future streak-break claims require ORRPB finalized daily values only.
- **Carillon retro Nov 28:** Predicted final ~1,344–1,353 m³/s; actual final = 1,329 m³/s (Δ −15 to −24 m³/s, within normal range). No correction warranted.
- **Rapide-2/Rapide-7 dispatch stabilized:** Day 3 at ~76–78 m³/s each. The three-day reduction trajectory (Nov 26: ~240 → Nov 27: ~157 → Nov 28: ~77 m³/s) has levelled off. Pool accumulation (~175 m³/s imbalance) has presumably balanced. Worth monitoring for reversal.
- **V3 posterior CSV stale:** anchors on asof 2026-06-07 (175 days stale). `freshet-forecast.json` regenerated without change. Human queue item 5 (W47 rollup) remains unresolved.
- **Pipeline: detached HEAD (eighth consecutive episode).** Resolved as usual. Root cause unresolved.
- **ORRPB next update Dec 1.** On weekly schedule (Nov 17 → Nov 24 → Dec 1).

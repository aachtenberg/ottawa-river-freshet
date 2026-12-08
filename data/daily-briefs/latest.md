# Daily brief — 2026-12-08

*Generated automatically at 22:08 UTC. See `freshet-public/docs/analysis/Freshet_2026_Complete_Summary.md` for project context.*

*Data sources: cluster proxy (`freshet.xgrunt.com/history/`) HTTP 200 ✓. ORRPB conditions/forecast HTTP 200 ✓ (updated today Dec 8 3:08 PM EST — first update since Dec 1). Vigilance 1195: proxy ingest T21 UTC Dec 8 fresh. V3 posterior: ran successfully (exit 0; anchors on asof 2026-06-07 — 184 days stale, unchanged).*

---

## In plain language

### Upstream — the upper basin

The Lake Témiscaming outflow (measured where the lake drains south toward the regulated Ottawa River) finalized December 7 at 417 cubic metres per second — confirming that the 21-day run of below-400 flows, which had held from November 16 through December 6, is now closed. The streak ended cleanly on December 7 and today's provisional reading continues above 400, at 473 m³/s. This is not an alarm; flows in the low-400s and low-500s are well within normal late-fall range for the Ottawa basin.

The ORRPB — the planning board that manages the main-stem reservoirs — issued its first forecast update in a week today, and notably changed its language. Where last week they described conditions as "close to seasonal values," today they explicitly say flows and water levels "are below average at most locations for this time of year." The outlook remains "fairly stable" for the coming week. The next update is due December 15.

Reservoir levels are mixed: a handful of upper-basin pools are holding or easing slightly, while a few others ticked up modestly. No reservoir gained more than a few centimetres overnight. The overall picture is a system in quiet off-season mode.

### At the property — Lac Coulonge / Mansfield

The gauge at Fort-Coulonge, which measures water levels at the property reach, read 106.07 metres late this evening — essentially unchanged from yesterday, sitting 93 centimetres below the pre-alert level and more than 140 centimetres below the minor-flood threshold. The property is in a fully normal off-season state.

The dam pond at the Bryson Generating Station — well downstream along the lake's south outlet, not visible from or adjacent to the Mansfield properties — remains in the unusual operating posture that began yesterday: approximately 71% of the total water release (294 out of 415 cubic metres per second) is being sent through the spillway rather than the turbines. This is day two of that configuration. The dam pond level ticked down 5 centimetres from yesterday, suggesting inflows are slightly below what the spillway is releasing, but it remains well above the standard operating band. No flood implications at the property reach.

---

## TL;DR

**CORRECTION (Dec 7 prov 444 → final 417 m³/s):** Sub-400 streak confirmed closed at D21. Dec 7 finalized above 400 (417 m³/s); revision −27 m³/s, still above threshold.

**Day 220.** Lac Coulonge T21 **106.069 m** (+0.7 cm vs T21 Dec 7; etat 0, 93.1 cm below pre-alert). Bryson T20: total **415.22 m³/s** (+1.7%), turbined **121.63** (−8.6% ⚠), spilled **293.59** (+6.7% ⚠), spill share **70.7%** (D2 spill posture). Headpond T20 **105.57 m** (−5 cm; D194 above band, 90 cm above ceiling). Carillon HQ T19 **1726.88 m³/s** (0% spill); ORRPB Dec 8 prov 1401 (Dec 7 final 1785; sanity PASSED). Hull T20 **41.35 m** (INACTIVE D197). Témiscaming PSPC Dec 8 prov **473 m³/s** (Dec 7 final 417, D22 above-400 confirmed). Mattawa Dec 8 T00 **152.33 m** (prov; Dec 7 final 152.42). Pembroke **111.14 m** (flat). Reservoir balance: **3 falling · 9 steady · 2 rising**. ORRPB forecast **updated Dec 8** (new: "below average at most locations"; next Dec 15).

---

## Lac Coulonge (the property gauge, Vigilance 1195)

*Source: proxy `river_readings` station 1195 T21 UTC Dec 8 (PRIMARY).*

| Metric | Value |
|---|---|
| Current level (Vigilance T21 UTC Dec 8) | **106.069 m** |
| 24h delta (T21 Dec 8 vs T21 Dec 7 106.062 m) | **+0.7 cm (flat — noise)** |
| Flood state | **etat 0 — fully normal** |
| Distance to pre-alert (107.00 m) | 93.1 cm below |
| Distance to minor flood (107.50 m) | 143.1 cm below |

---

## Bryson operating posture (HQ open-data)

*Source: `dam_releases?site_id=eq.3-46` + `dam_levels?station_id=eq.1-2964/1-2965`. Today: T20 UTC Dec 8. Yesterday: T19 UTC Dec 7 (from Dec 7 brief).*

| Metric | Today (T20 Dec 8) | Yesterday (T19 Dec 7) | Δ |
|---|---|---|---|
| Total release (m³/s) | **415.22** | 408.30 | +6.92 (+1.7%) |
| Turbined (m³/s) | **121.63** | 133.08 | **−11.45 (−8.6%)** ⚠ |
| Spilled (m³/s) | **293.59** | 275.22 | **+18.37 (+6.7%)** ⚠ |
| Spill share (%) | **70.7%** | 67.4% | +3.3 pp |
| Headpond / amont (m) | **105.57** (T20) | 105.62 (T20 Dec 7) | −5 cm |
| Tailwater / aval (m) | **87.10** (T20) | 87.11 (T20 Dec 7) | −1 cm |
| Δh (head differential, m) | **18.47** | 18.51 | −4 cm |

Headpond 105.57 m — 90 cm above the 104.67 m band ceiling. Day 194 above operating band. Day 2 of predominantly-spill posture (71% through spillway). Turbined −8.6% and spilled +6.7% are both >5% but represent continuation of yesterday's shift, not a new step-change. Headpond −5 cm: modest decline after yesterday's +14 cm rise. No operating band breach.

---

## Main-stem cascade (HQ centrales, m³/s total release)

*Source: `latest_dam_releases` T19–T20 UTC Dec 8.*

| Site | Total (m³/s) | Spill % |
|---|---|---|
| Première-Chute (3-33) | **258.62** | 0% |
| Quinze (3-31) | **250.16** | 0.4% (1.03 m³/s) |
| Îles (3-32) | **252.58** | 0% |
| Rapide-2 (3-29) | **241.38** | 0% |
| Rapide-7 (3-28) | **161.10** | 0% |
| Bryson (3-46) | **415.22** | **70.7%** ⚠ |
| Paugan — Gatineau R. (3-65) | **342.21** | **31.9%** (109.28 m³/s) |
| Rapides-Farmers — Gatineau mouth (3-67) | **264.69** | 0% |
| **Carillon — basin terminal (3-60)** | **1726.88** (HQ T19 real-time) | 0% |

Carillon ORRPB Dec 8 prov 1401 m³/s (Dec 7 final 1785; −22%, −384 m³/s — >150 m³/s threshold triggers mandatory sanity check): (1) feasibility floor at ~15h: (15×1401)/24 ≈ 875 m³/s min; estimated final with HQ T19 1727 for remaining 9h ≈ (15×1401+9×1727)/24 ≈ 1523 m³/s — plausible; (2) mass balance: Carillon has a large reservoir, dispatching 1400–1800 m³/s from storage is routine; (3) pool consistency: Carillon amont T20 41.08 m (−2 cm), consistent with sustained high dispatch drawing pool down; (4) downstream: N/A (terminal dam). Sanity check PASSED — Dec 8 prov 1401 m³/s is a plausible partial-day mean given HQ T19 1727; include with provisional label.

Paugan (Gatineau tributary) began spilling today: 109 m³/s, 32% of total release, up from 0% yesterday. These are HQ hourly real-time readings; this may reflect a brief dispatch peak on the Gatineau arm. Watch for continuation in tomorrow's brief.

---

## Upper basin watch (Témiscaming + mid-valley)

*Sources: `orrpb_river_flows` (temiscaming); `reservoir_readings` (timiskaming PSPC/WSC cross-check); `orrpb_river_levels` (mattawa, pembroke). All cluster proxy HTTP 200 ✓.*

| Metric | Today / Latest | 7 d ago (Dec 1) | Δ | Milestone / Note |
|---|---|---|---|---|
| Témiscaming Dec 8 — PSPC prov | **473 m³/s** | 381 (Dec 1 final) | +92 | Prov; <25% and <150 m³/s change — no sanity check required. Dec 7 final 417 confirmed above-400. |
| Témiscaming Dec 7 — FINALIZED | **417 m³/s** | — | — | **D22 CONFIRMED above-400.** Sub-400 streak closed at D21 (Nov 16–Dec 6). Prov was 444; final 417 (−27 m³/s revision). |
| Témiscaming — PSPC/WSC cross-check | PSPC 473 / WSC T00 178.67 m (+2 cm) | — | — | No discrepancy flag |
| Quinze release → into lake (m³/s) | **250.16** (T20) | ~381 | flat week | Flat |
| Barrière 3-24 / Cabonga 3-62 (m³/s) | 0 / 6.36 | 0 / ~6 | unchanged | Barrière closed; no diversion state change |
| Mattawa level T00 (m) | **152.33** (Dec 8, prov) | 152.46 (Dec 1) | −13 cm (7-day) | Dec 7 final 152.42; Dec 8 T00 −9 cm vs Dec 7 final — treat as provisional, possible overnight artifact (recurring pattern documented W47–W49; Dec 2 and Dec 5 both showed spurious −16 cm drops at T00). Direction uncertain. |
| Pembroke level T00 (m) | **111.14** (Dec 8) | 111.09 (Dec 1) | +5 cm (7-day) | Dec 7: 111.15; Dec 8: +1 cm (noise, flat) |

**Dec 7 Témiscaming retro-check (mandatory):**

| Metric | Dec 7 prov (yesterday's brief) | Dec 7 final (DB) | Δ | Verdict |
|---|---|---|---|---|
| Témiscaming PSPC | 444 m³/s | **417 m³/s** | −27 m³/s | CONFIRMED direction (above 400); within revision range. Sub-400 streak closed at D21. |

**Sub-400 streak close (W49 rollup Nov 29 anchor + DB-verified chain):**

| Day | Date | Flow (m³/s) | Status |
|---|---|---|---|
| D14 (W48/W49 anchor) | Nov 29 | 373–389 (W49: 373 rollup-verified; DB 389 possible revision) | sub-400 |
| D15 | Nov 30 | 392 (DB final) | sub-400 |
| D16 | Dec 1 | 381 (DB final) | sub-400 |
| D17 | Dec 2 | 366 (DB final) | sub-400 |
| D18 | Dec 3 | 376 (DB final) | sub-400 |
| D19 | Dec 4 | 387 (DB final) | sub-400 |
| D20 | Dec 5 | 388 (DB final) | sub-400 |
| D21 | Dec 6 | 375 (DB final) | **LAST sub-400 day** |
| D22 | Dec 7 | **417 (DB final; prov 444 → final 417)** | **ABOVE 400 — streak closed** |
| D23 prov | Dec 8 | **473 (PSPC prov)** | above 400 (prov) |

**Reservoir balance (Dec 7 T00 → Dec 8 T00):**

| Reservoir | Dec 7 (T00) | Dec 8 (T00) | Δ | Status |
|---|---|---|---|---|
| Baskatong | 219.08 m | **219.08 m** | 0 cm | Steady |
| Dozois | 341.87 m | **341.87 m** | 0 cm | Steady |
| Rapide-7 | 308.93 m | **308.95 m** | +2 cm | Steady |
| Quinze | 262.84 m | **262.87 m** | +3 cm | Rising |
| Kipawa | 268.89 m | **268.86 m** | −3 cm | Falling |
| Témiscaming (PSPC) | 178.65 m | **178.67 m** | +2 cm | Steady |
| Timiskaming (WSC) | 178.60 m | **178.64 m** | +4 cm | Rising |
| Des Joachims | 152.22 m | **152.14 m** | **−8 cm** | Falling |
| Cabonga | 359.72 m | **359.72 m** | 0 cm | Steady |
| Mitchinamecus | 379.13 m | **379.15 m** | +2 cm | Steady |
| Kiamika | 266.46 m | **266.47 m** | +1 cm | Steady |
| Lady Evelyn | 288.88 m | **288.83 m** | −5 cm | Falling |
| Bark Lake (OPG) | 313.12 m | **313.10 m** | −2 cm | Steady |
| Poisson Blanc | 201.03 m | **201.05 m** | +2 cm | Steady |

**Balance: 3 falling · 9 steady · 2 rising** (Des Joachims −8, Lady Evelyn −5, Kipawa −3; Timiskaming WSC +4, Quinze +3). Des Joachims pool −8 cm consistent with OPG dispatching high (769 m³/s outflow in latest_reservoir_readings). No reservoir rising >10 cm/day. No active retention posture signal.

**Milestone bookkeeping (W49 rollup Dec 6 anchor + DB-verified extension):**

| Milestone | W49 anchor (Dec 6) | Dec 7 | **Dec 8** |
|---|---|---|---|
| Days since May 2 peak (2,741 m³/s) | 218 | 219 | **220** |
| Bryson amont above band (104.67 m) | 192 | 193 | **194** |
| §15.3.5.1 trigger INACTIVE | 195 | 196 | **197** |
| Sub-400 streak | D21 (375 final) — LAST day | D22 final 417 — STREAK CLOSED | — (streak closed; now above 400) |

---

## Carillon §15.3.5.1 directive check

*Source: `dam_levels?station_id=eq.1-3675` and `eq.1-2968` — cluster proxy HTTP 200 ✓, T20 UTC Dec 8.*

| Metric | Value | Threshold | Status |
|---|---|---|---|
| Hull dock (Gatineau, 1-3675) | **41.35 m** | 42.61 m servitude | **BELOW — trigger INACTIVE Day 197** (126 cm below trigger; +8 cm vs T23 Dec 7 41.27 m) |
| Carillon amont (1-2968) | **41.08 m** | 40.08 m spring-flood ceiling (when Hull > 42.61) | Ceiling NOT in effect — trigger inactive |

§15.3.5.1 continuously inactive. Carillon amont −2 cm from Dec 7 T23, consistent with high dispatch drawdown.

---

## Reservoir storage (latest_reservoir_readings)

*Source: cluster proxy `reservoir_readings` HTTP 200 ✓ — T00 UTC Dec 8.*

| Reservoir | Dec 7 (T00) | Dec 8 (T00) | Δ | Note |
|---|---|---|---|---|
| Baskatong | 219.08 m | **219.08 m** | 0 cm | Steady |
| Témiscaming (PSPC) | 178.65 m | **178.67 m** | +2 cm | Slight net inflow |
| Dozois | 341.87 m | **341.87 m** | 0 cm | Steady |
| Bark Lake (OPG) | 313.12 m | **313.10 m** | −2 cm | Steady (marginal) |

No reservoir rising >10 cm/day. No active retention posture signal.

---

## ORRPB forecast (today vs yesterday)

*Source: `ottawariver.ca/conditions/?display=forecast` — HTTP 200 ✓. Last Update: 2026-12-08 3:08 PM EST (2026-12-08T20:08:00Z). Next Update: 2026-12-15 4:00 PM EST (2026-12-15T21:00:00Z). Cadence: weekly.*

**Updated from Dec 1.** Key text changes:

- **Changed:** "close to seasonal values for this time of year" → **"below average at most locations for this time of year"** — first time ORRPB has explicitly used "below average" language this season.
- **Removed:** "or slightly decrease over the coming week, depending on locations" (forecast now simply "fairly stable")
- **Removed:** "At some locations, water levels are below navigational chart datums" and the summertime special-feature reference

Full forecast text (Dec 8):
> *"Flows and water levels along the main stem of the Ottawa River are below average at most locations for this time of year. Flows and levels are expected to remain fairly stable over the coming week."*

The "below average" framing is a notable characterization shift and is consistent with the now-closed 21-day sub-400 Témiscaming streak. No flood-risk language; stable outlook through Dec 15.

---

## Anomaly flags

1. **CORRECTION (mandatory): Dec 7 Témiscaming prov 444 → final 417 m³/s.** Sub-400 streak confirmed closed at D21 (Nov 16–Dec 6, 21 days). Dec 7 final 417 m³/s is above 400; yesterday's brief correctly held the streak status as uncertain pending finalization. No correction to narrative; the hold-out was correct.

2. **Sub-400 streak closed at D21 (D22 confirmed above 400).** Dec 7 final 417 m³/s. The streak Nov 16–Dec 6 is now fully confirmed at 21 days and closed. No flood implications; Témiscaming at 400–473 m³/s is normal late-fall.

3. **ORRPB forecast updated (Dec 8 — first update since Dec 1).** New "below average at most locations" language replaces "close to seasonal values." Meaningful characterization shift; aligns with the sub-400 streak. No new flood risk; next update Dec 15.

4. **Bryson Day 2 spill posture** (70.7% spill; turbined −8.6%, spilled +6.7%). Continuation of yesterday's shift; both >5% but represent ongoing posture, not a new step-change. Headpond −5 cm. Watch for Day 3.

None of items 1–4 have flood-risk implications at any basin location. Lac Coulonge etat 0, 93.1 cm below pre-alert. §15.3.5.1 trigger inactive Day 197.

---

## Notes

- **Day 220** since the May 2 freshet peak (2,741 m³/s).
- **Sub-400 streak archived:** Nov 16–Dec 6, 21 days. W49 rollup provides the canonical record. The two weeks immediately following the peak (early Nov) had flows in the 500–900 range; the sub-400 period was a genuine seasonal trough.
- **Mattawa Dec 8 T00 (152.33 m):** −9 cm vs Dec 7 final 152.42. Smaller than the classic −16 cm overnight artifact (W47–W49 documented), but direction is not reliably real at this readout time. Report as provisional; treat direction as uncertain until Dec 9 finalization.
- **Paugan Gatineau spilling (109 m³/s, 32%):** HQ hourly real-time. Yesterday 0% spill. The Gatineau arm does have winter dispatch variation; watch whether this carries into tomorrow's data.
- **Rapide-2 increase:** T20 today 241.38 vs T19 yesterday 157.70 m³/s (+53%). HQ hourly dispatch variation; the upstream stations Première-Chute, Quinze, and Îles were flat, so this may represent a brief dispatch peak at Rapide-2 specifically. Not headlined.
- **V3 posterior CSV stale:** anchors on asof 2026-06-07 (184 days stale). `freshet-forecast.json` regenerated without change. Human queue item (V3 CSV update) remains unresolved.
- **Pipeline on main branch** (resolved detached-HEAD prior to this run via fetch + fast-forward).

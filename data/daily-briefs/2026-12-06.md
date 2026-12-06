# Daily brief — 2026-12-06

*Generated automatically at 22:00 UTC. See `freshet-public/docs/analysis/Freshet_2026_Complete_Summary.md` for project context.*

*Data sources: cluster proxy (`freshet.xgrunt.com/history/`) HTTP 200 ✓. ORRPB conditions/forecast HTTP 200 ✓ (last update Dec 1 3:16 PM EST, unchanged; next Dec 8). Vigilance 1195: proxy ingest T21 UTC Dec 6 fresh. V3 posterior: ran successfully (exit 0; anchors on asof 2026-06-07 — 182 days stale, unchanged).*

---

## In plain language

### Upstream — the upper basin

**Mandatory retro-correction opens today.** Yesterday's brief reported that the Mattawa gauge — where the upper Ontario watershed first joins the regulated Ottawa main stem — fell 16 centimetres on December 5, dropping from 152.42 m to 152.26 m. That 152.26 figure was a provisional same-day reading from the database at run time. The finalized December 5 daily value is 152.44 m — essentially flat from December 4 (a +2 cm rise, not a −16 cm fall). The decline narrative and the attribution to "reduced upper-Ontario watershed runoff" were both wrong. This matches the recurring pattern for Mattawa provisional readings documented in the W48 rollup (two ARTIFACTs in one week, Nov 23 and Nov 28). The sanity check failed here because Mattawa levels are not subject to the flow sanity check protocol; that protocol should be applied informally to Mattawa daily level figures as well.

The second resolution from yesterday: Lake Témiscaming's December 5 outflow finalized at 388 m³/s, confirming Day 20 of the sub-400 streak. The provisional of 414 m³/s — which yesterday's brief correctly flagged as "unresolved pending finalization" — came down 26 m³/s on finalization, consistent with the December pattern of 10–50 m³/s downward revision. The streak now stands confirmed through Day 20 (November 16 to December 5). Today's provisional is 393 m³/s, also sub-400, with Day 21 pending finalization tomorrow.

Looking at the broader basin, the reservoir system is in a normal off-season posture: 3 reservoirs are falling slightly, 10 are holding steady, and 1 (Poisson Blanc) is rising modestly at +4 cm per day. Lake Témiscaming itself (the PSPC gauge at Ville Marie) fell 5 cm overnight, consistent with outflow (393 m³/s provisional) running modestly above inflow from the Quinze dam release (248 m³/s) plus lateral watershed inflows.

### At the property — Lac Coulonge / Mansfield

The gauge at Fort-Coulonge — which measures water levels at the property reach upstream of the Bryson dam pond — read 106.014 metres at 9 PM UTC, down 1.6 centimetres from the same hour yesterday. This is noise — essentially flat. The gauge sits 99 centimetres below the pre-alert level and 149 centimetres below the minor-flood threshold. The property is in a fully normal off-season state.

The Bryson dam pond, well downstream along the lake's south outlet narrows, held at 105.48 metres — still 81 centimetres above the normal operating band ceiling. This is Day 192 of the above-band condition. Total release from Bryson rose slightly (+0.8%), with the spill component and overall posture essentially unchanged. No threshold or flood implications.

Carillon — the basin's terminal regulated dam — was releasing approximately 622 m³/s at 7 PM UTC based on HQ real-time data, down sharply from yesterday's 1,426 m³/s at the same hour. HQ has ramped Carillon back toward seasonal levels after yesterday's elevated winter-generation dispatch. This is a dam operations decision with no upstream hydrological significance for the property reach.

---

## TL;DR

**CORRECTION (Dec 5 Mattawa prov 152.26 → final 152.44 m):** The reported −16 cm drop didn't happen. Dec 5 final = +2 cm from Dec 4. See Notes.

**D20 CONFIRMED sub-400:** Dec 5 Témiscaming final 388 m³/s (prov 414 → revised down 26 m³/s). Streak Nov 16–Dec 5 intact.

**D21 prov (Dec 6):** Témiscaming 393 m³/s (sub-400; pending finalization).

**Today (Day 218):** Lac Coulonge T21 **106.014 m** (−1.6 cm vs T21 Dec 5; etat 0, 98.6 cm below pre-alert). Bryson T19: total **367.47 m³/s** (+0.8%), spill **67.73 m³/s** (−0.6%), headpond **105.48 m** (−8 cm vs Dec 5; D192 above band). Carillon HQ T19 real-time **622 m³/s** (DOWN from yesterday T19 1,426 m³/s; Dec 5 ORRPB daily final 1,339). Hull dock T20 **41.41 m** (INACTIVE D195; +9 cm vs Dec 5; 120 cm below trigger). Témiscaming PSPC Dec 6 prov **393 m³/s** (consistent; sub-400). Mattawa Dec 6 T00 **152.35 m** (−9 cm vs Dec 5 final 152.44; current 15:00 ET reading 152.61 — intraday). Pembroke Dec 6 T00 **111.07 m** (−4 cm vs Dec 5 final 111.11). Reservoir balance: **3 falling · 10 steady · 1 rising**. Mid-valley OPG provisionals (Des Joachims 967 prov, Otto Holden 671 prov, Chenaux 726 prov) — provisional, sanity check failed/inconclusive — HELD OUT of summary language; see data tables. ORRPB forecast unchanged (Dec 1; next Dec 8).

---

## Lac Coulonge (the property gauge, Vigilance 1195)

*Source: proxy `river_readings` station 1195 T21 UTC Dec 6 (PRIMARY); `orrpb_river_levels lake-coulonge` Dec 6 (cross-check).*

| Metric | Value |
|---|---|
| Current level (Vigilance T21 UTC Dec 6) | **106.014 m** |
| ORRPB daily Dec 6 (live reading 16:00 ET) | 106.01 m |
| 24h delta (T21 Dec 6 vs T21 Dec 5 106.030 m) | **−1.6 cm (noise — flat)** |
| Flood state | **etat 0 — fully normal** |
| Distance to pre-alert (107.00 m) | 98.6 cm below |
| Distance to minor flood (107.50 m) | 148.6 cm below |

---

## Bryson operating posture (HQ open-data)

*Source: `dam_releases?site_id=eq.3-46` + `dam_levels?station_id=eq.1-2964` and `eq.1-2965`. Today: T19 UTC Dec 6 (release), T20 (levels). Yesterday: T20 Dec 5 from prior brief.*

| Metric | Today (T19/T20 Dec 6) | Yesterday (T20 Dec 5) | Δ |
|---|---|---|---|
| Total release (m³/s) | **367.47** | 364.45 | +3.02 (+0.8%) |
| Turbined (m³/s) | **299.74** | 296.33 | +3.41 (+1.2%) |
| Spilled (m³/s) | **67.73** | 68.12 | −0.39 (−0.6%) |
| Spill share (%) | **18.43%** | 18.69% | −0.26 pp |
| Headpond / amont (m) | **105.48** (T20) | 105.56 (T20 Dec 5) | **−8 cm** |
| Tailwater / aval (m) | **87.03** (T20) | 87.05 (T20 Dec 5) | −2 cm |
| Δh (head differential, m) | **18.45** | 18.51 | −6 cm |

Headpond 105.48 m — 81 cm above the 104.67 m band ceiling. Day 192 above operating band. No value changed >5%. Headpond −8 cm is a one-day fluctuation; still 81 cm above the band ceiling, no threshold implications. No operating band breach.

---

## Main-stem cascade (HQ centrales, m³/s total release)

*Source: `latest_dam_releases` / `dam_releases` T19–T20 UTC Dec 6.*

| Site | Total (m³/s) | Spill % |
|---|---|---|
| Première-Chute (3-33) | **250.14** | 0% |
| Quinze (3-31) | **247.84** | 0.4% (1.03 m³/s) |
| Îles (3-32) | **247.03** | 0% |
| Rapide-2 (3-29) | **158.81** | 0% |
| Rapide-7 (3-28) | **159.16** | 0% |
| Bryson (3-46) | **367.47** | **18.43%** |
| Paugan — Gatineau R. (3-65) | **190.74** | 0% |
| Rapides-Farmers — Gatineau mouth (3-67) | **197.13** | 0% |
| **Carillon — basin terminal (3-60)** | **622.04** (HQ T19 real-time) | 0% |

Carillon HQ T19 real-time 622 m³/s, down sharply from yesterday T19 1,426 m³/s and Dec 5 ORRPB daily final 1,339 m³/s (−53%). Confirmed hourly HQ reading — not a provisional daily average. HQ has ramped Carillon back from yesterday's elevated winter-generation dispatch. The ORRPB Dec 6 daily provisional for Carillon is 747 m³/s (average through 16:00 ET), reflecting an average of the higher first-half and lower second-half of the day.

---

## Upper basin watch (Témiscaming + mid-valley)

*Sources: `orrpb_river_flows` (temiscaming); `reservoir_readings` (timiskaming PSPC cross-check); `orrpb_river_levels` (mattawa, pembroke). All cluster proxy HTTP 200 ✓.*

| Metric | Today / Latest | 7 d ago (Nov 29) | Δ | Milestone / Note |
|---|---|---|---|---|
| Témiscaming Dec 5 — FINALIZED | **388 m³/s** | — | — | **D20 CONFIRMED sub-400** (prov 414 → final 388, −26 m³/s revision) |
| Témiscaming Dec 6 — PSPC prov | **393 m³/s** | 373 (Nov 29 final) | +20 | D21 status: sub-400 provisionally; pending finalization |
| Quinze release → into lake (m³/s) | **247.84** (T19) | ~248 | flat | Flat |
| Barrière 3-24 / Cabonga 3-62 (m³/s) | 0 / 6.39 | 0 / ~6 | unchanged | Barrière closed; no diversion state change |
| Mattawa level T00 midnight (m) | **152.35** (Dec 6 T00) | 152.24 (Nov 29) | +11 cm (7-day) | Dec 5 final 152.44 (CORRECTED from brief-reported 152.26); Δ Dec 5→6 midnight: −9 cm; current 15:00 ET: 152.61 (+26 cm intraday) |
| Pembroke level T00 midnight (m) | **111.07** (Dec 6 T00) | 111.12 (Nov 29) | −5 cm (7-day) | Dec 5 final 111.11; Δ: −4 cm |

**Mid-valley ORRPB Dec 6 provisional flows (HELD OUT — sanity check inconclusive/failed):**

| Station | Dec 6 prov | Dec 5 final | Δ | Sanity check |
|---|---|---|---|---|
| Des Joachims | **967** | 401 (Dec 4), 466 (Dec 5) | +107% vs Dec 5 | **HELD OUT** — pool consistency fails (Des Joachims pool −3 cm at 16:00 vs midnight; at 967 m³/s outflow − ~460 m³/s inflow for 16 h, pool should drop ≫3 cm unless reservoir is implausibly large); mass balance inconclusive (OPG Ontario reservoir releases unreadable). Same OPG-provisional-inflation pattern as Dec 4 (prov 617 → final 401) and Dec 5 (prov 556 → final 466). Report in table only. |
| Otto Holden | **671** | 407 (Dec 5) | +65% | **HELD OUT** — same pattern; pool data partially consistent (level −7 cm at 16:00), but mass balance inconclusive. |
| Chenaux | **726** | 521 (Dec 5) | +39% | **HELD OUT** — ≥25% and ≥150 m³/s; downstream of Des Joachims, so consistency depends on Des Joachims being real. Cannot confirm independently. |
| Chats Falls | **754** | 601 (Dec 5) | +26% | **HELD OUT** — ≥25%; downstream chain. |
| Britannia | **645** | 706 (Dec 5) | −8.6% | No flag — decrease; well within normal range. |
| Carillon ORRPB prov | **747** | 1,339 (Dec 5) | −44% | No sanity check needed for decrease; confirmed direction by HQ T19 real-time (622 m³/s). |

**Sub-400 streak status (W48 rollup Nov 29 anchor + DB-verified chain):**

| Day | Date | Flow (m³/s) | Status |
|---|---|---|---|
| D14 (W48 anchor) | Nov 29 | 373 (rollup-verified) | sub-400 confirmed |
| D15 | Nov 30 | 392 (DB final) | sub-400 |
| D16 | Dec 1 | 381 (DB final) | sub-400 |
| D17 | Dec 2 | 366 (DB final) | sub-400 |
| D18 | Dec 3 | 376 (DB final) | sub-400 |
| D19 | Dec 4 | 387 (DB final) | sub-400 |
| D20 | Dec 5 | **388 (DB final; prov 414 → revised)** | **D20 CONFIRMED sub-400** |
| D21 prov | Dec 6 | **393 (PSPC prov, consistent)** | **UNKNOWN — sub-400 provisionally; pending finalization** |

**Reservoir balance (Dec 5 T00 → Dec 6 T00):**

| Reservoir | Dec 5 (T00) | Dec 6 (T00) | Δ | Status |
|---|---|---|---|---|
| Baskatong | 219.11 m | **219.09 m** | −2 cm | Steady |
| Dozois | 341.88 m | **341.89 m** | +1 cm | Steady |
| Rapide-7 | 308.93 m | **308.93 m** | 0 cm | Steady |
| Quinze | 262.82 m | **262.83 m** | +1 cm | Steady |
| Kipawa | 268.84 m | **268.84 m** | 0 cm | Steady |
| Témiscaming (PSPC) | 178.61 m | **178.56 m** | **−5 cm** | **Falling** |
| Timiskaming (WSC) | 178.55 m | **178.55 m** | 0 cm | Steady |
| Des Joachims | 152.20 m | **152.19 m** | −1 cm | Steady |
| Cabonga | 359.69 m | **359.70 m** | +1 cm | Steady |
| Mitchinamecus | 379.15 m | **379.13 m** | −2 cm | Steady |
| Kiamika | 266.45 m | **266.44 m** | −1 cm | Steady |
| Lady Evelyn | 288.82 m | **288.79 m** | −3 cm | **Falling** |
| Bark Lake (OPG) | 313.17 m | **313.14 m** | −3 cm | **Falling** |
| Poisson Blanc | 200.88 m | **200.92 m** | +4 cm | Rising |

**Balance: 3 falling · 10 steady · 1 rising** (Témiscaming PSPC −5 cm, Lady Evelyn −3 cm, Bark Lake −3 cm; Poisson Blanc +4 cm). No reservoir rising >10 cm/day. No active retention posture signal. Témiscaming falling is consistent with outflow (393 m³/s) modestly exceeding inflow (Quinze 248 + lateral watershed). Lady Evelyn and Bark Lake continuing gradual drawdown (normal OPG winter operations).

**Milestone bookkeeping (W48 rollup Nov 29 anchor + DB-verified chain):**

| Milestone | W48 close (Nov 29) | Nov 30 | Dec 1 | Dec 2 | Dec 3 | Dec 4 | Dec 5 | **Dec 6** |
|---|---|---|---|---|---|---|---|---|
| Days since May 2 peak (2,741 m³/s) | 211 | 212 | 213 | 214 | 215 | 216 | 217 | **218** |
| Bryson amont above band (104.67 m) | 185 | 186 | 187 | 188 | 189 | 190 | 191 | **192** |
| §15.3.5.1 trigger INACTIVE | 188 | 189 | 190 | 191 | 192 | 193 | 194 | **195** |
| Sub-400 streak (Day) | D14 (373 final) | D15 (392) | D16 (381) | D17 (366) | D18 (376) | D19 (387) | **D20 (388 confirmed)** | **D21 prov (393; unresolved)** |

---

## Carillon §15.3.5.1 directive check

*Source: `dam_levels?station_id=eq.1-3675` and `eq.1-2968` — cluster proxy HTTP 200 ✓, T20 UTC Dec 6.*

| Metric | Value | Threshold | Status |
|---|---|---|---|
| Hull dock (Gatineau, 1-3675) | **41.41 m** | 42.61 m servitude | **BELOW — trigger INACTIVE Day 195** (120 cm below trigger; +9 cm vs Dec 5 T20 41.32 m) |
| Carillon amont (1-2968) | **41.13 m** | 40.08 m spring-flood ceiling (when Hull > 42.61) | Ceiling NOT in effect — trigger inactive |

§15.3.5.1 continuously inactive. Hull dock +9 cm from yesterday (41.32 → 41.41 m) — slight rise consistent with Carillon reducing output (less head driving tailwater downward). No flood-directive implications.

---

## Reservoir storage (latest_reservoir_readings)

*Source: cluster proxy `reservoir_readings` HTTP 200 ✓ — T00 UTC Dec 6.*

| Reservoir | Dec 5 (T00) | Dec 6 (T00) | Δ | Note |
|---|---|---|---|---|
| Baskatong | 219.11 m | **219.09 m** | −2 cm | Steady |
| Témiscaming (PSPC) | 178.61 m | **178.56 m** | −5 cm | Falling — net outflow > inflow (see D21 note) |
| Dozois | 341.88 m | **341.89 m** | +1 cm | Steady |
| Bark Lake (OPG) | 313.17 m | **313.14 m** | −3 cm | Falling |

No reservoir rising >10 cm/day. No active retention posture signal.

---

## ORRPB forecast (today vs yesterday)

*Source: `ottawariver.ca/conditions/?display=forecast` — HTTP 200 ✓. Last Update: 2026-12-01 3:16 PM EST (2026-12-01T20:16:00Z UTC). Next Update: 2026-12-08 4:00 PM EST (2026-12-08T21:00:00Z UTC). Cadence: weekly.*

**Unchanged from Dec 1 update.**

> *"Flows and water levels along the main stem of the Ottawa River are close to seasonal values for this time of year. Flows and levels are expected to remain fairly stable or slightly decrease over the coming week, depending on locations. At some locations, water levels are below navigational chart datums. See the SPECIAL FEATURE section on our Home Page for our summertime message."*

---

## Anomaly flags

1. **CORRECTION (mandatory): Dec 5 Mattawa provisional 152.26 → final 152.44 m.** Yesterday's brief reported a −16 cm drop that did not occur. Final = +2 cm from Dec 4. See Notes for root cause.
2. **D20 CONFIRMED sub-400:** Dec 5 Témiscaming final 388 m³/s. Streak Nov 16–Dec 5 (20 days) confirmed.
3. **Dec 6 OPG mid-valley provisionals (Des Joachims 967, Otto Holden 671, Chenaux 726, Chats 754) — provisional, sanity check inconclusive/failed.** Excluded from TL;DR and plain language. Same OPG-provisional-inflation pattern as Dec 4 and 5. Report in mid-valley table only, flagged provisional. Next-day retro-check is mandatory.
4. **Carillon HQ T19 622 m³/s** — down from yesterday T19 1,426 m³/s (−56%). Confirmed real-time reading; HQ ramp-down from winter dispatch. Dec 6 ORRPB prov 747 m³/s (also confirmed direction). No hydrological implications.
5. **Bryson headpond −8 cm** (105.56 → 105.48): within normal daily fluctuation range; still 81 cm above band ceiling.
6. **Mattawa intraday rise:** T00 midnight 152.35 m; current 15:00 ET reading 152.61 m (+26 cm intraday). Likely reflects mid-valley OPG dispatch peak demand. Level will fall back overnight as dispatch eases; daily midnight value tomorrow will be the comparable figure.

No flood-risk implications at any point in the basin. Lac Coulonge etat 0, 98.6 cm below pre-alert. §15.3.5.1 trigger inactive Day 195.

---

## Notes

- **Day 218** since the May 2 freshet peak (2,741 m³/s).
- **Dec 5 Mattawa retro-correction root cause:** The `orrpb_river_levels` table stores midnight daily values, but at run time (22:00 UTC = 17:00 ET) the Dec 5 midnight value had not yet been fully ingested or finalized by the ORRPB system. The 152.26 reading available at run time was a preliminary same-day value, not the finalized 00:00 average. This is the same failure mode as Nov 23 (prov 152.37 → final 152.18, ARTIFACT) and Nov 28 (prov 152.22 → final 152.36, ARTIFACT) documented in the W48 rollup. The Mattawa daily level figure is systematically unreliable until after midnight finalization, and should be treated with the same caution as ORRPB flow provisionals. Consider applying the ±5 cm tolerance at brief-write time (i.e., do not report a Mattawa change as a "notable" event unless the preliminary reading is >5 cm from the previous confirmed midnight value or from another corroborating reading).
- **Dec 6 OPG dispatch:** Mattawa's intraday rise (+26 cm from midnight to 15:00 ET) supports the idea that OPG is running mid-valley stations at elevated output during peak demand hours. The Des Joachims pool dropped only 3 cm at 16:00 (vs midnight) despite the ORRPB daily figure showing 967 m³/s — pool consistency implies the daily average will finalize much lower (the 967 is likely near-instantaneous peak, not a true 24-h running mean). This matches the Dec 4 and 5 precedents. Tomorrow's retro-check will verify.
- **D21 Témiscaming:** Dec 6 prov 393 m³/s. Consistent between ORRPB and proxy. If this finalizes sub-400, the streak extends to 21 days. December revision pattern (-10 to -50 m³/s) would bring 393 to 343–383 m³/s — sub-400 regardless. Streak ending is not currently the base case, but watch the finalization.
- **Pipeline: on main branch after fetch + fast-forward (recurring detached-HEAD pattern, episode 9+). Pushed clean.**
- **V3 posterior CSV stale:** anchors on asof 2026-06-07 (182 days stale). `freshet-forecast.json` regenerated without change. Human queue item (V3 CSV update) remains unresolved.
- **ORRPB next update Dec 8.** Weekly schedule (Dec 1 → Dec 8).

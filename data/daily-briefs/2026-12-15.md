# Daily brief — 2026-12-15

*Generated automatically at 23:00 UTC. See `freshet-public/docs/analysis/Freshet_2026_Complete_Summary.md` for project context.*

*Data sources: cluster proxy (`freshet.xgrunt.com/history/`) HTTP 200 ✓. ORRPB forecast HTTP 200 128656b ✓ (UPDATED Dec 15 3:43 PM ET — first update since Dec 8). Vigilance 1195: proxy ingest T21 UTC Dec 15 fresh. V3 posterior: ran successfully (exit 0; anchors on asof 2026-06-07 — 191 days stale, unchanged — using W50 rollup anchor).*

---

## In plain language

### Upstream — the upper basin

Rainfall across the Ottawa River basin over the past several days has nudged flows upward throughout the system. Water draining from Lake Témiscaming finalized at 488 cubic metres per second for December 14 — confirming the eighth straight day above 400 m³/s. Today's provisional reading is 503 m³/s, a modest 15 m³/s above yesterday's final and well within the range typical of normal daily variation. That increase doesn't reach the thresholds that would require a formal sanity check. Upper-basin reservoirs are largely holding steady, with only Baskatong and Cabonga rising by three centimetres each — a reflection of slightly elevated inflow, not a dramatic storage event.

The bigger story is in the mid-valley. All of the generating stations on the Ottawa main stem below the Bryson dam — Des Joachims, Chenaux, Chats Falls, and finally Carillon at the river's mouth — ramped up substantially throughout December 15. At the Carillon dam, the terminal regulating structure at the basin's downstream end, releases climbed from roughly 1,555 m³/s yesterday to above 2,600 m³/s sustained all day today — a surge of about 68%. All of this water is passing through the turbines, with zero spill. This is an operational response: a combination of rainfall-driven inflow and generators meeting higher winter electricity demand. The mid-valley provisional daily figures from the ORRPB (the Ottawa River Regulation Planning Board) all show increases of 38–84% and are still partial-day averages; mandatory cross-checks against pool levels, downstream gauges, and the HQ hourly data all confirm these figures reflect a real event rather than a data artifact (see the Upper Basin Watch section). Additionally, a water diversion called the Barrière control structure — which routes water from the Cabonga reservoir into the upper Ottawa channel — opened around 11 AM Eastern time today after being closed since at least yesterday, adding about 85 cubic metres per second upstream.

Mattawa (a mid-valley monitoring point) has also been rising slowly throughout the week. Today's provisional reading is 152.57 m, up 9 cm from December 14's finalized value of 152.48 m. Per a well-documented pattern at this gauge, single-day moves reported before finalization tend to over-state; this figure is held as provisional and excluded from the headline until confirmed in tomorrow's run.

The ORRPB released its first updated forecast since December 8 this afternoon. It describes conditions as close to seasonal and explicitly attributes the increases to recent rainfall, projecting continued gradual rises before stabilizing by mid-week. No flood-watch language was added.

### At the property — Lac Coulonge / Mansfield

The gauge at Fort-Coulonge, which measures the water level at the property reach, read 106.278 metres at 9 PM Eastern — up 5.7 centimetres from the same hour yesterday. That rise continues a gentle upward drift linked to the rainfall event the ORRPB described in today's forecast. Even with this trend, the property sits 72 centimetres below the pre-alert level and well over a metre below the minor-flood threshold. The water is in entirely normal off-season territory.

The dam pond at the Bryson Generating Station — well downstream of the lake's south outlet, not visible from or adjacent to the Mansfield properties — increased its total release by about 6% today (from 465 to 494 m³/s), and notably the share going through the spillway rather than the turbines climbed from 36% to 40% (168 to 198 m³/s, an 18% increase in spilled flow). The dam pond level itself stayed essentially flat at 105.57 m. This is a routine operational adjustment at an elevated headpond, not a posture change driven by flooding. The dam pond has remained above its normal 47-cm operating band for 201 consecutive days — this is a long-running anomaly of regulatory interest documented in the case file, with no current property-safety implication.

The Hull dock gauge in Gatineau, which is used to trigger the spring-flood regulatory ceiling at Carillon, rose 17 cm today to 41.66 m. It is still 95 cm below the 42.61 m trigger level. The spring-flood regulatory regime at Carillon remains inactive — Day 204 without the trigger firing. If the current flow increases continued at today's pace for another five or six days, the trigger might approach; the ORRPB forecast calls for stabilization before that, but it is worth watching.

---

## TL;DR

**Dec 14 retros: D8 above-400 CONFIRMED at 488 m³/s (prov 523 → final 488; −35 m³/s, within 50 m³/s band ✓). Mattawa Dec 14 final 152.48 m (prov 152.66 held correctly; actual change −4 cm vs Dec 13 final 152.52 — brief correct ✓).**

**Day 227.** ORRPB Dec 15 update: "rainfall received recently…flows expected to continue increasing before stabilizing." Carillon real-time surge: 1555 → 2613 m³/s (+68%), sustained from T00 onwards, all turbined, 0% spill. Mid-valley ORRPB provisionals: Des Joachims 972 (+84%), Otto Holden 647 (+39%), Chats Falls 1178 (+49%), Carillon 2463 (+50%) — all ≥25%/150 sanity-check thresholds; mandatory check PASSED (HQ hourly corroboration, pool consistency, ORRPB precipitation attribution). Barrière (3-24) OPENED ~T16 today at **85 m³/s** — first nonzero in ≥24 h. Lac Coulonge T21 **106.278 m** (+5.7 cm vs T21 Dec 14; etat 0, 72.2 cm below pre-alert). Bryson: total +6.3% ⚠, spilled +17.5% ⚠ (197.69 m³/s, 40.0%); headpond **105.57 m** (D201 above band). Hull dock **41.66 m** (+17 cm; INACTIVE D204, 95 cm below trigger). Carillon amont **41.11 m** (ceiling N/A). Témiscaming D9 prov **503 m³/s** (PSPC; +15 m³/s vs D8 final 488; below thresholds). Reservoir: **2 falling · 10 steady · 2 rising** (Baskatong +3 cm, Cabonga +3 cm; Des Joachims −4 cm, Kipawa −5 cm).

---

## Lac Coulonge (the property gauge, Vigilance 1195)

*Source: proxy `river_readings` station 1195 T21 UTC Dec 15 (PRIMARY).*

| Metric | Value |
|---|---|
| Current level (Vigilance T21 UTC Dec 15) | **106.278 m** |
| 24h delta (T21 Dec 15 vs T21 Dec 14 106.221 m — exact 24h match) | **+5.7 cm** |
| Flood state | **etat 0 — fully normal** |
| Distance to pre-alert (107.00 m) | 72.2 cm below |
| Distance to minor flood (107.50 m) | 122.2 cm below |

---

## Bryson operating posture (HQ open-data)

*Source: `dam_releases?site_id=eq.3-46` + `dam_levels?station_id=eq.1-2964/1-2965`. Today: T19/T20 UTC Dec 15. Yesterday: T19/T20 UTC Dec 14 (precise 24h match).*

| Metric | Today (T19/T20 Dec 15) | Yesterday (T19/T20 Dec 14) | Δ |
|---|---|---|---|
| Total release (m³/s) | **494.15** | 465.05 | **+29.10 (+6.3%) ⚠** |
| Turbined (m³/s) | **296.46** | 296.75 | −0.29 (−0.1%) |
| Spilled (m³/s) | **197.69** | 168.29 | **+29.40 (+17.5%) ⚠** |
| Spill share (%) | **40.0%** | 34.2% | +3.8 pp |
| Headpond / amont (m) | **105.57** (T20) | 105.56 (T20 Dec 14) | +1 cm |
| Tailwater / aval (m) | **87.41** (T20) | 87.30 (T20 Dec 14) | +11 cm |
| Δh (head differential, m) | **18.16** | 18.26 | −0.10 m |

Total release (+6.3%) and spilled (+17.5%) both exceed the 5% flag threshold. Headpond 105.57 m — 90 cm above 104.67 m band ceiling; Day 201 above operating band. No headpond breach.

---

## Main-stem cascade (HQ centrales, m³/s total release)

*Source: `latest_dam_releases` T19/T20 UTC Dec 15.*

| Site | Total (m³/s) | Spill % |
|---|---|---|
| Première-Chute (3-33) | **278.17** | 0% |
| Quinze (3-31) | **277.68** | 0.4% (1.15 m³/s, trace) |
| Îles (3-32) | **281.64** | 0% |
| Rapide-2 (3-29) | **157.06** | 0% |
| Rapide-7 (3-28) | **156.05** | 0% |
| Bryson (3-46) | **494.15** | **40.0%** (197.69 m³/s spill; +3.8 pp from yesterday) |
| Paugan — Gatineau R. (3-65) | **316.06** | 0% |
| Rapides-Farmers — Gatineau mouth (3-67) | **455.28** | 0% |
| **Carillon — basin terminal (3-60)** | **2613.08** | 0% (all turbined; +68% vs yesterday 1555) |

---

## Upper basin watch (Témiscaming + mid-valley)

*Sources: `orrpb_river_flows` (temiscaming); `reservoir_readings` (timiskaming PSPC cross-check); `orrpb_river_levels` (mattawa, pembroke). All cluster proxy HTTP 200 ✓.*

| Metric | Today / Latest | 7 d ago (Dec 8) | Δ | Milestone / Note |
|---|---|---|---|---|
| Témiscaming Dec 15 — PSPC prov | **503 m³/s** | 419 (Dec 8 final) | +84 (7-day, prov) | Provisional partial-day T00; +15 m³/s vs Dec 14 final 488 (+3.1%; below 25%/150 sanity-check thresholds — no mandatory check required) |
| Témiscaming Dec 15 — PSPC cross-check | **503 m³/s** | — | — | Same PSPC source as orrpb_river_flows; no discrepancy. Lake level 178.79 m (ORRPB conditions T15, stable). |
| Témiscaming Dec 14 — FINALIZED | **488 m³/s** | — | — | **D8 above-400 CONFIRMED.** Prov range 523 (PSPC T00); final 488 (−35 m³/s, within 50 m³/s band). Brief correctly held provisional. |
| Quinze release → into lake (m³/s) | **277.68** (T19) | — | — | Steady; trace spill 1.15 m³/s (0.4%) |
| Barrière 3-24 / Cabonga 3-62 (m³/s) | **85.33** / 6.35 | 0 / ~6 | **3-24 OPENED** | Barrière zero T00–T15 Dec 15; opened to ~43 m³/s at T16, rising to ~85 m³/s by T17–T19. **Diversion state change — first nonzero in ≥24 h.** |
| Mattawa level (m) | **152.57** (Dec 15, prov) | 152.41 (Dec 8) | +16 cm (7-day, prov) | Dec 14 final 152.48 m (−4 cm vs Dec 13 final 152.52); Dec 15 prov +9 cm vs Dec 14 final. **Hold provisional** per documented T00 artifact pattern (≥5 cm single-day moves unconfirmed until next run; rising consistent with rainfall). |
| Pembroke level (m) | **111.30** (Dec 15, prov) | 111.17 (Dec 8) | +13 cm (7-day, prov) | Dec 14: 111.22; Dec 15 prov +8 cm. Rising. No flood threshold data. |

**Dec 14 retro-checks (mandatory):**

| Metric | Dec 14 figure (yesterday's brief) | Dec 14 final (DB) | Δ | Verdict |
|---|---|---|---|---|
| Témiscaming PSPC/orrpb | prov 523 m³/s (stated "below sanity-check thresholds; D8 above-400 provisional") | **488 m³/s** | −35 m³/s from prov | **CONFIRMED** (within 50 m³/s band; above-400 D8 confirmed; brief correctly deferred to today) |
| Mattawa | 152.66 m (held as provisional — brief correctly excluded from TL;DR) | **152.48 m** | −18 cm from prov (actual change: −4 cm vs Dec 13 final 152.52) | **CONFIRMED** (brief correctly held provisional; over-report at −18 cm is large but direction was uncertain; no level conclusion drawn) |

**Mid-valley surge — mandatory provisional-flow sanity checks (≥25% threshold exceeded):**

| Station | Dec 14 final | Dec 15 prov | Change | Check 1: Feasibility (T21 = 87.5% elapsed) | Check 2: Mass balance | Check 3: Pool consistency | Check 4: Downstream | Verdict |
|---|---|---|---|---|---|---|---|---|
| Des Joachims (OPG) | 527 | **972** | +84% | Floor = 21/24×972 = 850 m³/s; above Dec 14 final by 323 — consistent with sustained high discharge | ORRPB rainfall attribution; OPG operator drawdown | Pool **falling** (−4 cm, 152.18 m) ✓ | Chenaux 881, Chats 1178, Carillon 2613 HQ real-time ✓ | **PASSED** — provisional, reflects real operational ramp |
| Otto Holden (OPG) | 467 | **647** | +38.5% | Floor = 21/24×647 = 565; above Dec 14 final by 98 ✓ | Same precipitation event; operator drawdown | Pool **rising** (+6 cm, 177.36 m) — elevated inflow matching or exceeding outflow ✓ | Des Joachims downstream elevated ✓ | **PASSED** |
| Chats Falls (OPG) | 791 | **1178** | +48.9% | Floor = 21/24×1178 = 1030; above Dec 14 final by 239 ✓ | Same precipitation event | Chats Lake **rising** (+9 cm, 74.22 m) — inflow high ✓ | Carillon 2613 HQ real-time ✓ | **PASSED** |
| Carillon (HQ) | 1641 | **2463** | +50.1% | HQ hourly real-time confirms 2300–2600 m³/s sustained all day — no provisional/final cycle applies to hourly data | Same as above | Carillon amont flat (41.11 m, −1 cm) — balanced headpond ✓ | Hull dock +17 cm rising ✓ | **PASSED** — daily prov consistent with HQ hourly |
| Britannia (WSC) | 850 | **873** | +2.7% | Below thresholds; no check required | — | — | — | Unchecked (below threshold) |

These figures remain provisional partial-day means. They are reported in the mid-valley table above with "provisional — sanity check PASSED." They should not be treated as final until tomorrow's confirmation. The operational ramp is confirmed by HQ hourly real-time data for Carillon and by the ORRPB forecast attribution to recent rainfall.

**Above-400 streak (D1–D9):**

| Day | Date | Flow (m³/s) | Status |
|---|---|---|---|
| Last sub-400: Dec 6 (D21): 385 final | — | — | — |
| D1 above-400 | Dec 7 | 407 (DB final) | Confirmed |
| D2 | Dec 8 | 419 (DB final) | Confirmed |
| D3 | Dec 9 | 419 (DB final) | Confirmed |
| D4 | Dec 10 | 425 (DB final) | Confirmed |
| D5 | Dec 11 | 455 (DB final) | Confirmed |
| D6 | Dec 12 | 449 (DB final) | Confirmed |
| D7 | Dec 13 | 440 (DB final) | Confirmed |
| D8 | Dec 14 | **488 (DB final; prov 523 → final 488; CONFIRMED ✓)** | **Confirmed** |
| D9 prov | Dec 15 | 503 (PSPC T00, prov) | Provisional — below sanity-check thresholds |

**Reservoir balance (Dec 14 T00 → Dec 15 T00):**

| Reservoir | Dec 14 (T00) | Dec 15 (T00) | Δ | Status |
|---|---|---|---|---|
| Baskatong | 219.07 m | **219.10 m** | +3 cm | Rising |
| Dozois | 341.86 m | **341.86 m** | 0 cm | Steady |
| Rapide-7 | 308.91 m | **308.92 m** | +1 cm | Steady |
| Quinze | 263.02 m | **263.04 m** | +2 cm | Steady |
| Kipawa | 268.91 m | **268.86 m** | −5 cm | Falling |
| Témiscaming (Haileybury) | 178.75 m | **178.75 m** | 0 cm | Steady |
| Témiscaming (PSPC) | 178.77 m | **178.80 m** | +3 cm | Steady |
| Des Joachims | 152.22 m | **152.18 m** | −4 cm | Falling |
| Cabonga | 359.73 m | **359.76 m** | +3 cm | Rising |
| Mitchinamecus | 379.13 m | **379.14 m** | +1 cm | Steady |
| Kiamika | 266.54 m | **266.55 m** | +1 cm | Steady |
| Lady Evelyn | 288.75 m | **288.76 m** | +1 cm | Steady |
| Bark Lake (OPG) | 313.02 m | **313.04 m** | +2 cm | Steady |
| Poisson Blanc | 201.21 m | **201.22 m** | +1 cm | Steady |

**Balance: 2 falling · 10 steady · 2 rising** (Baskatong +3 cm, Cabonga +3 cm rising; Des Joachims −4 cm, Kipawa −5 cm falling). Des Joachims falling is consistent with elevated operational discharge (operator drawdown for peak generation). Kipawa falling is likely local dispatch at that reservoir. No basin-wide retention posture signal; 2 rising is below the 5-reservoir "active retention" flag threshold.

**Milestone bookkeeping (W50 rollup Dec 13 anchor + DB-verified Dec 14 + Dec 15 prov):**

| Milestone | W50 anchor (Dec 13) | Dec 14 | **Dec 15** |
|---|---|---|---|
| Days since May 2 peak (2,741 m³/s) | 225 | 226 | **227** |
| Bryson amont above band (104.67 m) | 199 | 200 | **201** |
| §15.3.5.1 trigger INACTIVE | 202 | 203 | **204** |
| Above-400 streak | D7 (confirmed) | D8 (confirmed: 488) | **D9 prov** |

---

## Carillon §15.3.5.1 directive check

*Source: `dam_levels?station_id=eq.1-3675` and `eq.1-2968` — cluster proxy HTTP 200 ✓, T20 UTC Dec 15.*

| Metric | Value | Threshold | Status |
|---|---|---|---|
| Hull dock (Gatineau, 1-3675) | **41.66 m** | 42.61 m servitude | **BELOW — trigger INACTIVE Day 204** (95 cm below trigger; +17 cm from yesterday 41.49 m) |
| Carillon amont (1-2968) | **41.11 m** | 40.08 m spring-flood ceiling (when Hull > 42.61) | Ceiling NOT in effect — trigger inactive |

§15.3.5.1 continuously inactive. Day 204 without the trigger active. Hull dock rising (+17 cm in 24 h) — if this pace continued for 5–6 days, the trigger would approach. ORRPB forecast calls for stabilization before that; monitor.

---

## Reservoir storage (latest_reservoir_readings)

*Source: cluster proxy `reservoir_readings` HTTP 200 ✓ — T00 UTC Dec 15.*

| Reservoir | Dec 14 (T00) | Dec 15 (T00) | Δ | Note |
|---|---|---|---|---|
| Baskatong | 219.07 m | **219.10 m** | +3 cm | Rising — consistent with rainfall-driven inflow from the Gatineau headwaters |
| Témiscaming (PSPC) | 178.77 m | **178.80 m** | +3 cm | Steady — elevated inflow matched by continued above-400 outflow |
| Dozois | 341.86 m | **341.86 m** | 0 cm | Steady |
| Bark Lake (OPG) | 313.02 m | **313.04 m** | +2 cm | Steady |

No reservoir rising >10 cm/day. No active retention posture signal. Baskatong rising is consistent with the precipitation event noted in the ORRPB forecast.

---

## ORRPB forecast (today vs yesterday)

*Source: `ottawariver.ca/conditions/?display=forecast` — HTTP 200 128656b ✓. Last Update: 2026-12-15 3:43 PM EST (2026-12-15T20:43:00Z). Next Update: 2026-12-22 4:00 PM EST (2026-12-22T21:00:00Z). Cadence: weekly.*

**UPDATED from Dec 8 — first new forecast since seven days ago.** Forecast text:

> *"Flows and water levels along the main stem of the Ottawa River are close to seasonal values for this time of year. With rainfall received recently across the basin, flows and levels increased gradually along the main stem and are expected to continue increasing over the coming days before stabilizing for the rest of the week."*

Changes from Dec 8:
- Dec 8 described conditions as "below average"; Dec 15 says "close to seasonal values" — an upward revision.
- Dec 8 called for stability; Dec 15 explicitly forecasts continued gradual increases before stabilization.
- Rainfall attribution confirms the operational ramp observed in mid-valley and Carillon data.

No flood-watch language. No new watch flag for Lac Coulonge or the property reach. The precipitation/climate claim ("rainfall received recently") is a general attribution, not a window-record or milestone claim; no follow-up against `seasonal_window_analysis.py` required.

---

## Anomaly flags

1. **Carillon real-time surge: 1555 → 2613 m³/s (+68%)** sustained from T00 onwards. All turbined, 0% spill. Confirmed by HQ hourly real-time throughout Dec 15. ORRPB attributes to rainfall across the basin. Mid-valley ORRPB daily provisionals all show ≥25% increases (Des Joachims +84%, Otto Holden +39%, Chats Falls +49%, Carillon +50%); mandatory sanity checks PASSED on all four (see Upper Basin Watch). Hull dock rose +17 cm in response (41.66 m, still 95 cm below trigger). No property-reach implication — mid-valley is downstream of Lac Coulonge.

2. **Barrière diversion (3-24) OPENED ~T16 Dec 15 at ~85 m³/s.** Zero for all prior hours back through Dec 14. Routing water from the Cabonga basin into the Upper Ottawa above Lac Coulonge. At 85 m³/s this is a modest addition to upstream inflow; transit time to Lac Coulonge is on the order of days. Flag per protocol: Barrière transition between zero and nonzero.

3. **Bryson: total release +6.3% (465 → 494 m³/s) and spilled +17.5% (168 → 198 m³/s)**. Both exceed the 5% flag threshold. Total headpond essentially unchanged (105.57 m, +1 cm). Consistent with operators increasing spill at high-headpond conditions as inflow rises modestly. No headpond breach; spill share 40.0% (from 36.2%).

4. **Hull dock +17 cm in 24 h (41.49 → 41.66 m)**. Largest single-day Hull dock rise since the trigger became inactive (Day 204). Still 95 cm below the 42.61 m servitude trigger. Rate bears watching against the ORRPB stabilization timeline.

5. **ORRPB forecast UPDATED — acknowledges rainfall and ongoing flow increases.** Prior forecast (Dec 8) called for stability; this forecast calls for further increases before stabilizing. Combined with Carillon surge, Barrière opening, and Lac Coulonge rising, this confirms a basin-wide rainfall event is underway, not just operator noise.

---

## Notes

- **Day 227** since the May 2 freshet peak (2,741 m³/s).
- **§15.3.5.1 trigger INACTIVE Day 204; Bryson amont above band Day 201.**
- **Dec 14 Témiscaming CONFIRMED:** prov 523 → final 488 m³/s. Within 50 m³/s band. D8 above-400 confirmed ✓. Brief correctly held provisional.
- **Dec 14 Mattawa final 152.48 m:** prov 152.66 m (held) → final 152.48 (−18 cm from prov; actual change −4 cm vs Dec 13 final 152.52). Brief correct to hold. The Mattawa over-report pattern continues to hold.
- **Dec 15 Mattawa prov 152.57 m:** +9 cm vs Dec 14 final 152.48. Per T00 artifact pattern, hold provisional — excluded from TL;DR headline band until confirmed in next run. Rising direction is plausible given precipitation event.
- **Carillon T19 real-time 2613 m³/s** vs ORRPB Dec 15 daily prov 2463 m³/s. Difference (150 m³/s) is because the ORRPB prov is a partial-day mean computed earlier in the day while the HQ real-time is the latest hourly point. Both confirm the operational ramp. The final ORRPB daily figure will be reported in tomorrow's retro-check.
- **Barrière (3-24) opened Dec 15 ~T16.** Community note at `data/community-notes/2026-08-21_barriere_diversion_restart.md` documents prior episode (Aug 2026, missed for 3 days). Today's opening detected at first nonzero T16 reading.
- **V3 posterior CSV stale (191 days at Dec 15).** `freshet-forecast.json` regenerated (exit 0); thresholds remain at Jun 7 anchor, unchanged. Season is effectively resolved (all thresholds at 1.0 or 0.0 posterior). W50 rollup Human Queue item #3 unresolved.
- **Pipeline:** Dec 15 is episode 19. W50 rollup is now published (anchor confirmed); using W50 as canonical baseline.

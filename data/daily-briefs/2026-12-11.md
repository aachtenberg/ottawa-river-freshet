# Daily brief — 2026-12-11

*Generated automatically at 22:05 UTC. See `freshet-public/docs/analysis/Freshet_2026_Complete_Summary.md` for project context.*

*Data sources: cluster proxy (`freshet.xgrunt.com/history/`) HTTP 200 ✓. ORRPB conditions/forecast HTTP 200 ✓ (unchanged from Dec 8; next update Dec 15). Vigilance 1195: proxy ingest T18 UTC Dec 11 fresh. V3 posterior: ran successfully (exit 0; anchors on asof 2026-06-07 — 187 days stale, unchanged — W50 human-queue item #5 unresolved).*

---

## In plain language

### Upstream — the upper basin

Water draining from Lake Témiscaming finalized December 10 at 425 cubic metres per second — down 45 from the brief's provisional figure of 470, within the expected day-end revision range. That is the fourth straight day that Témiscaming flows have held above 400 m³/s, following a quieter three-week stretch. Today's provisional reading is 499 m³/s, continuing the modest upward trend, though the December T00 artifact pattern means the final will likely land a little lower. These are routine late-autumn flows.

Reservoir levels across the basin remain stable, with Lake Témiscaming itself ticking up 5 centimetres overnight — the expected response to above-normal inflows, as the reservoir absorbs some of that water rather than passing it all downstream. Quinze and Poisson Blanc also rose slightly. No reservoir is rising fast enough to suggest anything other than normal off-season refill posture.

### At the property — Lac Coulonge / Mansfield

The gauge at Fort-Coulonge, which measures water levels at the property reach, read 106.16 metres at 6 PM Eastern time — up about 1.6 centimetres from the same hour yesterday, and sitting more than 84 centimetres below the pre-alert level and more than 134 centimetres below the minor-flood threshold. The property is in a fully normal off-season state.

The dam pond at the Bryson Generating Station — well downstream along the lake's south outlet, reached only after the lake narrows and winds a fair distance, not visible from or adjacent to the Mansfield properties — saw a notable shift in operating mode overnight. As of this afternoon, about 32% of the dam's water is passing through the spillway, compared to 71% yesterday at the same hour. The total release (around 436 cubic metres per second) is essentially unchanged — operators simply rerouted flow from the spillway to the turbines. This is an electricity-dispatch decision with no effect on river levels at the property reach.

---

## TL;DR

**Dec 10 retro: Témiscaming prov 470 → final 425 m³/s (−45 m³/s, within 50 m³/s band; D4 above-400 confirmed; no correction). Carillon prov 1376 → final 1396 m³/s (+20 m³/s; within band; confirmed). Mattawa prov 152.48 → final 152.45 m (brief correctly held provisional; Dec 9→10 change 0 cm).**

**Day 223.** Lac Coulonge T18 **106.157 m** (+1.6 cm 24h vs T18 Dec 10 106.141 m; etat 0, 84.3 cm below pre-alert). Bryson posture shift (D4 spill posture ended): spill% 71.4% (T17 Dec 10) → **31.9%** (T17 Dec 11); turbined +168.98 m³/s (+132%), spilled −178.40 m³/s (−56%); total −9.42 (−2.1%); transition observed Dec 10 ~T17→T23. Headpond T18 **105.54 m** (−4 cm; D197 above band, 87 cm above ceiling). Hull T18 **41.38 m** (INACTIVE D200). Carillon amont T17 **41.11 m**. Carillon HQ T17 **1592.57 m³/s** (0% spill); ORRPB Dec 11 prov 1934 m³/s — provisional, failed sanity check below threshold (see Notes). Témiscaming PSPC Dec 11 prov **499 m³/s** (Dec 10 final 425; +74 m³/s, +17.4%). Reservoir: **0 falling · 11 steady · 3 rising** (Timiskaming +5, Quinze +3, Poisson Blanc +3). ORRPB forecast unchanged (next Dec 15).

---

## Lac Coulonge (the property gauge, Vigilance 1195)

*Source: proxy `river_readings` station 1195 T18 UTC Dec 11 (PRIMARY).*

| Metric | Value |
|---|---|
| Current level (Vigilance T18 UTC Dec 11) | **106.157 m** |
| 24h delta (T18 Dec 11 vs T18 Dec 10 106.141 m) | **+1.6 cm** |
| Flood state | **etat 0 — fully normal** |
| Distance to pre-alert (107.00 m) | 84.3 cm below |
| Distance to minor flood (107.50 m) | 134.3 cm below |

---

## Bryson operating posture (HQ open-data)

*Source: `dam_releases?site_id=eq.3-46` + `dam_levels?station_id=eq.1-2964/1-2965`. Today: T17/T18 UTC Dec 11. Yesterday: T17/T18 UTC Dec 10 (precise 24h match).*

| Metric | Today (T17/T18 Dec 11) | Yesterday (T17/T18 Dec 10) | Δ |
|---|---|---|---|
| Total release (m³/s) | **435.69** | 445.11 | −9.42 (−2.1%) |
| Turbined (m³/s) | **296.60** | 127.62 | **+168.98 (+132%)** |
| Spilled (m³/s) | **139.09** | 317.49 | **−178.40 (−56%)** |
| Spill share (%) | **31.9%** | 71.4% | **−39.5 pp** |
| Headpond / amont (m) | **105.54** (T18) | 105.58 (T18 Dec 10) | −4 cm |
| Tailwater / aval (m) | **87.26** (T18) | ~87.23 (T20 Dec 10, brief ref) | ~+3 cm |
| Δh (head differential, m) | **18.28** | ~18.35 (brief ref) | ~−7 cm |

**D4 spill posture ended.** Turbined and spilled changes both greatly exceed the 5% flag threshold. Total release essentially flat (−2.1%). Transition observed Dec 10 between T17 (71.4% spill) and T23 (34.7% spill, Dec 10 T23 data: total 451.92, turbine 295.31, spill 156.60). By T17 today the new posture (predominantly turbine) is confirmed and stable. Headpond 105.54 m — 87 cm above the 104.67 m band ceiling; Day 197 above operating band.

---

## Main-stem cascade (HQ centrales, m³/s total release)

*Source: `latest_dam_releases` T17 UTC Dec 11.*

| Site | Total (m³/s) | Spill % |
|---|---|---|
| Première-Chute (3-33) | **282.84** | 0% |
| Quinze (3-31) | **274.04** | 0.4% (1.01 m³/s) |
| Îles (3-32) | **283.38** | 0% |
| Rapide-2 (3-29) | **239.72** | 0% |
| Rapide-7 (3-28) | **157.64** | 0% |
| Bryson (3-46) | **435.69** | **31.9%** (posture shift; was 71.4% Dec 10) |
| Paugan — Gatineau R. (3-65) | **238.16** | 0% |
| Rapides-Farmers — Gatineau mouth (3-67) | **253.09** | 0% |
| **Carillon — basin terminal (3-60)** | **1592.57** (HQ T17) | 0% |

Carillon: HQ T17 1592.57 m³/s. ORRPB Dec 11 prov 1934 m³/s — provisional-sanity-check below threshold, see Notes.

---

## Upper basin watch (Témiscaming + mid-valley)

*Sources: `orrpb_river_flows` (temiscaming); `reservoir_readings` (timiskaming PSPC cross-check); `orrpb_river_levels` (mattawa, pembroke). All cluster proxy HTTP 200 ✓.*

| Metric | Today / Latest | 7 d ago (Dec 4) | Δ | Milestone / Note |
|---|---|---|---|---|
| Témiscaming Dec 11 — PSPC prov | **499 m³/s** | 369 (Dec 4 final) | +130 (7-day) | Prov; +74 m³/s vs Dec 10 final (+17.4%) — below 25%/150 m³/s thresholds; no sanity check required |
| Témiscaming Dec 10 — FINALIZED | **425 m³/s** | — | — | D4 above-400 confirmed. Prov was 470; final 425 (−45 m³/s, within 50 m³/s band). |
| Témiscaming — PSPC/ORRPB cross-check | PSPC 499 / ORRPB Dec 11 prov 499 | — | — | Exact match; no discrepancy |
| Quinze release → into lake (m³/s) | **274.04** (T17) | ~281 (Dec 4) | −7 | Slight decline from Dec 10's 278.55 |
| Barrière 3-24 / Cabonga 3-62 (m³/s) | 0 / 6.35 | 0 / ~6 | unchanged | Barrière closed; no diversion state change |
| Mattawa level (m) | **152.46** (Dec 11, prov) | 152.31 (Dec 4) | +15 cm (7-day) | Dec 10 final 152.45; Dec 11 prov +1 cm vs Dec 10 final. Treat as provisional per T00 artifact pattern. |
| Pembroke level (m) | **111.19** (Dec 11) | 111.12 (Dec 4) | +7 cm (7-day) | Dec 10: 111.18; Dec 11: +1 cm (slight rise; noise range) |

**Dec 10 Témiscaming retro-check (mandatory):**

| Metric | Dec 10 prov (yesterday's brief) | Dec 10 final (DB) | Δ | Verdict |
|---|---|---|---|---|
| Témiscaming PSPC | 470 m³/s | **425 m³/s** | −45 m³/s | **CONFIRMED** (within 50 m³/s band; D4 above-400 unaffected) |

**Dec 10 Mattawa retro-check (mandatory):**

| Metric | Dec 10 prov (yesterday's brief) | Dec 10 final (DB) | Δ | Verdict |
|---|---|---|---|---|
| Mattawa T00 | 152.48 m (held as provisional) | **152.45 m** | −3 cm | **Artifact** (brief correctly held provisional; actual Dec 9→10 change was 0 cm, 152.45→152.45 m — matches upstream direction). |

**Dec 9 ORRPB/PSPC discrepancy note:** `orrpb_river_flows` now shows Dec 9 at 439 m³/s, up from yesterday's confirmed 419 (PSPC). Difference is 20 m³/s, within the 50 m³/s cross-check band. PSPC `reservoir_readings` still shows 419 for Dec 9. Minor ORRPB revision, no correction warranted.

**Above-400 streak (D1–D5):**

| Day | Date | Flow (m³/s) | Status |
|---|---|---|---|
| D22 (last sub-400 was Dec 6, D21: 375 final) | Dec 7 | 407 (DB final) | D1 above-400 |
| D23 | Dec 8 | 419 (DB final) | D2 |
| D24 | Dec 9 | 419 (DB/PSPC final) | D3 |
| D25 | Dec 10 | 425 (DB/PSPC final; prov 470→final 425, within band) | D4 |
| D26 prov | Dec 11 | 499 (PSPC prov) | D5 prov (above-400 confirmed through D4) |

**Reservoir balance (Dec 10 T00 → Dec 11 T00):**

| Reservoir | Dec 10 (T00) | Dec 11 (T00) | Δ | Status |
|---|---|---|---|---|
| Baskatong | 219.10 m | **219.11 m** | +1 cm | Steady |
| Dozois | 341.88 m | **341.87 m** | −1 cm | Steady |
| Rapide-7 | 308.98 m | **308.98 m** | 0 cm | Steady |
| Quinze | 262.93 m | **262.96 m** | +3 cm | Rising |
| Kipawa | 268.86 m | **268.86 m** | 0 cm | Steady |
| Témiscaming (PSPC) | 178.72 m | **178.77 m** | +5 cm | Rising |
| Timiskaming Haileybury | 178.70 m | **178.72 m** | +2 cm | Steady |
| Des Joachims | 152.19 m | **152.18 m** | −1 cm | Steady |
| Cabonga | 359.72 m | **359.72 m** | 0 cm | Steady |
| Mitchinamecus | 379.14 m | **379.14 m** | 0 cm | Steady |
| Kiamika | 266.49 m | **266.50 m** | +1 cm | Steady |
| Lady Evelyn | 288.81 m | **288.81 m** | 0 cm | Steady |
| Bark Lake (OPG) | 313.06 m | **313.05 m** | −1 cm | Steady |
| Poisson Blanc | 201.17 m | **201.20 m** | +3 cm | Rising |

**Balance: 0 falling · 11 steady · 3 rising** (Témiscaming +5, Quinze +3, Poisson Blanc +3). No reservoir rising >10 cm/day. Témiscaming lake rising 5 cm is consistent with above-normal upstream inflow (prov 499 m³/s); normal off-season refill posture.

**Milestone bookkeeping (W49 rollup Dec 6 anchor + DB-verified extension):**

| Milestone | W49 anchor (Dec 6) | Dec 7 | Dec 8 | Dec 9 | Dec 10 | **Dec 11** |
|---|---|---|---|---|---|---|
| Days since May 2 peak (2,741 m³/s) | 218 | 219 | 220 | 221 | 222 | **223** |
| Bryson amont above band (104.67 m) | 192 | 193 | 194 | 195 | 196 | **197** |
| §15.3.5.1 trigger INACTIVE | 195 | 196 | 197 | 198 | 199 | **200** |
| Sub-400 streak | D21 (375 final) — LAST day | D22→D1 above-400 | D23 | D24 | D25→D4 above-400 | **D26→D5 prov above-400** |

---

## Carillon §15.3.5.1 directive check

*Source: `dam_levels?station_id=eq.1-3675` and `eq.1-2968` — cluster proxy HTTP 200 ✓, T17/T18 UTC Dec 11.*

| Metric | Value | Threshold | Status |
|---|---|---|---|
| Hull dock (Gatineau, 1-3675) | **41.38 m** | 42.61 m servitude | **BELOW — trigger INACTIVE Day 200** (123 cm below trigger; −2 cm vs Dec 10 T18 41.40 m) |
| Carillon amont (1-2968) | **41.11 m** | 40.08 m spring-flood ceiling (when Hull > 42.61) | Ceiling NOT in effect — trigger inactive |

§15.3.5.1 continuously inactive. Milestone: Day 200 without the trigger being active.

---

## Reservoir storage (latest_reservoir_readings)

*Source: cluster proxy `reservoir_readings` HTTP 200 ✓ — T00 UTC Dec 11.*

| Reservoir | Dec 10 (T00) | Dec 11 (T00) | Δ | Note |
|---|---|---|---|---|
| Baskatong | 219.10 m | **219.11 m** | +1 cm | Steady |
| Témiscaming (PSPC) | 178.72 m | **178.77 m** | +5 cm | Modest refill; consistent with prov 499 m³/s inflow |
| Dozois | 341.88 m | **341.87 m** | −1 cm | Steady |
| Bark Lake (OPG) | 313.06 m | **313.05 m** | −1 cm | Steady |

No reservoir rising >10 cm/day. No active retention posture signal.

---

## ORRPB forecast (today vs yesterday)

*Source: `ottawariver.ca/conditions/?display=forecast` — HTTP 200 ✓. Last Update: 2026-12-08 3:08 PM EST (2026-12-08T20:08:00Z). Next Update: 2026-12-15 4:00 PM EST (2026-12-15T21:00:00Z). Cadence: weekly.*

**Unchanged from Dec 8 / Dec 9 / Dec 10 / today.** Forecast text:

> *"Flows and water levels along the main stem of the Ottawa River are below average at most locations for this time of year. Flows and levels are expected to remain fairly stable over the coming week."*

No new flood-risk language; stable outlook through Dec 15.

---

## Anomaly flags

1. **Bryson posture shift (D4 spill posture ended):** Spill% 71.4% (Dec 10 T17) → 31.9% (Dec 11 T17). Turbined +168.98 m³/s (+132%), spilled −178.40 m³/s (−56%). Transition observed Dec 10 ~T17→T23. Total release essentially flat (−2.1%). No flood risk — an electricity-dispatch reallocation.

2. **§15.3.5.1 trigger INACTIVE Day 200; Bryson amont above band Day 197.** Ongoing status.

None have flood-risk implications. Lac Coulonge etat 0, 84.3 cm below pre-alert.

---

## Notes

- **Day 223** since the May 2 freshet peak (2,741 m³/s).
- **§15.3.5.1 trigger INACTIVE Day 200:** a minor milestone.
- **Dec 10 Témiscaming final 425 m³/s:** prov 470 → final 425 (−45 m³/s, within 50 m³/s band; CONFIRMED per rules). D4 above-400 unaffected.
- **Dec 10 Mattawa final 152.45 m:** prov 152.48 → final 152.45 (brief correctly held provisional; Dec 9→10 actual change 0 cm). Recurring T00 artifact confirmed.
- **Mattawa Dec 11 prov (152.46 m):** +1 cm vs Dec 10 final 152.45. Treat as provisional per T00 artifact.
- **Dec 9 ORRPB revision:** `orrpb_river_flows` Dec 9 revised to 439 m³/s from yesterday's confirmed 419 (PSPC). Discrepancy 20 m³/s — within 50 m³/s band; no correction warranted. PSPC remains 419.
- **Carillon Dec 11 provisional sanity check:** ORRPB Dec 11 prov 1934 m³/s vs Dec 10 final 1396 m³/s (+538 m³/s, +38.5%) — exceeds the 25%/150 m³/s double threshold, so mandatory check applies. (1) Feasibility back-out at H=17: floor = (17/24)×1934 = 1370 m³/s — plausible (above recent Dec 9 final 1642 floor). HQ T17 hourly 1592.57 m³/s — consistent, but implies overnight hours averaged ~1955 m³/s. (2) Mass balance: a Carillon increase at this scale would require basin-wide dispatch increases; the Bryson shift from spillway to turbines does not raise total release. Mid-valley (Des Joachims prov 514 m³/s, up only 23 from Dec 10 final 491) and Gatineau inflows are modest. (3) Pool consistency: Carillon amont T17 41.11 m (−1 cm from Dec 10), flat to slightly falling — not inconsistent with higher throughput, but provides no confirmation. Overall: plausible but not confirmable at time of brief. Figure reported in cascade table; NOT in TL;DR or plain language. Dec 10 Carillon retro: prov 1376 → final 1396 m³/s (+20 m³/s within band; confirmed OK).
- **V3 posterior CSV stale (187 days at Dec 11 — W50; item #5 unresolved).** `freshet-forecast.json` regenerated (exit 0); thresholds remain at 1.0.
- **Pipeline:** Dec 11 is episode 15.

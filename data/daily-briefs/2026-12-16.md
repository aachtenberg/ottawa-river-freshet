# Daily brief — 2026-12-16

*Generated automatically at 23:00 UTC. See `freshet-public/docs/analysis/Freshet_2026_Complete_Summary.md` for project context.*

*Data sources: cluster proxy (`freshet.xgrunt.com/history/`) HTTP 200 ✓. ORRPB forecast HTTP 200 128648b ✓ (unchanged — last updated Dec 15 3:43 PM ET; next Dec 22). Vigilance 1195: proxy ingest T21 UTC Dec 16 fresh. V3 posterior: ran successfully (exit 0; anchors on asof 2026-06-07 — 192 days stale, unchanged — using W50 rollup anchor).*

---

## In plain language

### Upstream — the upper basin

**Corrections from yesterday:** The December 15 brief headlined inflated provisional figures for two mid-valley generating stations — Des Joachims (972 m³/s) and Otto Holden (647 m³/s) — after a sanity check that passed on plausibility grounds but failed to flag that the floor constraint eliminated those figures as valid running means. The finalized December 15 figures are Des Joachims 628 m³/s and Otto Holden 554 m³/s — real increases from December 14 (up 19% and 19% respectively), but not the near-doubling reported. The underlying story remains accurate: the Carillon terminal dam did run a large operational ramp — that figure (2,446 m³/s daily average) was confirmed. And the system response to rainfall was real. But the mid-valley specifics were inflated artifacts, not measurements of an actual surge of that magnitude.

Today, water draining from Lake Témiscaming continued above 400 m³/s for a tenth consecutive day on a provisional basis (531 cubic metres per second). This is consistent with the last several days and doesn't require a formal sanity check — the change from yesterday's finalized 496 m³/s is only 7%, well below the threshold. The upper-basin reservoirs are largely quiet: a handful are nudging upward slightly (Kiamika up 7 cm, Poisson Blanc up 8 cm, Mitchinamecus up 3 cm), consistent with the lingering effects of last week's rainfall still draining through the headwater sub-basins.

A notable development at the downstream end: Carillon — the terminal dam at the mouth of the Ottawa River, some 200 kilometres from the property — has begun spilling water over its gates for the first time in this sequence. At T19 UTC today, about 176 m³/s was going through the spillway alongside 2,498 m³/s through the turbines. The total release (2,674 m³/s) is a modest 2.3% above yesterday. This is an operational posture change worth noting; it reflects elevated headpond conditions rather than a surge, and has no property-reach implication given the distance. Mattawa — a monitoring point in the mid-valley reach — is essentially steady at 152.46 m today (down 3 cm from yesterday's finalized 152.49 m), confirming that no large wave is currently in transit.

### At the property — Lac Coulonge / Mansfield

The gauge at Fort-Coulonge, which measures the water level at the property reach, read 106.360 m at 9 PM Eastern time — up 8.2 centimetres from the same hour yesterday. That continuing rise is consistent with the rainfall-fed inflow the ORRPB described in its December 15 forecast. Even with this trend — now a week of gradual upward movement — the property sits 64 centimetres below the pre-alert level and over a metre below the minor-flood threshold. Conditions remain well within normal off-season range.

The dam pond at the Bryson Generating Station — well downstream of the lake's south outlet, not visible from or adjacent to the Mansfield properties — increased its total release by 8.6% today (from 494 to 537 m³/s), with essentially all of the increase going through the spillway rather than the turbines (spilled flow up 22%, from 198 to 241 m³/s). The dam pond level itself is flat at 105.56 m — an elevated headpond where operators are adjusting the spill-to-turbine balance as inflow conditions shift. The dam pond has remained above its normal 47-centimetre operating band for 202 consecutive days.

The ORRPB forecast is unchanged from yesterday's update: flows expected to continue rising before stabilizing by mid-week. Next forecast update is December 22. The Hull dock gauge in Gatineau (the trigger that activates the spring-flood regulatory regime at Carillon) is at 41.70 m — 91 centimetres below the 42.61 m trigger. The spring-flood ceiling at Carillon remains inactive for Day 205.

---

## TL;DR

**CORRECTIONS: Dec 15 Des Joachims prov 972 m³/s → final 628 (ARTIFACT — floor 850 > final; implied negative remaining-hours flow); Otto Holden prov 647 → final 554 (ARTIFACT — floor 566 > final; implied negative). Brief passed sanity check but should not have — floor constraint violated in both cases. Carillon prov 2463 → final 2446 (CONFIRMED). Chats Falls prov 1178 → final 1084 (REVISED, passes floor test). Témiscaming D9 prov 503 → final 496 (CONFIRMED ✓).**

**Day 228.** Carillon SPILL ONSET: 0% → 6.6% (175.97 m³/s spill, total 2673.70 m³/s, +2.3%). Bryson: total +8.6% ⚠, spilled +22.1% ⚠ (241.32 m³/s, 45.0%); headpond flat 105.56 m (D202 above band). Lac Coulonge T21 **106.360 m** (+8.2 cm vs T21 Dec 15; etat 0, 64.0 cm below pre-alert). Témiscaming D10 prov **531 m³/s** (PSPC; +35 m³/s vs D9 final 496; below sanity-check thresholds). Mattawa **152.46 m** (−3 cm vs Dec 15 final 152.49; steady, hold provisional). Pembroke **111.32 m** (+3 cm prov). Hull dock **41.70 m** (+4 cm; INACTIVE D205, 91 cm below trigger). Carillon amont **41.13 m** (ceiling N/A). Reservoir: **2 falling · 9 steady · 3 rising** (Kiamika +7 cm, Poisson Blanc +8 cm, Mitchinamecus +3 cm rising; Dozois −6 cm, Lady Evelyn −3 cm falling). ORRPB forecast unchanged (last updated Dec 15, next Dec 22).

---

## Lac Coulonge (the property gauge, Vigilance 1195)

*Source: proxy `river_readings` station 1195 T21 UTC Dec 16 (PRIMARY).*

| Metric | Value |
|---|---|
| Current level (Vigilance T21 UTC Dec 16) | **106.360 m** |
| 24h delta (T21 Dec 16 vs T21 Dec 15 106.278 m — exact 24h match) | **+8.2 cm** |
| Flood state | **etat 0 — fully normal** |
| Distance to pre-alert (107.00 m) | 64.0 cm below |
| Distance to minor flood (107.50 m) | 114.0 cm below |

---

## Bryson operating posture (HQ open-data)

*Source: `dam_releases?site_id=eq.3-46` + `dam_levels?station_id=eq.1-2964/1-2965`. Today: T19/T20 UTC Dec 16. Yesterday: T19/T20 UTC Dec 15 (precise 24h match).*

| Metric | Today (T19/T20 Dec 16) | Yesterday (T19/T20 Dec 15) | Δ |
|---|---|---|---|
| Total release (m³/s) | **536.70** | 494.15 | **+42.55 (+8.6%) ⚠** |
| Turbined (m³/s) | **295.37** | 296.46 | −1.09 (−0.4%) |
| Spilled (m³/s) | **241.32** | 197.69 | **+43.63 (+22.1%) ⚠** |
| Spill share (%) | **45.0%** | 40.0% | +5.0 pp |
| Headpond / amont (m) | **105.56** (T20) | 105.57 (T20 Dec 15) | −1 cm |
| Tailwater / aval (m) | **87.54** (T20) | 87.41 (T20 Dec 15) | +13 cm |
| Δh (head differential, m) | **18.02** | 18.16 | −0.14 m |

Total release (+8.6%) and spilled (+22.1%) both exceed the 5% flag threshold. Headpond 105.56 m — 89 cm above 104.67 m band ceiling; Day 202 above operating band. No new headpond breach (ongoing elevated condition).

---

## Main-stem cascade (HQ centrales, m³/s total release)

*Source: `latest_dam_releases` T19/T20 UTC Dec 16.*

| Site | Total (m³/s) | Spill % |
|---|---|---|
| Première-Chute (3-33) | **279.95** | 0% |
| Quinze (3-31) | **280.25** | 0.4% (1.14 m³/s, trace) |
| Îles (3-32) | **285.74** | 0% |
| Rapide-2 (3-29) | **156.78** | 0% |
| Rapide-7 (3-28) | **156.32** | 0% |
| Bryson (3-46) | **536.70** | **45.0%** (241.32 m³/s; +5.0 pp from yesterday) |
| Paugan — Gatineau R. (3-65) | **316.11** | 0% |
| Rapides-Farmers — Gatineau mouth (3-67) | **395.08** | 0% |
| **Carillon — basin terminal (3-60)** | **2673.70** | **6.6%** (175.97 m³/s spill; **NEW — was 0% yesterday**) |

---

## Upper basin watch (Témiscaming + mid-valley)

*Sources: `orrpb_river_flows` (temiscaming); `reservoir_readings` (timiskaming PSPC cross-check); `orrpb_river_levels` (mattawa, pembroke). All cluster proxy HTTP 200 ✓.*

| Metric | Today / Latest | 7 d ago (Dec 9) | Δ | Milestone / Note |
|---|---|---|---|---|
| Témiscaming Dec 16 — PSPC prov | **531 m³/s** | 431 (Dec 9 final) | +100 (7-day, prov) | Provisional T00; +35 m³/s vs Dec 15 final 496 (+7.1%; below 25%/150 sanity-check thresholds — no mandatory check required) |
| Témiscaming Dec 16 — PSPC cross-check | **531 m³/s** | — | — | Matches orrpb_river_flows exactly; no discrepancy. Lake level 178.79 m (PSPC, stable −1 cm). |
| Témiscaming Dec 15 — FINALIZED | **496 m³/s** | — | — | **D9 above-400 CONFIRMED.** Prov 503 (yesterday's brief) → final 496 (−7 m³/s, within 50 m³/s band ✓). **Also note Dec 14 DB revision: brief stated 488, DB now 497 (+9 m³/s minor revision; above-400 D8 unaffected).** |
| Quinze release → into lake (m³/s) | **280.25** (T19) | — | — | Steady; trace spill 1.14 m³/s (0.4%) |
| Barrière 3-24 / Cabonga 3-62 (m³/s) | **83.44** / 6.35 | 0 / ~6 | No change from Dec 15 | Barrière opened Dec 15 ~T16; stable at ~83–85 m³/s throughout Dec 16. No new state change. |
| Mattawa level (m) | **152.46** (Dec 16, prov) | 152.34 (Dec 9) | +12 cm (7-day, prov) | Dec 15 final 152.49; Dec 16 prov −3 cm vs Dec 15 final. **Steady** (below ±5 cm hold threshold; hold provisional per documented T00 artifact pattern). |
| Pembroke level (m) | **111.32** (Dec 16, prov) | 111.21 (Dec 9) | +11 cm (7-day, prov) | Dec 15: 111.29; Dec 16 prov +3 cm. Rising slowly. No flood threshold data. |

**Dec 15 retro-checks (mandatory):**

| Metric | Dec 15 figure (yesterday's brief) | Dec 15 final (DB) | Δ | Floor (h=21) | Verdict |
|---|---|---|---|---|---|
| Témiscaming PSPC | prov 503 m³/s (D9 above-400 provisional) | **496 m³/s** | −7 m³/s | N/A (< 25% threshold) | **CONFIRMED** (within 50 m³/s band; above-400 D9 confirmed ✓) |
| Des Joachims | headlined 972 m³/s (prov; sanity-check "PASSED") | **628 m³/s** | −344 m³/s (−35%) | (21/24)×972 = **850**; 628 < 850 — floor violated | **ARTIFACT** ⚠ (implied remaining-hours mean: (24×628 − 21×972)/3 = −1780 m³/s; impossible) |
| Otto Holden | headlined 647 m³/s (prov; sanity-check "PASSED") | **554 m³/s** | −93 m³/s (−14%) | (21/24)×647 = **566**; 554 < 566 — floor violated | **ARTIFACT** ⚠ (implied remaining-hours mean: (24×554 − 21×647)/3 = −97 m³/s; negative) |
| Chats Falls | headlined 1178 m³/s (prov; sanity-check "PASSED") | **1084 m³/s** | −94 m³/s (−8.0%) | (21/24)×1178 = 1031; 1084 > 1031 ✓ | **REVISED** (floor test passes; outside 50 m³/s but within 10% band by one criterion — broadly plausible; brief correctly labeled provisional) |
| Carillon ORRPB daily | headlined 2463 m³/s (prov; sanity-check "PASSED") | **2446 m³/s** | −17 m³/s (−0.7%) | N/A (< 25% threshold; HQ hourly used as check) | **CONFIRMED** ✓ |

**Root-cause note:** The sanity-check for Des Joachims and Otto Holden evaluated whether the floor (850, 566) was physically plausible relative to the prior day's final — and it was. The check failed to additionally test whether a final BELOW the floor would invalidate the provisional. Any final below the floor retroactively classifies the provisional as an artifact; that test must be run once the final is known. The underlying operational ramp at Carillon (HQ hourly 2613 m³/s, confirmed by final 2446) was real. The mid-valley Des Joachims and Otto Holden provisional figures were inflated by the same mechanism documented on 2026-08-05.

**Above-400 streak (D1–D10):**

| Day | Date | Flow (m³/s) | Status |
|---|---|---|---|
| Last sub-400: Dec 6 (D21): 375 final | — | — | — |
| D1 above-400 | Dec 7 | 407 (DB final) | Confirmed |
| D2 | Dec 8 | 419 (DB final) | Confirmed |
| D3 | Dec 9 | 431 (DB final) | Confirmed |
| D4 | Dec 10 | 425 (DB final) | Confirmed |
| D5 | Dec 11 | 455 (DB final) | Confirmed |
| D6 | Dec 12 | 449 (DB final) | Confirmed |
| D7 | Dec 13 | 440 (DB final) | Confirmed |
| D8 | Dec 14 | **497 (DB current; brief stated 488 — minor +9 m³/s DB revision, above-400 unaffected)** | Confirmed |
| D9 | Dec 15 | **496 (DB final; prov 503 → final 496; CONFIRMED ✓)** | Confirmed |
| D10 prov | Dec 16 | 531 (PSPC T00, prov) | Provisional — below sanity-check thresholds |

**Reservoir balance (Dec 15 T00 → Dec 16 T00):**

| Reservoir | Dec 15 (T00) | Dec 16 (T00) | Δ | Status |
|---|---|---|---|---|
| Baskatong | 219.10 m | **219.11 m** | +1 cm | Steady |
| Dozois | 341.86 m | **341.80 m** | −6 cm | Falling |
| Rapide-7 | 308.92 m | **308.93 m** | +1 cm | Steady |
| Quinze | 263.04 m | **263.05 m** | +1 cm | Steady |
| Kipawa | 268.86 m | **268.87 m** | +1 cm | Steady |
| Témiscaming (Haileybury) | 178.75 m | **178.74 m** | −1 cm | Steady |
| Témiscaming (PSPC) | 178.80 m | **178.79 m** | −1 cm | Steady |
| Des Joachims | 152.18 m | **152.18 m** | 0 cm | Steady |
| Cabonga | 359.76 m | **359.75 m** | −1 cm | Steady |
| Mitchinamecus | 379.14 m | **379.17 m** | +3 cm | Rising |
| Kiamika | 266.55 m | **266.62 m** | +7 cm | Rising |
| Lady Evelyn | 288.76 m | **288.73 m** | −3 cm | Falling |
| Bark Lake | 313.04 m | **313.04 m** | 0 cm | Steady |
| Poisson Blanc | 201.22 m | **201.30 m** | +8 cm | Rising |

**Balance: 2 falling · 9 steady · 3 rising** (Kiamika +7 cm, Poisson Blanc +8 cm, Mitchinamecus +3 cm rising; Dozois −6 cm, Lady Evelyn −3 cm falling). Three-reservoir rise is below the 5-reservoir "active retention" flag threshold. Dozois falling is consistent with elevated operational discharge at Des Joachims (operator drawdown).

**Milestone bookkeeping (W50 rollup Dec 13 anchor + DB-verified Dec 14–15 + Dec 16 prov):**

| Milestone | W50 anchor (Dec 13) | Dec 14 | Dec 15 | **Dec 16** |
|---|---|---|---|---|
| Days since May 2 peak (2,741 m³/s) | 225 | 226 | 227 | **228** |
| Bryson amont above band (104.67 m) | 199 | 200 | 201 | **202** |
| §15.3.5.1 trigger INACTIVE | 202 | 203 | 204 | **205** |
| Above-400 streak | D7 (confirmed) | D8 (confirmed: 497 DB) | D9 (confirmed: 496) | **D10 prov** |

---

## Carillon §15.3.5.1 directive check

*Source: `dam_levels?station_id=eq.1-3675` and `eq.1-2968` — cluster proxy HTTP 200 ✓, T20 UTC Dec 16.*

| Metric | Value | Threshold | Status |
|---|---|---|---|
| Hull dock (Gatineau, 1-3675) | **41.70 m** | 42.61 m servitude | **BELOW — trigger INACTIVE Day 205** (91 cm below trigger; +4 cm from yesterday 41.66 m) |
| Carillon amont (1-2968) | **41.13 m** | 40.08 m spring-flood ceiling (when Hull > 42.61) | Ceiling NOT in effect — trigger inactive |

§15.3.5.1 continuously inactive. Day 205 without the trigger active. Hull dock rising slowly (+4 cm today, +21 cm over 2 days). Carillon amont flat to slight rise (+2 cm). ORRPB forecast calls for stabilization by mid-week.

---

## Reservoir storage (latest_reservoir_readings)

*Source: cluster proxy `reservoir_readings` HTTP 200 ✓ — T00 UTC Dec 16.*

| Reservoir | Dec 15 (T00) | Dec 16 (T00) | Δ | Note |
|---|---|---|---|---|
| Baskatong | 219.10 m | **219.11 m** | +1 cm | Steady — post-rainfall inflow stabilizing |
| Témiscaming (PSPC) | 178.80 m | **178.79 m** | −1 cm | Steady — outflow (531 m³/s) matching elevated inflow from Quinze |
| Dozois | 341.86 m | **341.80 m** | −6 cm | Falling — OPG operator drawdown for generation |
| Bark Lake | 313.04 m | **313.04 m** | 0 cm | Steady |

No reservoir rising >10 cm/day. No active retention posture signal.

---

## ORRPB forecast (today vs yesterday)

*Source: `ottawariver.ca/conditions/?display=forecast` — HTTP 200 128648b ✓. Last Update: 2026-12-15 3:43 PM EST (2026-12-15T20:43:00Z). Next Update: 2026-12-22 4:00 PM EST (2026-12-22T21:00:00Z). Cadence: weekly.*

**Unchanged from Dec 15 brief** — forecast text identical to yesterday:

> *"Flows and water levels along the main stem of the Ottawa River are close to seasonal values for this time of year. With rainfall received recently across the basin, flows and levels increased gradually along the main stem and are expected to continue increasing over the coming days before stabilizing for the rest of the week."*

---

## Anomaly flags

1. **Carillon SPILL ONSET: 0% → 6.6% (175.97 m³/s).** Total release 2,673.70 m³/s (+2.3% from yesterday's real-time 2,613 m³/s). Transition from all-turbine to mixed turbine-spill posture. Headpond flat (41.13 m Carillon amont, +2 cm). Hull dock still 91 cm below the 42.61 m trigger; §15.3.5.1 ceiling not in effect. Anomaly per protocol: cascade site transitioning from 0% to non-trivial spill.

2. **CORRECTIONS — Dec 15 Des Joachims and Otto Holden provisional artifacts.** Yesterday's brief headlined Des Joachims 972 m³/s (+84%) and Otto Holden 647 m³/s (+39%) as sanity-check-PASSED provisional figures. Both fail the floor constraint on finalization: Des Joachims final 628 m³/s (floor 850; implied remaining-hours mean −1,780 m³/s), Otto Holden final 554 m³/s (floor 566; implied −97 m³/s). Both are ARTIFACTs. The sanity check incorrectly evaluated floor plausibility against the prior day's final rather than noting that any final below the floor retroactively invalidates the provisional. Chats Falls prov 1178 → final 1084 (REVISED, floor passes). Carillon prov 2463 → final 2446 (CONFIRMED). The underlying Carillon operational ramp was real and confirmed.

3. **Bryson: total release +8.6% (494 → 537 m³/s) and spilled +22.1% (198 → 241 m³/s).** Both exceed the 5% flag threshold. Headpond flat. Spill share up to 45.0% (+5 pp). Elevated spill posture at high headpond (Day 202 above band) persists.

---

## Notes

- **Day 228** since the May 2 freshet peak (2,741 m³/s).
- **§15.3.5.1 trigger INACTIVE Day 205; Bryson amont above band Day 202.**
- **Dec 15 Témiscaming CONFIRMED:** prov 503 → final 496 m³/s. Within 50 m³/s band; D9 above-400 confirmed ✓.
- **Dec 14 Témiscaming DB revision:** brief stated 488 m³/s; DB now shows 497 m³/s (+9 m³/s). Above-400 D8 unaffected.
- **Dec 16 Mattawa prov 152.46 m:** −3 cm vs Dec 15 final 152.49 m. Below ±5 cm hold threshold; likely near-final, steady direction, but held provisional per T00 artifact protocol until confirmed.
- **Carillon T19 real-time 2673.70 m³/s** vs ORRPB Dec 16 prov 2563 m³/s. Difference (110 m³/s) reflects partial-day averaging; both confirm spill onset today. ORRPB Dec 15 final 2446 m³/s confirmed yesterday's brief figure within band.
- **Barrière (3-24) stable at ~83–85 m³/s** since opening Dec 15 ~T16. No second state change.
- **Dec 15 sanity-check failure — protocol note:** The brief's check framework evaluated floors by asking "is this floor plausible given recent flows?" but did not explicitly gate on "and if the final falls below this floor, we must retroactively classify the provisional as an artifact." That retro-gate is now explicit in this run's check table. W51 rollup should log this as a check-protocol gap to address in the brief-routine prompt (Human Queue item).
- **V3 posterior CSV stale (192 days at Dec 16).** `freshet-forecast.json` regenerated (exit 0); thresholds unchanged at Jun 7 anchor.
- **Pipeline:** Dec 16 is episode 20. W50 rollup used as canonical baseline for streaks.

# Daily brief — 2026-12-17

*Generated automatically at 23:01 UTC. See `freshet-public/docs/analysis/Freshet_2026_Complete_Summary.md` for project context.*

*Data sources: cluster proxy (`freshet.xgrunt.com/history/`) HTTP 200 ✓. ORRPB forecast HTTP 200 128649b ✓ (unchanged — last updated Dec 15 3:43 PM ET; next Dec 22). Vigilance 1195: proxy ingest T21 UTC Dec 17 fresh. V3 posterior: ran successfully (exit 0; anchors on asof 2026-06-07 — 193 days stale, unchanged — using W50 rollup anchor).*

---

## In plain language

### Upstream — the upper basin

Water draining from Lake Témiscaming continued above 400 cubic metres per second for an eleventh consecutive day on a provisional basis (506 m³/s), essentially unchanged from yesterday's finalized figure of 503 m³/s. The small diversion from the Cabonga basin into the Upper Ottawa (opened December 15) remains stable at around 82 m³/s. The reservoir picture is calm: most of the basin's storage reservoirs are holding steady, with three nudging gently upward (Baskatong, Kiamika, Poisson Blanc, all by 3–4 centimetres) — normal off-season absorption of residual rainfall drainage — and three gently falling (Des Joachims pool, Dozois, Témiscaming) in line with ongoing regulated discharge.

Downstream of the property reach — well below Lac Coulonge — the mid-valley generating stations on the Ontario side of the Ottawa River increased their daily average output on December 17. This reflects a combination of elevated inflow from last week's rain event and storage drawdown at the Des Joachims reservoir. These are downstream stations and their flows do not indicate approaching water from upstream.

### At the property — Lac Coulonge / Mansfield

The gauge at Fort-Coulonge — which measures the water level in the river reach beside the Mansfield properties — read 106.389 m at 9 PM Eastern time, up about 3 centimetres from the same hour yesterday. The pace of rise has slowed compared to earlier in the week: the lake is still climbing, but gently, in a range that remains well under a metre below the pre-alert level and over a metre below the minor-flood threshold. Conditions are fully normal for this time of year.

The dam pond at the Bryson Generating Station — well downstream of Lac Coulonge, reached by winding through the lake's south outlet and several kilometres of river — is essentially unchanged from yesterday: still releasing around 536 cubic metres per second with roughly half going through the spillway and half through the turbines. The dam pond level is flat at 105.55 metres — an elevated headpond where the operator continues to balance turbine and spill output. The pond has held above its normal operating range for 203 consecutive days.

The terminal dam at Carillon, more than 200 kilometres downstream, reversed course today: after briefly spilling about 176 cubic metres per second through its spillway gates yesterday (the first spill in this sequence), it returned today to routing all flow through its turbines, at a lower total of 2,363 m³/s. This change happens far below the property and has no property-reach implication.

The ORRPB forecast is unchanged from its December 15 update: levels expected to continue rising before stabilizing by mid-week. Next update is December 22.

---

## TL;DR

**RETRO: Dec 16 Témiscaming D10 prov 531 → final 503 m³/s (CONFIRMED ✓; Δ = −28 m³/s, within 50 m³/s band; floor (21/24)×531 = 464.6 m³/s, 503 > 464.6 ✓; D10 above-400 confirmed ✓). Mattawa Dec 16 prov 152.46 → final 152.47 m (CONFIRMED ✓). Pembroke Dec 16 prov 111.32 → final 111.34 m (CONFIRMED ✓). No corrections to yesterday's brief.**

**Day 229.** Lac Coulonge T21 **106.389 m** (+2.9 cm vs T21 Dec 16 106.360 m; etat 0, 61.1 cm below pre-alert). Carillon SPILL REVERSION: 6.6% → 0% (total 2363.42 m³/s, −310.28 m³/s / −11.6% vs T19 Dec 16). Bryson: total 536.09 m³/s (~unchanged vs T20 Dec 16 535.99 m³/s, +0.02%); spill 241.10 m³/s / 45.0% (unchanged); headpond 105.55 m (D203 above band, −1 cm). Témiscaming D11 prov **506 m³/s** (PSPC; +3 m³/s vs D10 final 503; well below sanity-check thresholds). Mattawa prov T00 **152.35 m** (apparent −12 cm vs Dec 16 final 152.47 m; hold — T00 artifact pattern; direction unclear). Pembroke 111.31 m (−3 cm vs Dec 16 final 111.34 m; slow decline). Hull dock **41.71 m** (+1 cm; INACTIVE D206, 90 cm below trigger). Carillon amont **41.12 m** (ceiling N/A). Mid-valley (downstream, all prov h=23 — feasibility passes): Des Joachims 771 m³/s (+18.1%; floor 739), Otto Holden 693 m³/s (+24.4%; floor 664), Chenaux 1050 m³/s (+41.3%; floor 1006; all 4 sanity checks pass, real — Des Joachims pool drawdown + tributary inflow). Reservoir: **3 falling · 8 steady · 3 rising** (Baskatong +3, Kiamika +4, Poisson Blanc +4 cm rising; Des Joachims −7, Dozois −3, Témiscaming −3 cm falling). ORRPB forecast unchanged (last updated Dec 15, next Dec 22).

---

## Lac Coulonge (the property gauge, Vigilance 1195)

*Source: proxy `river_readings` station 1195 T21 UTC Dec 17 (PRIMARY). ORRPB daily Dec 17: 106.39 m (Vigilance T21 − ORRPB daily Δ = 0 mm; CONFIRMED basis from W50 accuracy pattern).*

| Metric | Value |
|---|---|
| Current level (Vigilance T21 UTC Dec 17) | **106.389 m** |
| 24h delta (T21 Dec 17 106.389 m vs T21 Dec 16 106.360 m — exact 24h match) | **+2.9 cm** |
| Flood state | **etat 0 — fully normal** |
| Distance to pre-alert (107.00 m) | 61.1 cm below |
| Distance to minor flood (107.50 m) | 111.1 cm below |

---

## Bryson operating posture (HQ open-data)

*Source: `dam_releases?site_id=eq.3-46` + `dam_levels?station_id=eq.1-2964/1-2965`. Today: T20 UTC Dec 17. Yesterday: T20 UTC Dec 16.*

| Metric | Today (T20 Dec 17) | Yesterday (T20 Dec 16) | Δ |
|---|---|---|---|
| Total release (m³/s) | **536.09** | 535.99 | +0.10 (+0.0%) |
| Turbined (m³/s) | **294.99** | 294.65 | +0.34 (+0.1%) |
| Spilled (m³/s) | **241.10** | 241.34 | −0.24 (−0.1%) |
| Spill share (%) | **45.0%** | 45.0% | 0 pp |
| Headpond / amont (m) | **105.55** (T20) | 105.56 (T20 Dec 16) | −1 cm |
| Tailwater / aval (m) | **87.49** (T20) | 87.54 (T20 Dec 16) | −5 cm |
| Δh (head differential, m) | **18.06** | 18.02 | +0.04 m |

No change exceeds the 5% threshold. Headpond 105.55 m — 88 cm above 104.67 m band ceiling; Day 203 above operating band. Ongoing elevated spill posture (Day 203). No new anomaly.

---

## Main-stem cascade (HQ centrales, m³/s total release)

*Source: `latest_dam_releases` T19/T20 UTC Dec 17.*

| Site | Total (m³/s) | Spill % |
|---|---|---|
| Première-Chute (3-33) | **277.97** | 0% |
| Quinze (3-31) | **279.98** | 0.4% (1.13 m³/s, trace) |
| Îles (3-32) | **285.30** | 0% |
| Rapide-2 (3-29) | **158.02** | 0% |
| Rapide-7 (3-28) | **156.02** | 0% |
| Bryson (3-46) | **536.09** | **45.0%** (241.10 m³/s; unchanged) |
| Paugan — Gatineau R. (3-65) | **298.30** | 0% |
| Rapides-Farmers — Gatineau mouth (3-67) | **368.35** | 0% |
| **Carillon — basin terminal (3-60)** | **2363.42** | **0%** (was 6.6% / 175.97 m³/s yesterday — SPILL REVERSION) |

---

## Upper basin watch (Témiscaming + mid-valley)

*Sources: `orrpb_river_flows` (temiscaming); `reservoir_readings` (timiskaming PSPC cross-check); `orrpb_river_levels` (mattawa, pembroke). All cluster proxy HTTP 200 ✓.*

| Metric | Today / Latest | 7 d ago (Dec 10) | Δ | Milestone / Note |
|---|---|---|---|---|
| Témiscaming Dec 17 — PSPC prov | **506 m³/s** | 445 (Dec 10 final) | +61 (7-day, prov) | Prov T00; +3 m³/s vs Dec 16 final 503 (+0.6%; well below sanity-check thresholds) |
| Témiscaming Dec 17 — PSPC cross-check | **506 m³/s** | — | — | Matches `orrpb_river_flows` exactly; lake level 178.76 m (PSPC, −3 cm). No discrepancy. |
| Témiscaming Dec 16 — FINALIZED | **503 m³/s** | — | — | **D10 above-400 CONFIRMED.** Prov 531 (yesterday's brief) → final 503 (−28 m³/s; within 50 m³/s band ✓; floor (21/24)×531 = 464.6; 503 > 464.6 ✓). |
| Quinze release → into lake (m³/s) | **279.98** (T19) | — | — | Steady; trace spill 1.13 m³/s (0.4%) |
| Barrière 3-24 / Cabonga 3-62 (m³/s) | **82.19** / 6.41 | 0 / ~6 | No change from Dec 16 | Barrière stable since opening Dec 15; no new state change. |
| Mattawa level (m) | **152.35** (Dec 17, T00 prov) | 152.50 (Dec 10) | −15 cm (7-day, prov) | Dec 16 final 152.47 m (prov 152.46 → final 152.47, CONFIRMED ✓). Dec 17 prov −12 cm vs Dec 16 final — **hold as T00 artifact** (documented false-drop pattern at T00; direction unclear). |
| Pembroke level (m) | **111.31** (Dec 17, prov) | 111.22 (Dec 10) | +9 cm (7-day, prov) | Dec 16 final 111.34; Dec 17 prov −3 cm vs Dec 16 final. Slow decline. No flood threshold data. |

**Dec 16 retro-checks (mandatory):**

| Metric | Dec 16 figure (yesterday's brief) | Dec 16 final (DB) | Δ | Floor (h=21) | Verdict |
|---|---|---|---|---|---|
| Témiscaming PSPC | prov 531 m³/s (D10) | **503 m³/s** | −28 m³/s | (21/24)×531 = 464.6; 503 > 464.6 ✓ | **CONFIRMED ✓** (within 50 m³/s band; D10 above-400 confirmed) |
| Mattawa Dec 16 | prov 152.46 m | **152.47 m** | +1 cm | — | **CONFIRMED ✓** (within ±5 cm) |
| Pembroke Dec 16 | prov 111.32 m | **111.34 m** | +2 cm | — | **CONFIRMED ✓** (within ±5 cm) |

No corrections to yesterday's brief.

**Mid-valley ORRPB daily (downstream of property — Dec 17 prov, h≈23h elapsed):**

| Station | Dec 16 final | Dec 17 prov | Δ | Feasibility floor (h=23) | Verdict |
|---|---|---|---|---|---|
| Des Joachims | 653 | **771** | +118 m³/s (+18.1%) | 739 m³/s; final ≥739 | Floor passes; below 25% threshold; real increase |
| Otto Holden | 557 | **693** | +136 m³/s (+24.4%) | 664 m³/s; final ≥664 | Floor passes; below 25% and 150 m³/s; real |
| Chenaux | 743 | **1050** | +307 m³/s (+41.3%) | 1006 m³/s; final ≥1006 | Floor passes; above both thresholds — 4-check required: (1) feasibility ✓; (2) mass balance — Des Joachims pool −7 cm (drawdown) + Petawawa 30 m³/s (WSC 02KB001 T21) + storage dispatch ✓; (3) Des Joachims reservoir falling (level/pool consistent ✓); (4) downstream response: Chats Falls 1230 m³/s (↑ from 1044; ✓). **All 4 checks pass — real operational increase.** |
| Chats Falls | 1044 | **1230** | +186 m³/s (+17.8%) | 1178 m³/s | Floor passes; below 25%; real |
| Britannia | 1177 | **1190** | +13 m³/s (+1.1%) | — | No check needed |
| Carillon ORRPB | 2633 | **2280** | −353 m³/s (−13.4%) | 2185 m³/s | Magnitude >150 m³/s; note: HQ real-time T19 = 2363 m³/s (consistent with ORRPB daily being a partial-day running mean spanning transition from high→low output); operational posture change confirmed by HQ real-time (spill ended). |

**Above-400 streak (D1–D11):**

| Day | Date | Flow (m³/s) | Status |
|---|---|---|---|
| Last sub-400: Dec 6 | — | 375 final | W50 anchor |
| D1 | Dec 7 | 407 (DB final) | Confirmed |
| D2 | Dec 8 | 419 (DB final) | Confirmed |
| D3 | Dec 9 | 419 (DB final) | Confirmed |
| D4 | Dec 10 | 445 (DB final) | Confirmed |
| D5 | Dec 11 | 455 (DB final) | Confirmed |
| D6 | Dec 12 | 449 (DB final) | Confirmed |
| D7 | Dec 13 | 440 (DB final) | Confirmed (W50 close) |
| D8 | Dec 14 | 497 (DB current) | Confirmed |
| D9 | Dec 15 | 496 (DB final) | Confirmed |
| D10 | Dec 16 | **503 (DB final; prov 531 → 503; CONFIRMED ✓)** | Confirmed |
| D11 prov | Dec 17 | 506 (PSPC T00, prov) | Provisional — below sanity-check thresholds |

**Reservoir balance (Dec 16 T00 → Dec 17 T00):**

| Reservoir | Dec 16 (T00) | Dec 17 (T00) | Δ | Status |
|---|---|---|---|---|
| Baskatong | 219.10 m | **219.13 m** | +3 cm | Rising |
| Dozois | 341.80 m | **341.77 m** | −3 cm | Falling |
| Rapide-7 | 308.92 m | **308.93 m** | +1 cm | Steady |
| Quinze | 263.05 m | **263.05 m** | 0 cm | Steady |
| Kipawa | 268.87 m | **268.88 m** | +1 cm | Steady |
| Témiscaming (Haileybury) | 178.74 m | **178.75 m** | +1 cm | Steady |
| Témiscaming (PSPC) | 178.79 m | **178.76 m** | −3 cm | Falling |
| Des Joachims | 152.17 m | **152.10 m** | −7 cm | Falling |
| Cabonga | 359.75 m | **359.73 m** | −2 cm | Steady |
| Mitchinamecus | 379.17 m | **379.17 m** | 0 cm | Steady |
| Kiamika | 266.63 m | **266.67 m** | +4 cm | Rising |
| Lady Evelyn | 288.72 m | **288.71 m** | −1 cm | Steady |
| Bark Lake | 313.04 m | **313.03 m** | −1 cm | Steady |
| Poisson Blanc | 201.30 m | **201.34 m** | +4 cm | Rising |

**Balance: 3 falling · 8 steady · 3 rising** (Baskatong +3, Kiamika +4, Poisson Blanc +4 cm rising; Des Joachims −7, Dozois −3, Témiscaming PSPC −3 cm falling). No reservoir rising >10 cm/day. Des Joachims falling consistent with elevated operational dispatch (Chenaux increase). No active retention signal.

**Milestone bookkeeping (W50 rollup Dec 13 anchor + DB-verified Dec 14–16 + Dec 17 prov):**

| Milestone | W50 anchor (Dec 13) | Dec 14 | Dec 15 | Dec 16 | **Dec 17** |
|---|---|---|---|---|---|
| Days since May 2 peak (2,741 m³/s) | 225 | 226 | 227 | 228 | **229** |
| Bryson amont above band (104.67 m) | 199 | 200 | 201 | 202 | **203** |
| §15.3.5.1 trigger INACTIVE | 202 | 203 | 204 | 205 | **206** |
| Above-400 streak | D7 (confirmed) | D8 (497 DB) | D9 (496) | D10 (503 final, confirmed) | **D11 prov (506)** |

---

## Carillon §15.3.5.1 directive check

*Source: `dam_levels?station_id=eq.1-3675` and `eq.1-2968` — cluster proxy HTTP 200 ✓, T20 UTC Dec 17.*

| Metric | Value | Threshold | Status |
|---|---|---|---|
| Hull dock (Gatineau, 1-3675) | **41.71 m** | 42.61 m servitude | **BELOW — trigger INACTIVE Day 206** (90 cm below trigger; +1 cm from yesterday 41.70 m) |
| Carillon amont (1-2968) | **41.12 m** | 40.08 m spring-flood ceiling (when Hull > 42.61) | Ceiling NOT in effect — trigger inactive |

§15.3.5.1 continuously inactive. Day 206 without the trigger active. Hull dock rising very slowly (+1 cm today). Carillon amont −1 cm.

---

## Reservoir storage (latest_reservoir_readings)

*Source: cluster proxy `reservoir_readings` HTTP 200 ✓ — T00 UTC Dec 17.*

| Reservoir | Dec 16 (T00) | Dec 17 (T00) | Δ | Note |
|---|---|---|---|---|
| Baskatong | 219.10 m | **219.13 m** | +3 cm | Rising — residual rainfall drainage |
| Témiscaming (PSPC) | 178.79 m | **178.76 m** | −3 cm | Steady-to-falling — outflow (506 m³/s) matching inflow from Quinze (280 m³/s) + unregulated sources |
| Dozois | 341.80 m | **341.77 m** | −3 cm | Falling — ongoing operator drawdown |
| Bark Lake | 313.04 m | **313.03 m** | −1 cm | Steady |

No reservoir rising >10 cm/day. No active retention posture.

---

## ORRPB forecast (today vs yesterday)

*Source: `ottawariver.ca/conditions/?display=forecast` — HTTP 200 128649b ✓. Last Update: 2026-12-15 3:43 PM EST (2026-12-15T20:43:00Z). Next Update: 2026-12-22 4:00 PM EST (2026-12-22T21:00:00Z). Cadence: weekly.*

**Unchanged from Dec 15 brief** — forecast text identical:

> *"Flows and water levels along the main stem of the Ottawa River are close to seasonal values for this time of year. With rainfall received recently across the basin, flows and levels increased gradually along the main stem and are expected to continue increasing over the coming days before stabilizing for the rest of the week."*

---

## Anomaly flags

1. **Carillon SPILL REVERSION: 6.6% → 0%.** Yesterday's brief flagged the onset of spill at Carillon (175.97 m³/s, 6.6%). Today T19 HQ real-time: 2363.42 m³/s, all turbined (0% spill). Total release −310 m³/s (−11.6%) vs T19 Dec 16. ORRPB Dec 17 daily prov: 2280 m³/s (vs Dec 16: 2633 m³/s; ORRPB daily reflects the transition from higher-output early Dec 17 to lower output now). One-day spill event closed. Hull dock still 90 cm below trigger; §15.3.5.1 ceiling not in effect throughout. Anomaly per protocol: cascade site transitioning from non-trivial spill (6.6%) back to 0%.

2. **Carillon ORRPB daily Dec 17 prov: −353 m³/s (−13.4%, magnitude >150 m³/s).** Not headlined as a surge — this is a DECREASE in total release, confirmed by HQ real-time posture reversion. Note placed here per protocol; operational posture reversion is confirmed, not an artifact.

None warranting ⚠⚠ or stronger.

---

## Notes

- **Day 229** since the May 2 freshet peak (2,741 m³/s).
- **§15.3.5.1 trigger INACTIVE Day 206; Bryson amont above band Day 203.**
- **Dec 16 Témiscaming CONFIRMED:** prov 531 → final 503 m³/s. D10 above-400 confirmed ✓.
- **Dec 17 Mattawa prov 152.35 m:** apparent −12 cm vs Dec 16 final 152.47 m. This is in the documented T00 artifact range (−12 to −16 cm false-drop pattern seen throughout W41–W50). Holding as provisional; direction flagged unclear. Prior-day Dec 16 final 152.47 m was confirmed from Dec 16 prov 152.46 m (+1 cm, within band).
- **Chenaux 1050 m³/s (+41.3%):** 4-check protocol completed. (1) Feasibility: h=23, floor=1006 m³/s, final will be ≥1006 ✓; (2) Mass balance: Des Joachims pool drawdown (−7 cm) accounts for reservoir storage release + tributary inflow (Petawawa 30 m³/s WSC T21) ✓; (3) Level/pool: Des Joachims pool falling consistent with high outflow ✓; (4) Downstream: Chats Falls 1230 m³/s (up from 1044) ✓. All 4 pass. Real operational dispatch, not artifact. Downstream of property; no property-reach implication.
- **Carillon Dec 16 spill (yesterday):** Was flagged as anomaly. Lasted one day (T16–T23 approximately Dec 16). Today all-turbine at 2363 m³/s. Brief but real spill event.
- **V3 posterior CSV stale (193 days at Dec 17).** `freshet-forecast.json` regenerated (exit 0); thresholds unchanged at Jun 7 anchor.
- **Lac Coulonge continuing slow rise:** 106.062 m (Dec 7) → 106.389 m (Dec 17) = +32.7 cm over 10 days. Pace: ~3 cm/day. Well within normal off-season range; etat 0 throughout.
- **Pipeline:** Dec 17 is episode 21. W50 rollup used as canonical baseline for streaks. W51 (Dec 14–20) will generate on Dec 21.

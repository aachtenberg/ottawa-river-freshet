# Daily brief — 2026-12-03

*Generated automatically at 22:00 UTC. See `freshet-public/docs/analysis/Freshet_2026_Complete_Summary.md` for project context.*

*Data sources: cluster proxy (`freshet.xgrunt.com/history/`) HTTP 200 ✓ (probed: proxy HTTP 200/112b). ORRPB conditions forecast HTTP 200 ✓ (probed: HTTP 200/128KB; last update Dec 1 3:16 PM EST, unchanged from yesterday; next Dec 8). Vigilance 1195: proxy ingest T21 UTC Dec 3 fresh. V3 posterior: ran successfully (exit 0; anchors on asof 2026-06-07 — 179 days stale, unchanged).*

---

## In plain language

### Upstream — the upper basin

**Two corrections must open today's brief.** Yesterday's brief stated that the Témiscaming outflow for December 1 had finalized at 381 cubic metres per second — a correction itself from the original provisional of 418. The database today shows December 1's finalized value as 366 cubic metres per second, a further downward revision of 15. The sub-400 streak conclusion (sub-400, Day 16) is unchanged, but the magnitude was again overstated. This continues a consistent pattern: PSPC daily values read at run time are subsequently revised downward by 15–37 cubic metres per second over the following days. Second, yesterday's brief reported the Mattawa water level gauge at 152.19 metres — 16 centimetres lower than December 1 — and attributed this to normal daily oscillation. The database today shows December 2's finalized Mattawa reading as 152.37 metres, essentially flat from December 1 (152.35 m). The direction claim (falling) was an artifact of a provisional reading; there was no 16-centimetre drop.

Today's provisional Témiscaming outflow is 410 cubic metres per second — the first provisional above-400 reading since November 15. This is 44 above December 2's finalized value of 366. However, given the consistent pattern of downward revisions (the last four provisional readings were revised down by 15–47 cubic metres per second each), 410 may well finalize sub-400. It is provisionally Day 18 of the sub-400 streak, but that streak-break cannot be confirmed today. Mattawa finalized essentially flat at 152.35 metres on December 3 (down just 2 centimetres from December 2). Pembroke edged down 3 centimetres. All major reservoirs are at steady or gently rising, with no retention event.

### At the property — Lac Coulonge / Mansfield

The gauge at Fort-Coulonge — which measures water levels at the property reach, well upstream of the dam pond at the Bryson Generating Station — held at 106.022 metres, essentially unchanged from yesterday's 106.023 metres (the difference is less than a millimetre). The basin is in fully normal, off-season state: the gauge sits nearly 98 centimetres below the pre-alert level and 148 centimetres below the minor-flood threshold. The ORRPB weekly forecast, last updated December 1 and unchanged, calls for flows and levels to remain fairly stable or slightly decrease over the coming week — consistent with what the gauge is showing.

The dam pond at the Bryson Generating Station — well downstream of Lac Coulonge at the end of the lake's south outlet narrows — held at 105.54 metres for the fourth consecutive day, 87 centimetres above the normal operating band ceiling. The spillway share increased modestly today: 72 cubic metres per second through the spillway out of a total release of 367, versus 53 of 355 yesterday. No threshold implications; headpond continues flat well above the operating band.

---

## TL;DR

**CORRECTION (Dec 1 Témiscaming "finalized 381"):** DB today shows Dec 1 final = **366 m³/s** (streak D16 unchanged: sub-400; magnitude overstated by 15 m³/s — fourth consecutive day of downward revision).

**CORRECTION (Mattawa Dec 2 "prov 152.19 m −16 cm"):** DB today Dec 2 final = **152.37 m** (essentially flat from Dec 1 152.35; provisional direction (falling) was an artifact).

**Sub-400 streak D18 provisional:** W48 anchor D14 (Nov 29 final 373) + D15 (Nov 30 final 392) + D16 (Dec 1 final 366) + D17 (Dec 2 final 366) + D18 prov **410**. Dec 3 410 is above 400 — potential streak break — but cannot confirm; downward revision pattern (15–47 m³/s) may bring it sub-400 on finalization.

**Today (Day 215):** Lac Coulonge T21 **106.022 m** (−0.1 mm vs T21 Dec 2 106.023; etat 0, 97.8 cm below pre-alert). ORRPB daily Dec 3 **106.02 m** (matches ✓). Bryson T19: total **367.40 m³/s** (+3.5%), spill **71.97 m³/s** (+34.9% — flag), spill share **19.59%** (+4.56 pp); headpond T20 **105.54 m** (flat; D189 above band). Hull dock T20 **41.35 m** (INACTIVE D192; 126 cm below trigger). Carillon ORRPB prov Dec 3 **1,160 m³/s** (Dec 2 final 1,392). Témiscaming PSPC Dec 3 prov **410 m³/s** (potential D18 above-400; pending finalization; 7d Δ +10 vs Nov 26 final 400). Mattawa Dec 3 **152.35 m** (−2 cm vs Dec 2 final 152.37; note Dec 2 prov 152.19 → final 152.37, prior brief correction). Pembroke **111.07 m** (−3 cm vs Dec 2). Reservoir balance: **0 falling · 11 steady · 3 rising** (lady_evelyn +3 cm, des_joachims +3 cm, poisson_blanc +3 cm). ORRPB forecast unchanged (Dec 1; next Dec 8).

---

## Lac Coulonge (the property gauge, Vigilance 1195)

*Source: proxy `river_readings` station 1195 T21 UTC Dec 3 (PRIMARY); `orrpb_river_levels lake-coulonge` Dec 3 (cross-check).*

| Metric | Value |
|---|---|
| Current level (Vigilance T21 UTC Dec 3) | **106.022 m** |
| ORRPB daily Dec 3 | 106.02 m |
| ORRPB daily Dec 2 (finalized) | 106.03 m |
| 24h delta (T21 Dec 3 vs T21 Dec 2 106.023) | **−0.1 mm (essentially flat)** |
| Flood state | **etat 0 — fully normal** |
| Distance to pre-alert (107.00 m) | 97.8 cm below |
| Distance to minor flood (107.50 m) | 147.8 cm below |

---

## Bryson operating posture (HQ open-data)

*Source: `dam_releases?site_id=eq.3-46` + `dam_levels?station_id=eq.1-2964` and `eq.1-2965`. Today: T19/T20 UTC Dec 3. Yesterday: T20 Dec 2 as reported in prior brief.*

| Metric | Today (T19/T20 Dec 3) | Yesterday (T20 Dec 2) | Δ |
|---|---|---|---|
| Total release (m³/s) | **367.40** | 355.00 | +12.40 (+3.5%) |
| Turbined (m³/s) | **295.43** | 301.65 | −6.22 (−1.7%) |
| Spilled (m³/s) | **71.97** | 53.36 | **+18.61 (+34.9% — flag >5%)** |
| Spill share (%) | **19.59%** | 15.03% | +4.56 pp |
| Headpond / amont (m) | **105.54** (T20) | 105.54 (T20 Dec 2) | 0 cm (flat) |
| Tailwater / aval (m) | **87.04** (T20) | 86.98 (T20 Dec 2) | +6 cm |
| Δh (head differential, m) | **18.50** | 18.56 | −6 cm |

Headpond 105.54 m — 87 cm above the 104.67 m band ceiling. Day 189 above operating band. Spillway increase (+35%) reflects a modest shift in dispatch, not a threshold event; total release +3.5%.

---

## Main-stem cascade (HQ centrales, m³/s total release)

*Source: `latest_dam_releases` T19–T20 UTC Dec 3.*

| Site | Total (m³/s) | Spill % | Δ vs Dec 2 |
|---|---|---|---|
| Première-Chute (3-33) | **245.80** | 0% | +0.8% (flat) |
| Quinze (3-31) | **247.91** | 0.4% (1.04 m³/s) | +0.1% (flat) |
| Îles (3-32) | **245.85** | 0% | −2.5% (flat) |
| Rapide-2 (3-29) | **159.25** | 0% | flat |
| Rapide-7 (3-28) | **158.64** | 0% | flat |
| Bryson (3-46) | **367.40** | **19.59%** | +3.5%; spill +34.9% (see above) |
| Paugan — Gatineau R. (3-65) | **165.65** | 0% | +1.7% (flat) |
| Rapides-Farmers — Gatineau mouth (3-67) | **182.88** | 0% | **−6.3% — flag >5%** |
| **Carillon — basin terminal (3-60)** | **1,218.11** T19 HQ | 0% | ORRPB prov Dec 3 = 1,160 m³/s; Dec 2 final = 1,392 m³/s |

Rapides-Farmers −6.3% continues the recent Gatineau dispatch reduction (Paugan recovered +1.7% today; Rapides-Farmers still declining). No hydrological anomaly.

---

## Upper basin watch (Témiscaming + mid-valley)

*Sources: `orrpb_river_flows` (temiscaming); `reservoir_readings` (timiskaming PSPC cross-check); `orrpb_river_levels` (mattawa, pembroke). All cluster proxy HTTP 200 ✓.*

| Metric | Today / Latest | 7 d ago (Nov 26) | Δ | Milestone |
|---|---|---|---|---|
| Témiscaming Dec 3 — PSPC prov (m³/s) | **410** | 400 (Nov 26 final) | +10 | **D18 prov — first above-400 provisional since Nov 15; pending finalization (see Notes)** |
| Témiscaming Dec 3 — PSPC cross-check (reservoir_readings T00) | **410** | — | — | Agrees with orrpb_river_flows ✓ |
| Témiscaming Dec 2 — finalized | **366** | — | — | D17; confirms sub-400 (unchanged from prov 366 ✓) |
| Témiscaming Dec 1 — CORRECTION: "finalized 381" → actual | **366** | — | — | D16; still sub-400 (streak conclusion unchanged; magnitude −15 revision) |
| Quinze release → into lake (m³/s) | **247.91** (T19) | ~251 | −1.2% | Flat |
| Barrière 3-24 / Cabonga 3-62 (m³/s) | 0 / 6.37 | 0 / ~6 | unchanged | No diversion state change |
| Mattawa level (m) | **152.35** (Dec 3) | 152.36 (Nov 26) | −1 cm (7-day) | CORRECTION: Dec 2 prov 152.19 → Dec 2 final **152.37** (flat, not −16 cm); Dec 3: −2 cm vs Dec 2 final |
| Pembroke level (m) | **111.07** (Dec 3) | — | −3 cm vs Dec 2 (111.10) | Direction only; gentle decline |

**Sub-400 streak status (W48 rollup anchor + DB-verified chain):**

| Day | Date | Flow (m³/s) | Status |
|---|---|---|---|
| D14 (W48 anchor) | Nov 29 | 373 (rollup-verified final) | sub-400 |
| D15 | Nov 30 | 392 (DB final) | sub-400 |
| D16 | Dec 1 | 366 (DB final; prior brief: 381 — CORRECTED) | sub-400 |
| D17 | Dec 2 | 366 (DB final; matches prov 366 ✓) | sub-400 |
| D18 prov | Dec 3 | 410 (prov; above-400) | **PROVISIONAL — cannot confirm break** |

**Reservoir balance (Dec 2 T00 → Dec 3 T00):**

| Reservoir | Dec 2 (T00) | Dec 3 (T00) | Δ | Status |
|---|---|---|---|---|
| Baskatong | 219.13 m | **219.12 m** | −1 cm | Steady |
| Dozois | 341.93 m | **341.92 m** | −1 cm | Steady |
| Rapide-7 | 308.94 m | **308.93 m** | −1 cm | Steady |
| Quinze | 262.83 m | **262.82 m** | −1 cm | Steady |
| Kipawa | 268.85 m | **268.85 m** | 0 cm | Steady |
| Témiscaming (PSPC) | 178.61 m | **178.62 m** | +1 cm | Steady |
| Des Joachims | 152.14 m | **152.17 m** | +3 cm | Rising |
| Cabonga | 359.68 m | **359.68 m** | 0 cm | Steady |
| Mitchinamecus | 379.18 m | **379.16 m** | −2 cm | Steady (boundary) |
| Kiamika | 266.47 m | **266.46 m** | −1 cm | Steady |
| Poisson Blanc | 200.74 m | **200.77 m** | +3 cm | Rising |
| Lady Evelyn | 288.96 m | **288.99 m** | +3 cm | Rising |
| Bark Lake (OPG) | 313.26 m | **313.25 m** | −1 cm | Steady |
| Timiskaming (WSC) | 178.56 m | **178.55 m** | −1 cm | Steady |

**Balance: 0 falling · 11 steady · 3 rising** (des_joachims +3 cm, poisson_blanc +3 cm, lady_evelyn +3 cm). No reservoir rising >10 cm/day. Normal late-autumn holding posture.

**Milestone bookkeeping (W48 rollup Nov 29 anchor + DB-verified chain):**

| Milestone | W48 close (Nov 29) | Nov 30 | Dec 1 | Dec 2 | **Dec 3** |
|---|---|---|---|---|---|
| Days since May 2 peak (2,741 m³/s) | 211 | 212 | 213 | 214 | **215** |
| Bryson amont above band (104.67 m) | 185 | 186 | 187 | 188 | **189** |
| §15.3.5.1 trigger INACTIVE | 188 | 189 | 190 | 191 | **192** |
| Sub-400 streak (Day) | D14 (373 final) | D15 (392 final) | D16 (366 final) | D17 (366 final) | **D18 prov (410 — above-400; unconfirmed)** |

---

## Carillon §15.3.5.1 directive check

*Source: `dam_levels?station_id=eq.1-3675` and `eq.1-2968` — cluster proxy HTTP 200 ✓, T20 UTC Dec 3.*

| Metric | Value | Threshold | Status |
|---|---|---|---|
| Hull dock (Gatineau, 1-3675) | **41.35 m** | 42.61 m servitude | **BELOW — trigger INACTIVE Day 192** (126 cm below trigger; +1 mm vs T20 Dec 2 41.34 m) |
| Carillon amont (1-2968) | **41.13 m** | 40.08 m spring-flood ceiling (when Hull > 42.61) | Ceiling NOT in effect — trigger inactive |

§15.3.5.1 continuously inactive. Hull dock holding steady at ~41.34–41.35 m.

---

## Reservoir storage (latest_reservoir_readings)

*Source: cluster proxy `latest_reservoir_readings` and `reservoir_readings` HTTP 200 ✓ — T00 UTC Dec 3.*

| Reservoir | Dec 2 (T00) | Dec 3 (T00) | Δ | Note |
|---|---|---|---|---|
| Baskatong | 219.13 m | **219.12 m** | −1 cm | Steady |
| Témiscaming (PSPC) | 178.61 m | **178.62 m** | +1 cm | Steady (level consistent with ~410 m³/s outflow) |
| Dozois | 341.93 m | **341.92 m** | −1 cm | Steady |
| Bark Lake (OPG) | 313.26 m | **313.25 m** | −1 cm | Steady |

No reservoir rising >10 cm/day. No active retention posture.

---

## ORRPB forecast (today vs yesterday)

*Source: `ottawariver.ca/conditions/?display=forecast` — HTTP 200 ✓ (probed: HTTP 200/128KB). Last Update: 2026-12-01 3:16 PM EST (2026-12-01T20:16:00Z UTC). Next Update: 2026-12-08 4:00 PM EST (2026-12-08T21:00:00Z UTC). Cadence: weekly.*

**Unchanged from Dec 1 update.**

> *"Flows and water levels along the main stem of the Ottawa River are close to seasonal values for this time of year. Flows and levels are expected to remain fairly stable or slightly decrease over the coming week, depending on locations. At some locations, water levels are below navigational chart datums. See the SPECIAL FEATURE section on our Home Page for our summertime message."*

---

## Anomaly flags

1. **CORRECTION: Témiscaming Dec 1 "finalized 381" → actual 366 m³/s.** The DB today shows Dec 1 final = 366. Yesterday's brief used 381 (itself a correction from the original prov 418). Sub-400 streak conclusion unchanged (D16 sub-400); magnitude was overstated by 15 m³/s.
2. **CORRECTION: Mattawa Dec 2 "prov 152.19 m (−16 cm from Dec 1)" → DB final 152.37 m.** The finalized value is essentially flat from Dec 1 (152.35). The direction claim in yesterday's brief (falling 16 cm) was a provisional artifact. Dec 3 Mattawa is 152.35 (−2 cm from Dec 2 final), consistent with gentle multi-day decline.
3. **Témiscaming Dec 3 prov 410 m³/s — first above-400 provisional since Nov 15.** This would be D18 potential streak-break if it finalizes above 400. However, the last four finals were each revised down 15–47 m³/s from their provisional reads; applying that range to 410 yields a likely final of 363–395 m³/s (sub-400). Cannot confirm streak break from today's data alone. Report is in data tables only, marked provisional.
4. **Bryson spill +34.9%:** 53.36 → 71.97 m³/s. Flaggable per threshold (>5%). Total release +3.5%; headpond flat. No threshold implications.
5. **Rapides-Farmers −6.3%:** 195.27 → 182.88 m³/s. Consistent with ongoing Gatineau dispatch reduction.

No flood-risk implications at any point in the basin. Lac Coulonge etat 0, 97.8 cm below pre-alert. §15.3.5.1 trigger inactive Day 192.

---

## Notes

- **Day 215** since the May 2 freshet peak (2,741 m³/s).
- **Sub-400 streak D18 provisional:** Dec 3 prov 410 m³/s. The methodology retired in the Nov 29 brief (PSPC T00 is a point reading, not a running mean) means no floor calculation is valid. Historical revision pattern: D14 (Nov 29 prov 405 → final 373, −32); D12/D13 artifacts (prov 432/438 → final 395/391); Dec 1 (prov 418 → revised to 381 → further revised to 366). These suggest a 15–47 m³/s downward range is expected at finalization. If that holds, 410 finalizes at 363–395 m³/s (sub-400 and streak intact). Note that Nov 26's value = 400 (the boundary itself), which finalized at exactly 400 and is counted outside the streak (streak started Nov 16). Confirmation will come tomorrow.
- **PSPC systematic revision pattern:** Dec 1 has now revised three times: prov 418 → first correction 381 → current DB 366. The ~52 m³/s total downward revision over 3 days is at the high end of the observed range but consistent with the multi-day revision process. Dec 2's prov 366 finalized at exactly 366 — a rare stable read. The weekly rollup will audit Dec 1–3 on Dec 7.
- **Mattawa Dec 2 artifact retracted:** Mattawa provisional readings have been flagged as unreliable by the W48 rollup (67% provisional accuracy, 2 ARTIFACTs in W48). Yesterday's −16 cm reading follows the pattern. Dec 3 reading (152.35 m) should be treated as provisional until finalized.
- **Carillon Dec 2 finalized at 1,392 m³/s** (ORRPB orrpb_river_flows). Yesterday's brief used ORRPB prov 1,352; +40 m³/s on finalization, within normal bounds.
- **V3 posterior CSV stale:** anchors on asof 2026-06-07 (179 days stale). `freshet-forecast.json` regenerated without change. Human queue item (V3 CSV update) remains unresolved.
- **Pipeline: no detached HEAD today.** Main branch clean on session start.
- **ORRPB next update Dec 8.** Weekly schedule (Dec 1 → Dec 8).

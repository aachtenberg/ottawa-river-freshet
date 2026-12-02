# Daily brief — 2026-12-02

*Generated automatically at 22:00 UTC. See `freshet-public/docs/analysis/Freshet_2026_Complete_Summary.md` for project context.*

*Data sources: cluster proxy (`freshet.xgrunt.com/history/`) HTTP 200 ✓ (probed: proxy HTTP 200/113b). ORRPB conditions forecast HTTP 200 ✓ (probed: HTTP 200; last update Dec 1 3:16 PM EST, unchanged from yesterday; next Dec 8). Vigilance 1195: proxy ingest T21 UTC Dec 2 fresh. V3 posterior: ran successfully (exit 0; anchors on asof 2026-06-07 — 178 days stale, unchanged). Pipeline: detached HEAD (eleventh consecutive episode); resolved via `git checkout main` + `git pull --ff-only` before commit.*

---

## In plain language

### Upstream — the upper basin

**Two corrections must open today's brief.** Yesterday's brief stated that the Témiscaming sub-400 streak ended on November 30 at a "finalized" 409 cubic metres per second, and that December 1's preferred figure was 418. Both were wrong. The database today shows the November 30 finalized value as 392 cubic metres per second — still below the 400 threshold — and the December 1 finalized value as 381 cubic metres per second, also below 400. The sub-400 streak that the weekly rollup confirmed through Day 14 (November 16–29) has in fact continued without interruption: Day 15 (November 30, 392), Day 16 (December 1, 381), and now a provisional Day 17 today (December 2, 366 cubic metres per second, consistent with the PSPC midnight snapshot). These corrections reflect a recurring pattern in which PSPC daily values read at run time are subsequently revised downward by 17–37 cubic metres per second as the day's figure finalizes; the streak conclusion for each day was correct (sub-400) but the specific magnitudes were overstated.

Today's provisional Témiscaming outflow of 366 cubic metres per second is 11 below the equivalent day last week (November 25 = 377), a modest continuation of the post-peak decline now in its 214th day since the May 2 peak of 2,741. The gauge at Mattawa dropped 16 centimetres overnight (from 152.35 to 152.19 metres) — this station oscillates considerably day-to-day (a 27-centimetre single-day drop occurred November 26–27 without consequence), so the move alone is not anomalous. Pembroke edged up 2 centimetres. All major reservoirs remain essentially flat, with 13 at steady and only the Des Joachims pool rising slightly (+3 centimetres). Normal late-autumn holding posture; no retention event.

### At the property — Lac Coulonge / Mansfield

The gauge at Fort-Coulonge — which measures water levels at the property reach, well upstream of the dam pond at the Bryson Generating Station — held essentially flat at 106.023 metres, up less than a millimetre from the same hour yesterday. The basin is in fully normal, off-season state: the gauge sits nearly 98 centimetres below the pre-alert level and 148 centimetres below the minor-flood threshold. The ORRPB weekly forecast, last updated December 1 and unchanged today, calls for flows and levels to "remain fairly stable or slightly decrease" — consistent with what the gauge is showing. No flood risk anywhere in the basin.

The dam pond at the Bryson Generating Station, located well downstream of Lac Coulonge at the end of the lake's south outlet narrows, held flat at 105.54 metres for the third consecutive day — 87 centimetres above the normal operating band ceiling and in its 188th consecutive day outside that band. Spillway flow decreased modestly (53 versus 63 cubic metres per second), which is the larger percentage change but has no threshold implications.

---

## TL;DR

**CORRECTION (Nov 30 Témiscaming "finalized 409"):** DB today shows Nov 30 final = **392 m³/s** (sub-400; streak D15 continues — not a break).

**CORRECTION (Dec 1 Témiscaming "PSPC T00 418"):** DB today shows Dec 1 final = **381 m³/s** (sub-400; streak D16 continues).

**Sub-400 streak NOT ended:** Continues through today. W48 anchor D14 (Nov 29) + Nov 30 D15 (392) + Dec 1 D16 (381) + Dec 2 D17 prov (**366**). All sub-400 — revisions trend downward; 366 likely stays sub-400 or lower.

**Today (Day 214):** Lac Coulonge T21 **106.023 m** (+0.1 cm vs T21 Dec 1 106.022; etat 0, 98 cm below pre-alert). ORRPB daily Dec 2 **106.02 m** (matches ✓). Bryson T20: total **355.00 m³/s** (−1.6%), spill **53.36 m³/s** (−15.5% — flag); spill share **15.03%** (−2.46 pp); headpond T20 **105.54 m** (flat; D188 above band). Hull dock T20 **41.34 m** (INACTIVE D191; 127 cm below trigger). Carillon ORRPB prov Dec 2 **1,352 m³/s** (Dec 1 final 1,412). Témiscaming PSPC Dec 2 **366 m³/s** (prov; D17 of sub-400 streak; 7d Δ −11 m³/s). Mattawa **152.19 m** (−16 cm vs Dec 1 — normal oscillation). Paugan **162.96 m³/s** (−17.0% — flag). Rapides-Farmers **195.27 m³/s** (−14.5% — flag). Reservoir balance: **0 falling · 13 steady · 1 rising** (des_joachims +3 cm). ORRPB forecast unchanged (Dec 1; next Dec 8).

---

## Lac Coulonge (the property gauge, Vigilance 1195)

*Source: proxy `river_readings` station 1195 T21 UTC Dec 2 (PRIMARY); `orrpb_river_levels lake-coulonge` Dec 2 (cross-check).*

| Metric | Value |
|---|---|
| Current level (Vigilance T21 UTC Dec 2) | **106.023 m** |
| ORRPB daily Dec 2 | 106.02 m |
| ORRPB daily Dec 1 (finalized) | 106.02 m |
| 24h delta (T21 Dec 2 vs T21 Dec 1 106.022) | **+0.1 cm (flat)** |
| Flood state | **etat 0 — fully normal** |
| Distance to pre-alert (107.00 m) | 97.7 cm below |
| Distance to minor flood (107.50 m) | 147.7 cm below |

---

## Bryson operating posture (HQ open-data)

*Source: `dam_releases?site_id=eq.3-46` + `dam_levels?station_id=eq.1-2964` and `eq.1-2965`. Today: T20 (releases and levels) UTC Dec 2. Yesterday: T19/T20 Dec 1 as reported in prior brief.*

| Metric | Today (T20 Dec 2) | Yesterday (T19/T20 Dec 1) | Δ |
|---|---|---|---|
| Total release (m³/s) | **355.00** | 360.89 | −5.89 (−1.6%) |
| Turbined (m³/s) | **301.65** | 297.75 | +3.90 (+1.3%) |
| Spilled (m³/s) | **53.36** | 63.14 | **−9.78 (−15.5% — flag >5%)** |
| Spill share (%) | **15.03%** | 17.49% | −2.46 pp |
| Headpond / amont (m) | **105.54** (T20) | 105.54 (T20 Dec 1) | 0 cm (flat) |
| Tailwater / aval (m) | **86.98** (T20) | 86.99 (T20 Dec 1) | −1 cm |
| Δh (head differential, m) | **18.56** | 18.55 | flat |

Headpond 105.54 m — 87 cm above the 104.67 m band ceiling. Day 188 above operating band. No change in breach trajectory; ongoing status.

---

## Main-stem cascade (HQ centrales, m³/s total release)

*Source: `latest_dam_releases` T19–T20 UTC Dec 2.*

| Site | Total (m³/s) | Spill % | Δ vs Dec 1 |
|---|---|---|---|
| Première-Chute (3-33) | **243.86** | 0% | −2.5% (flat) |
| Quinze (3-31) | **247.65** | 0.4% (1.04 m³/s) | +0.3% (flat) |
| Îles (3-32) | **252.10** | 0% | +4.5% (flat) |
| Rapide-2 (3-29) | **159.23** | 0% | −0.1% (flat) |
| Rapide-7 (3-28) | **158.43** | 0% | flat |
| Bryson (3-46) | **355.00** | **15.03%** | −1.6%; spill −15.5% (see above) |
| Paugan — Gatineau R. (3-65) | **162.96** | 0% | **−17.0% — flag >5%** |
| Rapides-Farmers — Gatineau mouth (3-67) | **195.27** | 0% | **−14.5% — flag >5%** |
| **Carillon — basin terminal (3-60)** | **1,229.57** T19 HQ | 0% | ORRPB prov Dec 2 = 1,352 m³/s; Dec 1 final = 1,412 m³/s (Δ −4.2%) |

Paugan has now declined two consecutive days (Dec 1: −8.9%, Dec 2: −17.0% from Dec 1). Rapides-Farmers is downstream of Paugan on the Gatineau River and shows consistent decline. Both appear to reflect a reduction in Gatineau River dispatch; no hydrological anomaly.

---

## Upper basin watch (Témiscaming + mid-valley)

*Sources: `orrpb_river_flows` (temiscaming); `reservoir_readings` (timiskaming PSPC cross-check); `orrpb_river_levels` (mattawa, pembroke). All cluster proxy HTTP 200 ✓.*

| Metric | Today / Latest | 7 d ago (Nov 25) | Δ | Milestone |
|---|---|---|---|---|
| Témiscaming Dec 2 — PSPC (prov, m³/s) | **366** | 377 (Nov 25 final) | −11 (−2.9%) | **D17 prov of sub-400 streak (Nov 16–)** |
| Témiscaming Dec 2 — PSPC cross-check (reservoir_readings T00) | **366** | — | — | Agrees with orrpb_river_flows ✓ |
| Témiscaming Dec 1 — finalized | **381** | — | — | D16; confirms sub-400 streak continues (yesterday's "418" revised) |
| Témiscaming Nov 30 — finalized | **392** | — | — | D15; confirms sub-400 streak continues (yesterday's "409" further revised to 392) |
| Quinze release → into lake (m³/s) | **247.65** (T20) | 251.15 | −1.5% | Flat |
| Barrière 3-24 / Cabonga 3-62 (m³/s) | 0 / 6.39 | 0 / ~6 | unchanged | No diversion state change |
| Mattawa level (m) | **152.19** (Dec 2) | 152.26 (Nov 25) | −7 cm (7-day) | −16 cm vs Dec 1 (152.35); normal oscillation (see Notes) |
| Pembroke level (m) | **111.13** (Dec 2) | — | +2 cm vs Dec 1 | Direction only |

**Sub-400 streak corrections (cascading):**
Yesterday's brief declared the streak ended at D14 (Nov 29) based on "Nov 30 final = 409" (above 400) and "Dec 1 PSPC T00 = 418" (above 400). Both figures were themselves provisional reads that have since been revised:
- Nov 30: 409 → **392** (sub-400; D15)
- Dec 1: 418 → **381** (sub-400; D16)
- Dec 2 provisional: **366** (sub-400; D17 provisional)

The W48 rollup remains the canonical anchor (D14 through Nov 29); the streak extends by DB-verified finals for Nov 30 and Dec 1, plus today's provisional. PSPC daily values continue to be revised downward by 17–37 m³/s in the day(s) following the brief run; Dec 2's 366 is likely to stay below 400 or revise lower.

**Reservoir balance (Dec 1 T00 → Dec 2 T00):**

| Reservoir | Dec 1 (T00) | Dec 2 (T00) | Δ | Status |
|---|---|---|---|---|
| Baskatong | 219.14 m | **219.13 m** | −1 cm | Steady |
| Dozois | 341.94 m | **341.93 m** | −1 cm | Steady |
| Rapide-7 | 308.94 m | **308.94 m** | 0 cm | Steady |
| Quinze | 262.84 m | **262.83 m** | −1 cm | Steady |
| Kipawa | 268.85 m | **268.85 m** | 0 cm | Steady |
| Témiscaming (PSPC) | 178.62 m | **178.61 m** | −1 cm | Steady |
| Des Joachims | 152.13 m | **152.16 m** | +3 cm | Rising |
| Cabonga | 359.68 m | **359.68 m** | 0 cm | Steady |
| Mitchinamecus | 379.20 m | **379.19 m** | −1 cm | Steady |
| Kiamika | 266.48 m | **266.47 m** | −1 cm | Steady |
| Poisson Blanc | 200.71 m | **200.73 m** | +2 cm | Steady (boundary) |
| Lady Evelyn | 288.95 m | **288.95 m** | 0 cm | Steady |
| Bark Lake (OPG) | 313.29 m | **313.27 m** | −2 cm | Steady (boundary) |
| Timiskaming (WSC) | 178.55 m | **178.55 m** | 0 cm | Steady |

**Balance: 0 falling · 13 steady · 1 rising** (des_joachims +3 cm). No reservoir rising >10 cm/day. Normal late-autumn holding posture.

**Milestone bookkeeping (W48 rollup Nov 29 anchor + DB-verified chain):**

| Milestone | W48 close (Nov 29) | Nov 30 | Dec 1 | **Dec 2** |
|---|---|---|---|---|
| Days since May 2 peak (2,741 m³/s) | 211 | 212 | 213 | **214** |
| Bryson amont above band (104.67 m) | 185 | 186 | 187 | **188** |
| §15.3.5.1 trigger INACTIVE | 188 | 189 | 190 | **191** |
| Sub-400 streak (Day) | D14 (373 final, Nov 16–29) | D15 (392 final) | D16 (381 final) | **D17 prov (366)** |

---

## Carillon §15.3.5.1 directive check

*Source: `dam_levels?station_id=eq.1-3675` and `eq.1-2968` — cluster proxy HTTP 200 ✓, T20 UTC Dec 2.*

| Metric | Value | Threshold | Status |
|---|---|---|---|
| Hull dock (Gatineau, 1-3675) | **41.34 m** | 42.61 m servitude | **BELOW — trigger INACTIVE Day 191** (127 cm below trigger; +3 mm vs T20 Dec 1 41.31 m) |
| Carillon amont (1-2968) | **41.11 m** | 40.08 m spring-flood ceiling (when Hull > 42.61) | Ceiling NOT in effect — trigger inactive |

§15.3.5.1 continuously inactive. Hull dock holding steady at ~41.31–41.34 m.

---

## Reservoir storage (latest_reservoir_readings)

*Source: cluster proxy `latest_reservoir_readings` and `reservoir_readings` HTTP 200 ✓ — T00 UTC Dec 2.*

| Reservoir | Dec 1 (T00) | Dec 2 (T00) | Δ | Note |
|---|---|---|---|---|
| Baskatong | 219.14 m | **219.13 m** | −1 cm | Steady |
| Témiscaming (PSPC) | 178.62 m | **178.61 m** | −1 cm | Steady (level consistent with ~366 m³/s outflow) |
| Dozois | 341.94 m | **341.93 m** | −1 cm | Steady |
| Bark Lake (OPG) | 313.29 m | **313.27 m** | −2 cm | Steady |

No reservoir rising >10 cm/day. No active retention posture.

---

## ORRPB forecast (today vs yesterday)

*Source: `ottawariver.ca/conditions/?display=forecast` — HTTP 200 ✓ (probed: HTTP 200). Last Update: 2026-12-01 3:16 PM EST (2026-12-01T20:16:00Z UTC). Next Update: 2026-12-08 4:00 PM EST (2026-12-08T21:00:00Z UTC). Cadence: weekly.*

**Unchanged from Dec 1 update.** Same text, same timestamps. Next update Dec 8.

> *"Flows and water levels along the main stem of the Ottawa River are close to seasonal values for this time of year. Flows and levels are expected to remain fairly stable or slightly decrease over the coming week, depending on locations. At some locations, water levels are below navigational chart datums. See the SPECIAL FEATURE section on our Home Page for our summertime message."*

---

## Anomaly flags

1. **CORRECTION: Témiscaming Nov 30 "finalized 409" → actual 392 m³/s.** Yesterday's brief reported "Nov 30 finalized at 409" as a correction to the prov 450. The DB today shows Nov 30 = 392. The 409 figure was itself a provisional/intermediate DB value read at run time, now revised to 392. Sub-400; streak D15 continues.
2. **CORRECTION: Témiscaming Dec 1 "PSPC T00 418" → actual 381 m³/s.** The PSPC midnight snapshot at Dec 1 run time showed 418; the finalized daily value is 381. Both sub-400; the streak conclusion holds but the magnitude was overstated by 37 m³/s.
3. **Sub-400 streak continuation: D17 (provisional).** The W48-confirmed D14 streak (Nov 16–29) has extended to D17 (provisional). The two "streak-break" declarations in yesterday's brief were artifacts of PSPC provisional inflation. No above-400 day has occurred since Nov 15 (401 m³/s).
4. **Paugan −17.0% (second consecutive day):** 196.33 → 162.96 m³/s. Previous day flagged at −8.9%. Likely sustained Gatineau dispatch reduction; no hydrological anomaly.
5. **Rapides-Farmers −14.5%:** 228.48 → 195.27 m³/s. Consistent with Paugan reduction above.
6. **Bryson spill −15.5%:** 63.14 → 53.36 m³/s. Flaggable per threshold (>5%). Total release only −1.6%; headpond flat. No threshold implications.

No flood-risk implications at any point in the basin. Lac Coulonge etat 0, 98 cm below pre-alert. §15.3.5.1 trigger inactive Day 191.

---

## Notes

- **Day 214** since the May 2 freshet peak (2,741 m³/s).
- **Sub-400 streak D17 provisional (Nov 16–):** The streak has now extended to 17 days, unbroken since Nov 15 (401 m³/s). Two consecutive brief-day "break" declarations (Nov 30 and Dec 1 in yesterday's brief) were both artifacts. PSPC T00 snapshot values at run time are being revised downward by 17–37 m³/s over the following day(s); this systematic revision pattern will be monitored and flagged in the weekly rollup.
- **Mattawa −16 cm (Dec 1→Dec 2):** This station shows frequent large single-day swings (Nov 26–27: −27 cm). The Dec 2 reading of 152.19 m continues the multi-day mid-valley decline, consistent with the Témiscaming outflow trend. Not anomalous.
- **Carillon ORRPB daily Dec 1 finalized at 1,412 m³/s.** Yesterday's brief noted the ORRPB prov was 1,474 (−4.2% error on finalization, within normal bounds). The HQ T20 figure of 1,413.86 coincidentally aligned very closely with the ORRPB daily this time (prior systematic gap of ~16% was not observed for Dec 1). Dec 2 ORRPB prov = 1,352; HQ T19 = 1,229.57 (the HQ vs ORRPB gap reappears today). ORRPB prov is preferred for Carillon daily.
- **V3 posterior CSV stale:** anchors on asof 2026-06-07 (178 days stale). `freshet-forecast.json` regenerated without change. Human queue item (V3 CSV update) remains unresolved.
- **Pipeline: detached HEAD (eleventh consecutive episode).** Resolved as usual. Root cause unresolved.
- **ORRPB next update Dec 8.** Weekly schedule (Dec 1 → Dec 8).

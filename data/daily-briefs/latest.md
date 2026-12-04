# Daily brief — 2026-12-04

*Generated automatically at 22:00 UTC. See `freshet-public/docs/analysis/Freshet_2026_Complete_Summary.md` for project context.*

*Data sources: cluster proxy (`freshet.xgrunt.com/history/`) HTTP 200 ✓. ORRPB conditions forecast HTTP 200 ✓ (last update Dec 1 3:16 PM EST, unchanged; next Dec 8). Vigilance 1195: proxy ingest T21 UTC Dec 4 fresh. V3 posterior: ran successfully (exit 0; anchors on asof 2026-06-07 — 180 days stale, unchanged).*

---

## In plain language

### Upstream — the upper basin

**Two retro-corrections open today's brief.** Yesterday's brief stated that "the DB today shows Dec 1 final = 366 m³/s" — a correction from the original 418 and a previous correction of 381. Today's database shows Dec 1 at 381 m³/s again. Dec 1 has now read 418 → 381 → 366 → 381 across four consecutive briefs. All four values are sub-400, so the streak is unaffected, but the PSPC daily values continue to revise across multiple days in both directions. Second, the Dec 3 provisional of 410 m³/s finalized at 376 m³/s — a 34 m³/s downward revision, within the expected range and consistent with the established revision pattern. Dec 3 is therefore a confirmed Day 18 of the sub-400 streak.

Today's Témiscaming outflow data is contradictory and should be treated with caution. The ORRPB river flow page shows a provisional current-day figure of 217 m³/s — which would be a 42% drop from yesterday's 376, well below any value seen in recent weeks, and historically unusual for this regulated reach. The PSPC cross-check from the ORRPB reservoir conditions page (the T00 snapshot) shows 422 m³/s, which is above 400 and represents a rise from yesterday. These two figures disagree by 205 m³/s — far above the flag threshold — and cannot be reconciled. The 217 fails the sanity check: it is inconsistent with the PSPC T00 value and is implausibly low given the recent stable 350–400 range. Per protocol, the PSPC value (422) is preferred as the cross-check, but even that is a T00 snapshot rather than a finalized daily average. Day 19 of the sub-400 streak cannot be confirmed today; confirmation will come tomorrow when today's value finalizes.

Separately, OPG's mid-valley cascade shows a substantial, coordinated dispatch increase on Dec 4: Des Joachims is at 617 m³/s (+47.6% from yesterday's 418), Otto Holden at 539 (+43.7%), and Chenaux at 725 (+42.7%). These three stations are all OPG-operated and show mutually consistent values — Chenaux's elevated output is exactly what you'd expect if Des Joachims and Otto Holden are running high and that flow is propagating downstream. This is a real operations event, not a data artifact. It represents OPG drawing down mid-valley reservoir storage they accumulated over the past few weeks. This elevated discharge will propagate to Carillon in one to two days. Carillon is already down from 1,392 m³/s two days ago to 1,091 today; expect it to rise modestly in the next day or two as the mid-valley pulse arrives. Mattawa water levels edged up slightly (+2 cm, 152.40 m today), Pembroke edged down slightly (−4 cm, 111.05 m).

### At the property — Lac Coulonge / Mansfield

The gauge at Fort-Coulonge — which measures water levels at the property reach upstream of the Bryson dam pond — read 106.017 metres at 9 PM UTC, down just 5 mm from the same hour yesterday (106.022 m). The basin remains in a fully normal off-season state: the gauge sits nearly 98 centimetres below the pre-alert level and 148 centimetres below the minor-flood threshold. The ORRPB weekly forecast, last updated December 1 and unchanged, calls for flows and levels to remain fairly stable or slightly decrease over the coming week. The gauge is consistent with that forecast.

The dam pond at the Bryson Generating Station — well downstream of Lac Coulonge at the end of the lake's south outlet narrows — held at 105.55 metres for the fifth consecutive day, 88 centimetres above the normal operating band ceiling. Bryson's total release decreased modestly today (-4.5%) with the spillway share falling from 19.6% to 15.5%. Nothing anomalous.

---

## TL;DR

**CORRECTION (Dec 3 prov 410 → final 376 m³/s):** D18 confirmed sub-400 (Δ −34 m³/s; CONFIRMED within 50 m³/s). **CORRECTION (Dec 1 "finalized 366" → DB today 381):** Dec 1 value has cycled 418→381→366→381 across four briefs; all sub-400, streak unaffected.

**D19 (Dec 4) status unknown — Témiscaming data quality issue:** orrpb prov **217 m³/s** (−42%, failed sanity check — inconsistent with PSPC, implausibly low) vs PSPC T00 **422 m³/s** (above 400; preferred cross-check but T00 snapshot only); disagree by 205 m³/s. Cannot confirm streak status today.

**Mid-valley OPG dispatch increase (likely real):** Des Joachims **617** (+47.6%), Otto Holden **539** (+43.7%), Chenaux **725** (+42.7%) — all three OPG stations elevated consistently; downstream response at Carillon/Britannia expected in 1–2 days.

**Today (Day 216):** Lac Coulonge T21 **106.017 m** (−5 mm vs T21 Dec 3 106.022; etat 0, 98.3 cm below pre-alert). ORRPB daily Dec 4 **106.02 m** (matches ✓). Bryson T19: total **350.95 m³/s** (−4.5%), spill **54.28 m³/s** (−24.6% — flag), spill share **15.47%** (−4.12 pp); headpond T20 **105.55 m** (+1 cm; D190 above band). Hull dock T20 **41.35 m** (INACTIVE D193; 126 cm below trigger). Carillon ORRPB Dec 4 **1,091 m³/s** (HQ T19 900.31). Témiscaming PSPC T00 prov **422 m³/s** / orrpb prov **217 m³/s** (data quality — see Notes). Mattawa Dec 4 **152.40 m** (+2 cm vs Dec 3 finalized 152.40 — verify note below). Pembroke **111.05 m** (−4 cm vs Dec 3 111.09). Reservoir balance: **1 falling · 10 steady · 3 rising** (lady_evelyn −10 cm, timiskaming +4 cm, poisson_blanc +4 cm). ORRPB forecast unchanged (Dec 1; next Dec 8).

---

## Lac Coulonge (the property gauge, Vigilance 1195)

*Source: proxy `river_readings` station 1195 T21 UTC Dec 4 (PRIMARY); `orrpb_river_levels lake-coulonge` Dec 4 (cross-check).*

| Metric | Value |
|---|---|
| Current level (Vigilance T21 UTC Dec 4) | **106.017 m** |
| ORRPB daily Dec 4 | 106.02 m |
| ORRPB daily Dec 3 (finalized) | 106.02 m |
| 24h delta (T21 Dec 4 vs T21 Dec 3 106.022 m) | **−5 mm (essentially flat)** |
| Flood state | **etat 0 — fully normal** |
| Distance to pre-alert (107.00 m) | 98.3 cm below |
| Distance to minor flood (107.50 m) | 148.3 cm below |

---

## Bryson operating posture (HQ open-data)

*Source: `dam_releases?site_id=eq.3-46` + `dam_levels?station_id=eq.1-2964` and `eq.1-2965`. Today: T19/T20 UTC Dec 4. Yesterday: T19/T20 Dec 3 as reported in prior brief.*

| Metric | Today (T19/T20 Dec 4) | Yesterday (T19/T20 Dec 3) | Δ |
|---|---|---|---|
| Total release (m³/s) | **350.95** | 367.40 | −16.45 (−4.5%) |
| Turbined (m³/s) | **296.67** | 295.43 | +1.24 (+0.4%) |
| Spilled (m³/s) | **54.28** | 71.97 | **−17.69 (−24.6% — flag >5%)** |
| Spill share (%) | **15.47%** | 19.59% | −4.12 pp |
| Headpond / amont (m) | **105.55** (T20) | 105.54 (T20 Dec 3) | +1 cm (flat) |
| Tailwater / aval (m) | **87.00** (T20) | 87.00 (T20 Dec 3) | 0 cm |
| Δh (head differential, m) | **18.55** | 18.54 | +1 cm |

Headpond 105.55 m — 88 cm above the 104.67 m band ceiling. Day 190 above operating band. Spill decrease reflects a modest dispatch reduction; total release −4.5%. No threshold implications.

---

## Main-stem cascade (HQ centrales, m³/s total release)

*Source: `latest_dam_releases` T19–T20 UTC Dec 4.*

| Site | Total (m³/s) | Spill % | Δ vs Dec 3 |
|---|---|---|---|
| Première-Chute (3-33) | **251.16** | 0% | +2.2% (flat) |
| Quinze (3-31) | **248.13** | 0.4% (1.03 m³/s) | +0.1% (flat) |
| Îles (3-32) | **247.97** | 0% | +0.9% (flat) |
| Rapide-2 (3-29) | **158.98** | 0% | flat |
| Rapide-7 (3-28) | **158.56** | 0% | flat |
| Bryson (3-46) | **350.95** | **15.47%** | −4.5%; spill −24.6% (flag) |
| Paugan — Gatineau R. (3-65) | **175.84** | 0% | **+6.2% — flag >5%** |
| Rapides-Farmers — Gatineau mouth (3-67) | **182.52** | 0% | −0.2% (flat) |
| **Carillon — basin terminal (3-60)** | **900.31** T19 HQ | 0% | ORRPB Dec 4 = 1,091 m³/s; Dec 3 final = 1,232 m³/s |

Paugan (Gatineau) +6.2% — modest Gatineau dispatch increase. No hydrological anomaly.

---

## Upper basin watch (Témiscaming + mid-valley)

*Sources: `orrpb_river_flows` (temiscaming); `reservoir_readings` (timiskaming PSPC cross-check); `orrpb_river_levels` (mattawa, pembroke). All cluster proxy HTTP 200 ✓.*

| Metric | Today / Latest | 7 d ago (Nov 27) | Δ | Milestone / Note |
|---|---|---|---|---|
| Témiscaming Dec 4 — orrpb prov (m³/s) | **217** (provisional — FAILED sanity check; inconsistent with PSPC T00; DO NOT use for streak count) | 385 (Nov 27 final) | −168 | Artifact/corrupted provisional; see Notes |
| Témiscaming Dec 4 — PSPC T00 cross-check (m³/s) | **422** | — | — | Preferred per protocol; disagrees with orrpb by **205 m³/s** (flag >50); above 400; T00 snapshot only |
| Témiscaming Dec 3 — finalized | **376** | — | — | **D18 CONFIRMED sub-400** (prov was 410; −34 m³/s revision, CONFIRMED) |
| Témiscaming Dec 1 — latest revision | **381** | — | — | 4th revision (418→381→366→381); all sub-400; Dec 3 brief "finalized 366" is CORRECTED back to 381 |
| Quinze release → into lake (m³/s) | **248.13** (T19) | ~248 | flat | Flat |
| Barrière 3-24 / Cabonga 3-62 (m³/s) | 0 / 6.37 | 0 / ~6 | unchanged | No diversion state change |
| Mattawa level (m) | **152.40** (Dec 4) | 152.34 (Nov 27) | +6 cm (7-day) | RETRO: Dec 3 prov 152.35 → DB today **152.40** (Δ +5 cm; at ±5 cm CONFIRMED boundary) |
| Pembroke level (m) | **111.05** (Dec 4) | — | −4 cm vs Dec 3 (111.09) | Direction only; gentle decline |

**Sub-400 streak status (W48 rollup anchor + DB-verified chain):**

| Day | Date | Flow (m³/s) | Status |
|---|---|---|---|
| D14 (W48 anchor) | Nov 29 | 373 (rollup-verified) / DB today **389** (further revision) | sub-400 either way |
| D15 | Nov 30 | 392 (DB final) | sub-400 |
| D16 | Dec 1 | **381** (DB today; prior brief: 366 — CORRECTED; 4th revision) | sub-400 |
| D17 | Dec 2 | 366 (DB final, stable) | sub-400 |
| D18 | Dec 3 | **376** (DB final; prov was 410 — CONFIRMED) | **CONFIRMED sub-400** |
| D19 prov | Dec 4 | PSPC T00 422 / orrpb prov 217 (data quality issue — cannot confirm) | **UNKNOWN — pending finalization** |

**Reservoir balance (Dec 3 T00 → Dec 4 T00):**

| Reservoir | Dec 3 (T00) | Dec 4 (T00) | Δ | Status |
|---|---|---|---|---|
| Baskatong | 219.11 m | **219.11 m** | 0 cm | Steady |
| Dozois | 341.90 m | **341.89 m** | −1 cm | Steady |
| Rapide-7 | 308.93 m | **308.93 m** | 0 cm | Steady |
| Quinze | 262.81 m | **262.82 m** | +1 cm | Steady |
| Kipawa | 268.84 m | **268.84 m** | 0 cm | Steady |
| Témiscaming (PSPC) | 178.61 m | **178.65 m** | +4 cm | Rising (level rising, outflow uncertain) |
| Des Joachims | 152.19 m | **152.18 m** | −1 cm | Steady (despite high dispatch) |
| Cabonga | 359.68 m | **359.68 m** | 0 cm | Steady |
| Mitchinamecus | 379.16 m | **379.16 m** | 0 cm | Steady |
| Kiamika | 266.46 m | **266.45 m** | −1 cm | Steady |
| Poisson Blanc | 200.78 m | **200.82 m** | +4 cm | Rising |
| Lady Evelyn | 288.91 m | **288.81 m** | **−10 cm** | **Falling** |
| Bark Lake (OPG) | 313.24 m | **313.22 m** | −2 cm | Steady |
| Timiskaming (WSC) | 178.55 m | **178.55 m** | 0 cm | Steady |

**Balance: 1 falling · 10 steady · 3 rising** (lady_evelyn −10 cm / falling; timiskaming PSPC +4 cm, poisson_blanc +4 cm). No flag: rising ≤4 cm (threshold is 2+ rising >10 cm/day). Lady Evelyn drawdown is OPG releasing stored upper-basin water (flow_cms 27 today vs 21 yesterday).

**Milestone bookkeeping (W48 rollup Nov 29 anchor + DB-verified chain):**

| Milestone | W48 close (Nov 29) | Nov 30 | Dec 1 | Dec 2 | Dec 3 | **Dec 4** |
|---|---|---|---|---|---|---|
| Days since May 2 peak (2,741 m³/s) | 211 | 212 | 213 | 214 | 215 | **216** |
| Bryson amont above band (104.67 m) | 185 | 186 | 187 | 188 | 189 | **190** |
| §15.3.5.1 trigger INACTIVE | 188 | 189 | 190 | 191 | 192 | **193** |
| Sub-400 streak (Day) | D14 (373 final / DB 389) | D15 (392) | D16 (381 latest DB; corrected from 366) | D17 (366) | **D18 (376 confirmed)** | **D19 prov (data quality issue — unknown)** |

---

## Carillon §15.3.5.1 directive check

*Source: `dam_levels?station_id=eq.1-3675` and `eq.1-2968` — cluster proxy HTTP 200 ✓, T20 UTC Dec 4.*

| Metric | Value | Threshold | Status |
|---|---|---|---|
| Hull dock (Gatineau, 1-3675) | **41.35 m** | 42.61 m servitude | **BELOW — trigger INACTIVE Day 193** (126 cm below trigger; unchanged from Dec 3) |
| Carillon amont (1-2968) | **41.10 m** | 40.08 m spring-flood ceiling (when Hull > 42.61) | Ceiling NOT in effect — trigger inactive |

§15.3.5.1 continuously inactive. Hull dock holding at 41.35 m.

---

## Reservoir storage (latest_reservoir_readings)

*Source: cluster proxy `latest_reservoir_readings` and `reservoir_readings` HTTP 200 ✓ — T00 UTC Dec 4.*

| Reservoir | Dec 3 (T00) | Dec 4 (T00) | Δ | Note |
|---|---|---|---|---|
| Baskatong | 219.11 m | **219.11 m** | 0 cm | Steady |
| Témiscaming (PSPC) | 178.61 m | **178.65 m** | +4 cm | Rising (level up 4 cm; outflow uncertain — see Témiscaming data quality note) |
| Dozois | 341.90 m | **341.89 m** | −1 cm | Steady |
| Bark Lake (OPG) | 313.24 m | **313.22 m** | −2 cm | Steady |

No reservoir rising >10 cm/day. No active retention posture signal.

---

## ORRPB forecast (today vs yesterday)

*Source: `ottawariver.ca/conditions/?display=forecast` — HTTP 200 ✓ (probed: HTTP 200/128KB). Last Update: 2026-12-01 3:16 PM EST (2026-12-01T20:16:00Z UTC). Next Update: 2026-12-08 4:00 PM EST (2026-12-08T21:00:00Z UTC). Cadence: weekly.*

**Unchanged from Dec 1 update.**

> *"Flows and water levels along the main stem of the Ottawa River are close to seasonal values for this time of year. Flows and levels are expected to remain fairly stable or slightly decrease over the coming week, depending on locations. At some locations, water levels are below navigational chart datums. See the SPECIAL FEATURE section on our Home Page for our summertime message."*

---

## Anomaly flags

1. **CORRECTION: Dec 1 Témiscaming "finalized 366" (Dec 3 brief) → DB today 381.** Dec 1 has cycled 418→381→366→381 across four briefs. All readings sub-400; streak conclusion (D16 sub-400) unchanged. Ongoing multi-day revision pattern.
2. **CORRECTION: Dec 3 prov 410 → finalized 376.** D18 confirmed sub-400. Δ −34 m³/s. CONFIRMED (within 50 m³/s threshold).
3. **Témiscaming Dec 4 data quality issue — orrpb 217 vs PSPC T00 422 (Δ 205 m³/s, far above 50 flag).** orrpb prov 217 m³/s (-42%) fails sanity check: historically unusual, inconsistent with PSPC cross-check. PSPC T00 422 (above 400) is preferred per protocol. D19 streak status cannot be confirmed today; data reported in tables as provisional/failed check.
4. **OPG mid-valley dispatch increase — Des Joachims 617 (+47.6%), Otto Holden 539 (+43.7%), Chenaux 725 (+42.7%).** Corroborated by all three OPG cascade stations moving together (downstream check passes). Likely real operator dispatch event. Mid-valley pulse expected at Carillon in 1–2 days. No flood implications.
5. **Bryson spill −24.6%:** 71.97 → 54.28 m³/s. Flagged >5%. Total release −4.5%; headpond flat. No threshold implications.
6. **Paugan +6.2%:** 165.65 → 175.84 m³/s. Flagged >5%. Minor Gatineau dispatch uptick.

No flood-risk implications at any point in the basin. Lac Coulonge etat 0, 98.3 cm below pre-alert. §15.3.5.1 trigger inactive Day 193.

---

## Notes

- **Day 216** since the May 2 freshet peak (2,741 m³/s).
- **Témiscaming Dec 4 data quality:** The orrpb_river_flows table shows 217 m³/s (provisional). The reservoir_readings timiskaming T00 snapshot shows 422 m³/s. These disagree by 205 m³/s. The 217 value would be a 42% one-day drop to the lowest level seen in the entire tracked period (prior low: 349 m³/s, Nov 21). This fails the sanity check: the PSPC T00 (422) and the broader physical context (Quinze releasing 248 m³/s, Temiscaming level rising +4 cm, mid-valley OPG dispatch up significantly) are all inconsistent with outflow of 217. Likely a corrupted/incomplete provisional. The 422 PSPC T00 is an instantaneous reading, not a finalized daily average. Neither value is reliable for the sub-400 streak determination today. Per protocol, 217 is excluded from TL;DR, plain language, and anomaly flags at ⚠⚠+ strength. D19 status will be confirmed tomorrow.
- **Sub-400 streak multi-revision pattern:** Dec 1 has now revised to 381 for the fourth time. The W48 rollup's Nov 29 "finalized 373" has been revised to 389 in today's DB. The streak is unbroken across all revision states (all values sub-400). The W48 anchor provides the floor; subsequent daily DB readings extend it, but individual day values should be treated as preliminary until stable for 3+ days.
- **Mid-valley OPG dispatch:** Des Joachims (617) → Otto Holden (539) → Chenaux (725) in sequence. The cascade-consistent pattern is strong evidence of real operations. Lady Evelyn drawdown (−10 cm, 288.81 m) is consistent with OPG releasing stored water from the Lady Evelyn reservoir in the upper Mattawa watershed. The mid-valley pulse should arrive at Chats Falls in roughly 12–24 hours and at Carillon in 1–2 days (Carillon Dec 4 HQ = 900 m³/s, ORRPB prov = 1,091).
- **Dec 3 Mattawa retro-check:** Yesterday's brief reported Dec 3 Mattawa at 152.35 m (provisional). Today's DB shows 152.40 m — a 5 cm upward revision, right at the ±5 cm CONFIRMED boundary. The direction (essentially flat, slight uptick) was correct.
- **V3 posterior CSV stale:** anchors on asof 2026-06-07 (180 days stale). `freshet-forecast.json` regenerated without change. Human queue item (V3 CSV update) remains unresolved.
- **Pipeline: on main branch, clean.** No detached HEAD issues this session.
- **ORRPB next update Dec 8.** Weekly schedule (Dec 1 → Dec 8).

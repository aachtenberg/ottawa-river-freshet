# Daily brief — 2026-12-07

*Generated automatically at 22:00 UTC. See `freshet-public/docs/analysis/Freshet_2026_Complete_Summary.md` for project context.*

*Data sources: cluster proxy (`freshet.xgrunt.com/history/`) HTTP 200 ✓. ORRPB conditions/forecast HTTP 200 ✓ (last update Dec 1 3:16 PM EST, unchanged; next Dec 8). Vigilance 1195: proxy ingest T21 UTC Dec 7 fresh. V3 posterior: ran successfully (exit 0; anchors on asof 2026-06-07 — 183 days stale, unchanged).*

---

## In plain language

### Upstream — the upper basin

**Corrections first.** The three provisional mid-valley flow figures held out of yesterday's brief have all finalized confirming they were artifacts: the Des Joachims station near Pembroke finalized at 436 m³/s (the provisional showed 967, more than double), Otto Holden at 398 (provisional 671), and Chenaux at 520 (provisional 726). None of the mid-valley surge narrative written in those provisional figures was real. The hold-out protocol worked as designed. The gauge at Mattawa also had its midnight reading correct after finalization: yesterday's provisional had it at 152.35 metres, the finalized figure is 152.46 — a small downward revision that keeps the direction story essentially flat.

Today, the Lake Témiscaming outflow (measured at the dam where the lake drains south toward the regulated Ottawa River) provisionally registered 444 m³/s. For the past 21 days confirmed (November 16 through December 6), that figure has stayed below 400 m³/s every single day. Today's provisional, if it holds through finalization tomorrow, would end that streak; but with the daily value only partially complete at this run time, and given historical revisions of 10–50 m³/s downward at this station, the streak may well continue. Status: genuinely uncertain until tomorrow's finalization.

The broader reservoir system shifted slightly toward holding rather than releasing: 5 of 14 tracked reservoirs are rising day-over-day, against just 1 falling and 8 steady. That 5-rising count is higher than the past week's pattern, though no reservoir is rising more than 6 centimetres per day — well within normal off-season variation.

### At the property — Lac Coulonge / Mansfield

The gauge at Fort-Coulonge, which measures water levels at the property reach, read 106.06 metres at 9 PM UTC — essentially unchanged from 24 hours earlier (+4.8 cm, within the range of instrument and atmospheric noise). The gauge sits 94 centimetres below the pre-alert level and 144 centimetres below the minor-flood threshold. The property is in a fully normal off-season state.

The dam pond at the Bryson Generating Station — well downstream along the lake's south outlet narrows, not visible from or adjacent to the Mansfield properties — showed an unexpected operating shift. Hydro-Québec flipped Bryson from mostly running water through the turbines to mostly sending water through the spillway: turbining dropped by 56% while spilling increased more than threefold. The dam pond rose 14 centimetres today and now sits 95 centimetres above the normal operating band ceiling — Day 193 of that above-band condition. This posture shift at Bryson is unusual for December; it may reflect HQ managing headpond level while also running Carillon (the basin's terminal dam, 200 km downstream) at record-high winter dispatch rates. No flood implications at the property reach.

The ORRPB forecast remains unchanged from December 1 and says conditions are "close to seasonal values" with levels "expected to remain fairly stable or slightly decrease." The next update is due December 8.

---

## TL;DR

**CORRECTIONS (Dec 6 OPG prov artifacts confirmed):** Des Joachims 967→436 m³/s (−55%), Otto Holden 671→398 (−41%), Chenaux 726→520 (−28%). All correctly held out of yesterday's TL;DR. Dec 6 Mattawa prov T00 152.35→final 152.46 m (+11 cm; again same recurring artifact).

**D21 CONFIRMED sub-400:** Dec 6 Témiscaming final 375 m³/s (prov 393→final 375). Streak Nov 16–Dec 6 intact.

**D22 UNCERTAIN (Dec 7 prov 444 m³/s):** First provisional above 400 since streak started. With typical −10 to −50 m³/s revision, range 394–434; straddles 400. Streak status unresolved until tomorrow's finalization.

**Today (Day 219):** Lac Coulonge T21 **106.062 m** (+4.8 cm vs T21 Dec 6; etat 0, 93.8 cm below pre-alert). Bryson POSTURE SHIFT T19: total **408.30 m³/s** (+11.1%), turbined **133.08** (−55.6%), spilled **275.22** (+306%), spill share **67.4%** (from 18.4%). Headpond T20 **105.62 m** (+14 cm; D193 above band). Carillon HQ T19 **2326 m³/s** (vs Dec 6 T19 622; ORRPB prov 1877 — sanity PASSED: HQ hourly confirms, feasibility floor ≥1330, pool −3 cm consistent). Hull dock T20 **41.31 m** (INACTIVE D196; −10 cm vs Dec 6). Témiscaming PSPC Dec 7 prov **444 m³/s** (D22 uncertain). Mattawa Dec 7 T00 **152.36 m** (prov; Dec 6 final 152.46). Pembroke Dec 7 **111.11 m** (+2 cm). Reservoir balance: **1 falling · 8 steady · 5 rising**. ORRPB forecast unchanged (Dec 1; next Dec 8).

---

## Lac Coulonge (the property gauge, Vigilance 1195)

*Source: proxy `river_readings` station 1195 T21 UTC Dec 7 (PRIMARY); `orrpb_river_levels lake-coulonge` Dec 7 (cross-check).*

| Metric | Value |
|---|---|
| Current level (Vigilance T21 UTC Dec 7) | **106.062 m** |
| ORRPB daily Dec 7 (HQ, cross-check) | 106.03 m |
| 24h delta (T21 Dec 7 vs T21 Dec 6 106.014 m) | **+4.8 cm (noise — flat)** |
| Flood state | **etat 0 — fully normal** |
| Distance to pre-alert (107.00 m) | 93.8 cm below |
| Distance to minor flood (107.50 m) | 143.8 cm below |

---

## Bryson operating posture (HQ open-data)

*Source: `dam_releases?site_id=eq.3-46` + `dam_levels?station_id=eq.1-2964` and `eq.1-2965`. Today: T19 UTC Dec 7 (release), T20 (levels). Yesterday: T19/T20 Dec 6 from DB.*

| Metric | Today (T19/T20 Dec 7) | Yesterday (T19/T20 Dec 6) | Δ |
|---|---|---|---|
| Total release (m³/s) | **408.30** | 367.47 | **+40.83 (+11.1%)** ⚠ |
| Turbined (m³/s) | **133.08** | 299.74 | **−166.66 (−55.6%)** ⚠ |
| Spilled (m³/s) | **275.22** | 67.73 | **+207.49 (+306%)** ⚠ |
| Spill share (%) | **67.4%** | 18.4% | **+49.0 pp** ⚠ |
| Headpond / amont (m) | **105.62** (T20) | 105.48 (T20 Dec 6) | **+14 cm** |
| Tailwater / aval (m) | **87.11** (T20) | 87.03 (T20 Dec 6) | +8 cm |
| Δh (head differential, m) | **18.51** | 18.45 | +6 cm |

Headpond 105.62 m — 95 cm above the 104.67 m band ceiling. Day 193 above operating band. Multiple values changed >5%. Bryson is now running in predominantly-spill mode (67% of total release through the spillway vs turbines), a dramatic reversal from yesterday's mostly-turbined posture. Headpond +14 cm in one day. No operating band breach (still 95 cm above ceiling, not in breach — the band is 104.20–104.67 m; breach means dropping into it; headpond is above the ceiling by 95 cm).

---

## Main-stem cascade (HQ centrales, m³/s total release)

*Source: `latest_dam_releases` / `dam_releases` T19–T20 UTC Dec 7.*

| Site | Total (m³/s) | Spill % |
|---|---|---|
| Première-Chute (3-33) | **267.06** | 0% |
| Quinze (3-31) | **251.35** | 0.4% (1.05 m³/s) |
| Îles (3-32) | **253.70** | 0% |
| Rapide-2 (3-29) | **157.70** | 0% |
| Rapide-7 (3-28) | **161.05** | 0% |
| Bryson (3-46) | **408.30** | **67.4%** ⚠ |
| Paugan — Gatineau R. (3-65) | **232.64** | 0% |
| Rapides-Farmers — Gatineau mouth (3-67) | **321.78** | 0% |
| **Carillon — basin terminal (3-60)** | **2326.33** (HQ T19 real-time) | 7.3% |

Carillon HQ T19 real-time 2326 m³/s. ORRPB Dec 7 provisional daily 1877 m³/s (Dec 6 final 960 m³/s, +96%). Sanity check results: (1) feasibility floor at hour 17 ≥1330 m³/s, confirming daily average will finalize above Dec 6's 960; (2) mass balance: Carillon has a large reservoir and can dispatch at this level from storage without upstream surge; (3) pool consistency: Carillon amont T20 41.10 m (−3 cm vs Dec 6), consistent with high-dispatch drawdown; (4) HQ T19 hourly 2326 confirms direction. Sanity check PASSED — Carillon daily prov 1877 is consistent; include in summary with provisional label.

---

## Upper basin watch (Témiscaming + mid-valley)

*Sources: `orrpb_river_flows` (temiscaming); `reservoir_readings` (timiskaming PSPC cross-check); `orrpb_river_levels` (mattawa, pembroke). All cluster proxy HTTP 200 ✓.*

| Metric | Today / Latest | 7 d ago (Nov 30) | Δ | Milestone / Note |
|---|---|---|---|---|
| Témiscaming Dec 7 — PSPC prov | **444 m³/s** | 392 (Nov 30 final) | +52 | **D22 UNCERTAIN — first prov above 400 since streak began Nov 16; pending finalization** |
| Témiscaming Dec 7 — ORRPB cross-check | **444 m³/s** | — | — | *Both sources agree; no discrepancy flag* |
| Témiscaming Dec 6 — FINALIZED | **375 m³/s** | — | — | **D21 CONFIRMED sub-400** (prov 393 → final 375, −18 m³/s revision) |
| Quinze release → into lake (m³/s) | **251.35** (T20) | ~248 | flat | Flat |
| Barrière 3-24 / Cabonga 3-62 (m³/s) | 0 / 6.36 | 0 / ~6 | unchanged | Barrière closed; no diversion state change |
| Mattawa level T00 midnight (m) | **152.36** (Dec 7, prov) | 152.24 (Nov 30) | +12 cm (7-day) | Dec 6 final 152.46; Dec 7 T00 −10 cm vs Dec 6 final — treat as provisional, same recurring artifact risk |
| Pembroke level T00 midnight (m) | **111.11** (Dec 7) | 111.15 (Nov 30) | −4 cm (7-day) | Dec 6 final 111.09; Dec 7: +2 cm — essentially flat |

**Dec 6 mid-valley OPG retro-corrections (mandatory next-day check):**

| Station | Dec 6 prov (held out) | Dec 6 final | Δ | Verdict |
|---|---|---|---|---|
| Des Joachims | 967 | **436** | −55% | **ARTIFACT confirmed** — hold-out was correct |
| Otto Holden | 671 | **398** | −41% | **ARTIFACT confirmed** — hold-out was correct |
| Chenaux | 726 | **520** | −28% | **ARTIFACT confirmed** — hold-out was correct |
| Chats Falls | 625 (Dec 6 final) | — | — | Was not held out; Dec 7 prov 568 (−9%, normal variation) |

**Sub-400 streak status (W48 rollup Nov 29 anchor + DB-verified chain):**

| Day | Date | Flow (m³/s) | Status |
|---|---|---|---|
| D14 (W48 anchor) | Nov 29 | 373 (rollup-verified; DB shows 389, possible post-rollup revision) | sub-400 confirmed |
| D15 | Nov 30 | 392 (DB final) | sub-400 |
| D16 | Dec 1 | 381 (DB final) | sub-400 |
| D17 | Dec 2 | 366 (DB final) | sub-400 |
| D18 | Dec 3 | 376 (DB final) | sub-400 |
| D19 | Dec 4 | 387 (DB final) | sub-400 |
| D20 | Dec 5 | 388 (DB final) | sub-400 |
| D21 | Dec 6 | **375 (DB final; prov 393 → final 375)** | **D21 CONFIRMED sub-400** |
| D22 prov | Dec 7 | **444 (PSPC prov)** | **UNCERTAIN — first prov above 400; revision range ~394–434; straddles 400** |

**Reservoir balance (Dec 6 T00 → Dec 7 T00):**

| Reservoir | Dec 6 (T00) | Dec 7 (T00) | Δ | Status |
|---|---|---|---|---|
| Baskatong | 219.09 m | **219.09 m** | 0 cm | Steady |
| Dozois | 341.89 m | **341.86 m** | −3 cm | **Falling** |
| Rapide-7 | 308.94 m | **308.93 m** | −1 cm | Steady |
| Quinze | 262.83 m | **262.82 m** | −1 cm | Steady |
| Kipawa | 268.86 m | **268.84 m** | −2 cm | Steady |
| Témiscaming (PSPC) | 178.58 m | **178.63 m** | **+5 cm** | Rising |
| Timiskaming (WSC) | 178.55 m | **178.58 m** | +3 cm | Rising |
| Des Joachims | 152.18 m | **152.24 m** | **+6 cm** | Rising |
| Cabonga | 359.69 m | **359.70 m** | +1 cm | Steady |
| Mitchinamecus | 379.13 m | **379.14 m** | +1 cm | Steady |
| Kiamika | 266.45 m | **266.46 m** | +1 cm | Steady |
| Lady Evelyn | 288.90 m | **288.94 m** | +4 cm | Rising |
| Bark Lake (OPG) | 313.13 m | **313.12 m** | −1 cm | Steady |
| Poisson Blanc | 200.93 m | **200.98 m** | +5 cm | Rising |

**Balance: 1 falling · 8 steady · 5 rising** (Témiscaming +5, Timiskaming WSC +3, Des Joachims +6, Lady Evelyn +4, Poisson Blanc +5). Shift from yesterday's 3 falling · 10 steady · 1 rising. No reservoir rising >10 cm/day. Témiscaming rising is consistent with net watershed inflows (Dec 7 Quinze → lake 251 m³/s; seasonal precipitation/runoff adding lateral inflows). Des Joachims pool rising despite 436+ m³/s outflow suggests OPG receiving higher upstream inflows at that reach. No active retention posture signal.

**Milestone bookkeeping (W48 rollup Nov 29 anchor + DB-verified chain):**

| Milestone | W48 close (Nov 29) | Nov 30 | Dec 1 | Dec 2 | Dec 3 | Dec 4 | Dec 5 | Dec 6 | **Dec 7** |
|---|---|---|---|---|---|---|---|---|---|
| Days since May 2 peak (2,741 m³/s) | 211 | 212 | 213 | 214 | 215 | 216 | 217 | 218 | **219** |
| Bryson amont above band (104.67 m) | 185 | 186 | 187 | 188 | 189 | 190 | 191 | 192 | **193** |
| §15.3.5.1 trigger INACTIVE | 188 | 189 | 190 | 191 | 192 | 193 | 194 | 195 | **196** |
| Sub-400 streak (Day) | D14 (373 final) | D15 (392) | D16 (381) | D17 (366) | D18 (376) | D19 (387) | D20 (388) | **D21 (375 final)** | **D22 prov (444; uncertain)** |

---

## Carillon §15.3.5.1 directive check

*Source: `dam_levels?station_id=eq.1-3675` and `eq.1-2968` — cluster proxy HTTP 200 ✓, T20 UTC Dec 7.*

| Metric | Value | Threshold | Status |
|---|---|---|---|
| Hull dock (Gatineau, 1-3675) | **41.31 m** | 42.61 m servitude | **BELOW — trigger INACTIVE Day 196** (130 cm below trigger; −10 cm vs Dec 6 T20 41.41 m) |
| Carillon amont (1-2968) | **41.10 m** | 40.08 m spring-flood ceiling (when Hull > 42.61) | Ceiling NOT in effect — trigger inactive |

§15.3.5.1 continuously inactive. Hull dock −10 cm from yesterday, consistent with Carillon running at very high discharge and drawing down headpond.

---

## Reservoir storage (latest_reservoir_readings)

*Source: cluster proxy `reservoir_readings` HTTP 200 ✓ — T00 UTC Dec 7.*

| Reservoir | Dec 6 (T00) | Dec 7 (T00) | Δ | Note |
|---|---|---|---|---|
| Baskatong | 219.09 m | **219.09 m** | 0 cm | Steady |
| Témiscaming (PSPC) | 178.58 m | **178.63 m** | +5 cm | Rising — net watershed inflow > outflow at daily timescale |
| Dozois | 341.89 m | **341.86 m** | −3 cm | Falling |
| Bark Lake (OPG) | 313.13 m | **313.12 m** | −1 cm | Steady |

No reservoir rising >10 cm/day. No active retention posture signal.

---

## ORRPB forecast (today vs yesterday)

*Source: `ottawariver.ca/conditions/?display=forecast` — HTTP 200 ✓. Last Update: 2026-12-01 3:16 PM EST (2026-12-01T20:16:00Z UTC). Next Update: 2026-12-08 4:00 PM EST (2026-12-08T21:00:00Z UTC). Cadence: weekly.*

**Unchanged from Dec 1 update.**

> *"Flows and water levels along the main stem of the Ottawa River are close to seasonal values for this time of year. Flows and levels are expected to remain fairly stable or slightly decrease over the coming week, depending on locations. At some locations, water levels are below navigational chart datums. See the SPECIAL FEATURE section on our Home Page for our summertime message."*

---

## Anomaly flags

1. **CORRECTIONS (mandatory): Dec 6 OPG mid-valley prov→final artifacts confirmed.** Des Joachims 967→436 m³/s (−55%), Otto Holden 671→398 (−41%), Chenaux 726→520 (−28%). Hold-out protocol was correct. No surge occurred on Dec 6. Dec 6 Mattawa prov T00 152.35→final 152.46 m (+11 cm) — recurring Mattawa provisional artifact, same failure mode as Nov 23 and Nov 28 documented in W48 rollup.

2. **D21 CONFIRMED sub-400 (Dec 6 final 375 m³/s):** Streak Nov 16–Dec 6 (21 days) confirmed.

3. **D22 UNCERTAIN (Dec 7 Témiscaming prov 444 m³/s):** First provisional above 400 since streak began. Revision pattern (−10 to −50 m³/s) puts range 394–434 m³/s; straddles 400. Streak status unresolved. Next-day retro-check mandatory.

4. **Bryson major posture shift:** Spill share 18.4%→67.4% (single day). Total release +11.1%, turbined −55.6%, spilled +306%. HQ switched Bryson from predominantly-turbining to predominantly-spilling mode. Unusual for December. Headpond +14 cm. No flood implications; still 95 cm above operating band ceiling. Watch for continuation or reversion tomorrow.

5. **Carillon HQ T19 2326 m³/s** (vs Dec 6 T19 622; +274%). ORRPB daily prov 1877 m³/s (Dec 6 final 960, +96%) — sanity check PASSED (see cascade section). Winter peak-demand dispatch from Carillon's large reservoir. Hull dock −10 cm (consistent with high discharge). §15.3.5.1 inactive; no directive implications.

No flood-risk implications at any point in the basin. Lac Coulonge etat 0, 93.8 cm below pre-alert. §15.3.5.1 trigger inactive Day 196.

---

## Notes

- **Day 219** since the May 2 freshet peak (2,741 m³/s).
- **D22 Témiscaming watch:** 444 prov is +18% above D21 final (375). Unlike the OPG station pattern, PSPC Témiscaming revisions tend to be modest (−10 to −50 m³/s). Even at max revision, final could be ~394 (sub-400) or ~434 (above 400). The streak ending is a real possibility for the first time since it started. Tomorrow's retro-check will resolve it.
- **Bryson spill posture context:** December is normally a high-turbining month at Bryson (winter peak demand = run turbines, not spill). The flip to 67% spill is unusual. The headpond rose 14 cm, suggesting inflows to the headpond are running above turbining capacity, forcing spillway use. Possibly driven by upstream stations running higher (Rapide-7 and Rapide-2 were essentially flat, so the headpond accumulation may reflect diurnal flow patterns or brief upstream dispatch peak).
- **Carillon winter dispatch:** Dec 7 appears to be a very high winter dispatch day. HQ is drawing from Carillon's reservoir (Lac des Deux Montagnes) for peak demand. The Hull dock fell 10 cm consistent with high throughput.
- **Dec 6 Carillon ORRPB daily revised UP:** Dec 6 ORRPB daily Carillon finalized at 960 m³/s, up from yesterday's provisional of 747 m³/s (+28%). This is the reverse of the OPG-station pattern (which revises down). HQ stations appear to revise upward when late-day dispatch peaks occur after the brief run time — consistent with the Carillon ramp-up that continued through the evening of Dec 6.
- **Pipeline: on main branch after fetch + fast-forward (recurring detached-HEAD pattern, episode 10+). Pushed clean.**
- **V3 posterior CSV stale:** anchors on asof 2026-06-07 (183 days stale). `freshet-forecast.json` regenerated without change. Human queue item (V3 CSV update) remains unresolved.
- **ORRPB next update Dec 8.** Weekly schedule (Dec 1 → Dec 8). Today's brief is the last before the next update window.

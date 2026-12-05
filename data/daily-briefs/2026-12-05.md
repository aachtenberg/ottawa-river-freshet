# Daily brief — 2026-12-05

*Generated automatically at 22:00 UTC. See `freshet-public/docs/analysis/Freshet_2026_Complete_Summary.md` for project context.*

*Data sources: cluster proxy (`freshet.xgrunt.com/history/`) HTTP 200 ✓ (probed: 200/116b). ORRPB conditions forecast HTTP 200 ✓ (last update Dec 1 3:16 PM EST, unchanged; next Dec 8). Vigilance 1195: proxy ingest T21 UTC Dec 5 fresh. V3 posterior: ran successfully (exit 0; anchors on asof 2026-06-07 — 181 days stale, unchanged).*

---

## In plain language

### Upstream — the upper basin

**Two mandatory retro-corrections open today.** The Dec 4 brief headlined an OPG mid-valley dispatch event: Des Joachims at 617 m³/s, Otto Holden at 539, Chenaux at 725. Those were provisional same-day figures from the ORRPB river-flow page. Today's finalized values are: Des Joachims 401, Otto Holden 385, Chenaux 531 — revisions of −35%, −29%, and −27% respectively. No dispatch event occurred. The wave-in-transit narrative and Carillon arrival forecast were artifacts of trusting end-of-day provisional readings, which carry the same inflation risk as mid-day readings. This is the same failure mode as the Aug 5 surge incident; it will recur if provisional-to-final revision is not checked every run.

The second correction: Dec 4 Témiscaming was left unresolved in yesterday's brief (orrpb provisional at 217 m³/s had failed the sanity check; PSPC T00 at 422 was preferred but only a snapshot). Today's finalized Dec 4 = 387 m³/s. Day 19 of the sub-400 streak is now confirmed.

For today, the outflow from Lake Témiscaming — which captures the entire upper basin's drainage before it enters the regulated Ottawa main stem — shows a provisional reading of 414 m³/s. This is above 400 for the first time since November 25 (when the streak began). Both the ORRPB daily table and the PSPC operator report agree on 414, so the data is consistent, but the value is still a provisional same-day average subject to revision; December finals have ranged 10–50 m³/s below their provisional readings. If 414 finalizes above 400, the sub-400 streak ends at 19 days.

The Témiscaming headpond level is rising slightly (+3 cm at midnight), which is modestly unusual if outflow (414) is running above inflow from Quinze (248 m³/s). This could reflect lateral tributary inflows to the lake or slight measurement lag, and does not on its own resolve the question of whether today will finalize above or below 400.

Water levels at Mattawa — where the upper basin first hits the regulated main stem — dropped 16 centimetres today (from 152.42 m to 152.26 m), after having risen gradually since Dec 1. This likely reflects reduced runoff from the upper Ontario watershed rather than any dam operation. Pembroke, further downstream, is essentially flat (−1 cm).

### At the property — Lac Coulonge / Mansfield

The gauge at Fort-Coulonge — which measures water levels at the property reach upstream of the Bryson dam pond — read 106.030 metres at 9 PM UTC, up 1.3 centimetres from the same hour yesterday. This is noise — essentially flat. The gauge sits 97 centimetres below the pre-alert level and 147 centimetres below the minor-flood threshold. The ORRPB weekly forecast, last updated December 1, calls for flows and levels to remain fairly stable or slightly decrease over the coming week. The property is in a fully normal off-season state.

The Bryson dam pond, well downstream along the lake's south outlet narrows, held at 105.56 metres — still 89 centimetres above the normal operating band ceiling and Day 191 of the above-band condition. Total release from Bryson rose slightly (+3.8%), with the spill component jumping 25.5% (from 54 to 68 m³/s). No threshold or flood implications.

Carillon — the basin's terminal regulated dam, far downstream near the Québec-Ontario border — was releasing approximately 1,426 m³/s at 7 PM UTC based on the HQ real-time reading (confirmed hourly measurement, not a provisional daily average). This is a sharp increase from yesterday's 900 m³/s reading at the same hour. This reflects HQ increasing winter generation at Carillon from its own headpond; it is a dam operations decision and not a hydrological event arriving from upstream. The property reach is completely unaffected.

---

## TL;DR

**CORRECTION (Dec 4 OPG mid-valley prov → finals):** Des Joachims 617→401 (−35%), Otto Holden 539→385 (−29%), Chenaux 725→531 (−27%). No dispatch event. Downstream-pulse-to-Carillon narrative retracted.

**CORRECTION (Dec 4 Témiscaming prov 217/422 → final 387 m³/s):** D19 CONFIRMED sub-400. 19-day streak Nov 29–Dec 4 intact.

**D20 (Dec 5) Témiscaming prov 414 m³/s** — above 400 (consistent ORRPB + PSPC), but provisional; December revision range 10–50 m³/s. Streak status unresolved pending tomorrow's finalization.

**Today (Day 217):** Lac Coulonge T21 **106.030 m** (+1.3 cm vs T21 Dec 4; etat 0, 97.0 cm below pre-alert). Bryson T20: total **364.45 m³/s** (+3.8%), spill **68.12 m³/s** (+25.5% — flag), headpond **105.56 m** (D191 above band). Carillon HQ T19 real-time **1,426 m³/s** (confirmed; Dec 4 T19 was 900). Hull dock T20 **41.32 m** (INACTIVE D194; 129 cm below trigger). Témiscaming PSPC Dec 5 prov **414 m³/s** (consistent cross-check). Mattawa Dec 5 **152.26 m** (−16 cm vs Dec 4). Pembroke **111.07 m** (−1 cm). Reservoir balance: **1 falling · 10 steady · 3 rising**. ORRPB forecast unchanged (Dec 1; next Dec 8).

---

## Lac Coulonge (the property gauge, Vigilance 1195)

*Source: proxy `river_readings` station 1195 T21 UTC Dec 5 (PRIMARY); `orrpb_river_levels lake-coulonge` Dec 5 (cross-check).*

| Metric | Value |
|---|---|
| Current level (Vigilance T21 UTC Dec 5) | **106.030 m** |
| ORRPB daily Dec 5 | 106.03 m |
| 24h delta (T21 Dec 5 vs T21 Dec 4 106.017 m) | **+1.3 cm (noise — flat)** |
| Flood state | **etat 0 — fully normal** |
| Distance to pre-alert (107.00 m) | 97.0 cm below |
| Distance to minor flood (107.50 m) | 147.0 cm below |

---

## Bryson operating posture (HQ open-data)

*Source: `dam_releases?site_id=eq.3-46` + `dam_levels?station_id=eq.1-2964` and `eq.1-2965`. Today: T20 UTC Dec 5. Yesterday: T19 Dec 4 as reported in prior brief.*

| Metric | Today (T20 Dec 5) | Yesterday (T19 Dec 4) | Δ |
|---|---|---|---|
| Total release (m³/s) | **364.45** | 350.95 | +13.50 (+3.8%) |
| Turbined (m³/s) | **296.33** | 296.67 | −0.34 (−0.1%) |
| Spilled (m³/s) | **68.12** | 54.28 | **+13.84 (+25.5% — flag >5%)** |
| Spill share (%) | **18.69%** | 15.47% | +3.22 pp |
| Headpond / amont (m) | **105.56** (T20) | 105.55 (T20 Dec 4) | +1 cm (flat) |
| Tailwater / aval (m) | **87.05** (T20) | 87.00 (T20 Dec 4) | +5 cm |
| Δh (head differential, m) | **18.51** | 18.55 | −4 cm |

Headpond 105.56 m — 89 cm above the 104.67 m band ceiling. Day 191 above operating band. Spill increase +25.5% reflects more water being routed through the spillway while turbined flow is flat; total release +3.8%. No threshold implications.

---

## Main-stem cascade (HQ centrales, m³/s total release)

*Source: `latest_dam_releases` T19–T20 UTC Dec 5.*

| Site | Total (m³/s) | Spill % | Δ vs Dec 4 |
|---|---|---|---|
| Première-Chute (3-33) | **252.01** | 0% | +0.4% (flat) |
| Quinze (3-31) | **247.89** | 0.4% (1.03 m³/s) | +0.1% (flat) |
| Îles (3-32) | **247.00** | 0% | −0.4% (flat) |
| Rapide-2 (3-29) | **159.00** | 0% | +0.0% (flat) |
| Rapide-7 (3-28) | **159.32** | 0% | +0.5% (flat) |
| Bryson (3-46) | **364.45** | **18.69%** | +3.8%; spill +25.5% (flag) |
| Paugan — Gatineau R. (3-65) | **176.12** | 0% | +0.2% (flat) |
| Rapides-Farmers — Gatineau mouth (3-67) | **195.12** | 0% | +1.3% (flat) |
| **Carillon — basin terminal (3-60)** | **1,425.98** T19 HQ (real-time) | 0% | +58.4% HQ T19-to-T19; ORRPB Dec 5 prov = 1,503 m³/s |

Carillon HQ T19 increase (+58% T19-to-T19) is a confirmed real-time hourly reading (not a provisional daily average). HQ is running Carillon at elevated winter generation levels. No upstream surge involved — mid-valley finalized values are normal (see Upper Basin section).

---

## Upper basin watch (Témiscaming + mid-valley)

*Sources: `orrpb_river_flows` (temiscaming); `reservoir_readings` (timiskaming PSPC cross-check); `orrpb_river_levels` (mattawa, pembroke). All cluster proxy HTTP 200 ✓.*

| Metric | Today / Latest | 7 d ago (Nov 28) | Δ | Milestone / Note |
|---|---|---|---|---|
| Témiscaming Dec 5 — PSPC (m³/s) | **414** (prov — both ORRPB and PSPC agree; above 400) | 391 (Nov 28 final) | +23 | D20 status unresolved — streak could end today; pend finalization tomorrow |
| Témiscaming Dec 4 — finalized | **387** | — | — | **D19 CONFIRMED sub-400** (prov yesterday: orrpb 217 / PSPC T00 422 — both superseded) |
| Témiscaming Dec 3 — finalized | 376 | — | — | D18 confirmed (stable) |
| Quinze release → into lake (m³/s) | **247.89** (T20) | ~248 | flat | Flat |
| Barrière 3-24 / Cabonga 3-62 (m³/s) | 0 / 6.36 | 0 / ~6 | unchanged | Barrière closed; no diversion state change |
| Mattawa level (m) | **152.26** (Dec 5) | 152.34 (Nov 28) | −8 cm (7-day) | Sharp −16 cm today from Dec 4 (152.42); declining after 4-day gradual rise |
| Pembroke level (m) | **111.07** (Dec 5) | — | −1 cm vs Dec 4 (111.08) | Direction only; essentially flat |

**Sub-400 streak status (W48 rollup anchor + DB-verified chain):**

| Day | Date | Flow (m³/s) | Status |
|---|---|---|---|
| D14 (W48 anchor) | Nov 29 | 373 (rollup-verified) / DB today **389** (further revision) | sub-400 either way |
| D15 | Nov 30 | 392 (DB final) | sub-400 |
| D16 | Dec 1 | 381 (DB final, stable) | sub-400 |
| D17 | Dec 2 | 366 (DB final, stable) | sub-400 |
| D18 | Dec 3 | 376 (DB final, stable) | sub-400 |
| D19 | Dec 4 | **387** (DB final; prov yesterday: orrpb 217/PSPC T00 422 — CONFIRMED today) | **D19 CONFIRMED sub-400** |
| D20 prov | Dec 5 | **414** (ORRPB+PSPC prov, consistent) | **UNKNOWN — above 400 provisionally; pending finalization** |

**Mid-valley ORRPB Dec 5 provisional flows (FAILED sanity check — data tables only):**

| Station | Dec 5 prov | Dec 4 final | Δ | Sanity check |
|---|---|---|---|---|
| Des Joachims | 556 | 401 | +38.7% | **FAILED** — Mattawa falling (−16 cm) contradicts upper inflow surge; des_joachims pool rising (+2 cm) contradicts elevated outflow; Dec 4 prov 617→final 401 (−35%) precedent; feasibility floor insufficient given Dec 4 experience |
| Otto Holden | 541 | 385 | +40.5% | **FAILED** — same basis; downstream pool (+17 cm at otto-holden level) passes, but mass balance fails |
| Chenaux | 538 | 531 | +1.3% | No flag — change <25% and <150 m³/s |
| Chats Falls | 563 | 641 | −12.2% | No flag — decrease |
| Britannia | 717 | 699 | +2.6% | No flag |
| Carillon ORRPB prov | 1,503 | 1,056 | +42.3% | Confirmed by HQ T19 real-time (1,426 m³/s) — PASS |

Des Joachims and Otto Holden provisional figures are reported here for reference only and excluded from TL;DR and plain language. Finalization expected tomorrow.

**Reservoir balance (Dec 4 T00 → Dec 5 T00):**

| Reservoir | Dec 4 (T00) | Dec 5 (T00) | Δ | Status |
|---|---|---|---|---|
| Baskatong | 219.11 m | **219.10 m** | −1 cm | Steady |
| Dozois | 341.90 m | **341.87 m** | **−3 cm** | **Falling** |
| Rapide-7 | 308.93 m | **308.91 m** | −2 cm | Steady |
| Quinze | 262.83 m | **262.82 m** | −1 cm | Steady |
| Kipawa | 268.85 m | **268.83 m** | −2 cm | Steady |
| Témiscaming (PSPC) | 178.59 m | **178.62 m** | +3 cm | Rising |
| Des Joachims | 152.18 m | **152.20 m** | +2 cm | Steady |
| Cabonga | 359.68 m | **359.70 m** | +2 cm | Steady |
| Mitchinamecus | 379.15 m | **379.15 m** | 0 cm | Steady |
| Kiamika | 266.45 m | **266.45 m** | 0 cm | Steady |
| Poisson Blanc | 200.83 m | **200.87 m** | +4 cm | Rising |
| Lady Evelyn | 288.82 m | **288.85 m** | +3 cm | Rising |
| Bark Lake (OPG) | 313.20 m | **313.18 m** | −2 cm | Steady |
| Timiskaming (WSC) | 178.55 m | **178.55 m** | 0 cm | Steady |

**Balance: 1 falling · 10 steady · 3 rising** (dozois −3 cm; timiskaming PSPC +3 cm, poisson_blanc +4 cm, lady_evelyn +3 cm). No reservoir rising >10 cm/day. No active retention posture signal. Rising reservoirs (Témiscaming, Poisson Blanc, Lady Evelyn) represent normal off-season refill patterns.

**Milestone bookkeeping (W48 rollup Nov 29 anchor + DB-verified chain):**

| Milestone | W48 close (Nov 29) | Nov 30 | Dec 1 | Dec 2 | Dec 3 | Dec 4 | **Dec 5** |
|---|---|---|---|---|---|---|---|
| Days since May 2 peak (2,741 m³/s) | 211 | 212 | 213 | 214 | 215 | 216 | **217** |
| Bryson amont above band (104.67 m) | 185 | 186 | 187 | 188 | 189 | 190 | **191** |
| §15.3.5.1 trigger INACTIVE | 188 | 189 | 190 | 191 | 192 | 193 | **194** |
| Sub-400 streak (Day) | D14 (373 final / DB 389) | D15 (392) | D16 (381) | D17 (366) | D18 (376) | **D19 (387 confirmed)** | **D20 prov (414 — above 400; unresolved)** |

---

## Carillon §15.3.5.1 directive check

*Source: `dam_levels?station_id=eq.1-3675` and `eq.1-2968` — cluster proxy HTTP 200 ✓, T20 UTC Dec 5.*

| Metric | Value | Threshold | Status |
|---|---|---|---|
| Hull dock (Gatineau, 1-3675) | **41.32 m** | 42.61 m servitude | **BELOW — trigger INACTIVE Day 194** (129 cm below trigger; −3 cm vs Dec 4) |
| Carillon amont (1-2968) | **41.11 m** | 40.08 m spring-flood ceiling (when Hull > 42.61) | Ceiling NOT in effect — trigger inactive |

§15.3.5.1 continuously inactive. Hull dock −3 cm from yesterday (41.35 → 41.32 m).

---

## Reservoir storage (latest_reservoir_readings)

*Source: cluster proxy `latest_reservoir_readings` and `reservoir_readings` HTTP 200 ✓ — T00 UTC Dec 5.*

| Reservoir | Dec 4 (T00) | Dec 5 (T00) | Δ | Note |
|---|---|---|---|---|
| Baskatong | 219.11 m | **219.10 m** | −1 cm | Steady |
| Témiscaming (PSPC) | 178.59 m | **178.62 m** | +3 cm | Rising (see Dec 5 prov outflow note) |
| Dozois | 341.90 m | **341.87 m** | −3 cm | Falling |
| Bark Lake (OPG) | 313.20 m | **313.18 m** | −2 cm | Steady |

No reservoir rising >10 cm/day. No active retention posture signal.

---

## ORRPB forecast (today vs yesterday)

*Source: `ottawariver.ca/conditions/?display=forecast` — HTTP 200 ✓. Last Update: 2026-12-01 3:16 PM EST (2026-12-01T20:16:00Z UTC). Next Update: 2026-12-08 4:00 PM EST (2026-12-08T21:00:00Z UTC). Cadence: weekly.*

**Unchanged from Dec 1 update.**

> *"Flows and water levels along the main stem of the Ottawa River are close to seasonal values for this time of year. Flows and levels are expected to remain fairly stable or slightly decrease over the coming week, depending on locations. At some locations, water levels are below navigational chart datums. See the SPECIAL FEATURE section on our Home Page for our summertime message."*

---

## Anomaly flags

1. **CORRECTION (mandatory): Dec 4 OPG mid-valley provisional artifacts → finals.** Des Joachims prov 617 → final **401** (−35%), Otto Holden prov 539 → final **385** (−29%), Chenaux prov 725 → final **531** (−27%). No dispatch event occurred Dec 4. The wave-in-transit Carillon forecast was retracted.
2. **CORRECTION (mandatory): Dec 4 Témiscaming prov 217 m³/s / PSPC T00 422 m³/s → final 387 m³/s. D19 CONFIRMED sub-400.** The unresolved status carried in yesterday's brief is now resolved.
3. **Dec 5 Témiscaming prov 414 m³/s** — first provisional above 400 since Nov 25. Consistent cross-check (ORRPB and PSPC agree). Subject to revision. D20 streak status unresolved.
4. **Dec 5 Des Joachims prov 556 (+38.7%) and Otto Holden prov 541 (+40.5%) — provisional, failed sanity check.** Excluded from TL;DR and plain language. Same failure mode as Dec 4 (prov 617→final 401). Reports in mid-valley table only, flagged provisional.
5. **Carillon HQ T19 real-time 1,426 m³/s** — +58% from yesterday T19 (900 m³/s). Confirmed hourly measurement. HQ winter generation dispatch; not a hydrological surge. Carillon amont flat (+1 cm). No flood implications.
6. **Bryson spill +25.5%:** 54.28 → 68.12 m³/s. Flagged >5%. Total release +3.8%; headpond flat. No threshold implications.
7. **Mattawa −16 cm one day** (152.42 → 152.26 m): notable single-day level drop after 4-day gradual rise. Upper-basin runoff declining; no dam operations connection.

No flood-risk implications at any point in the basin. Lac Coulonge etat 0, 97.0 cm below pre-alert. §15.3.5.1 trigger inactive Day 194.

---

## Notes

- **Day 217** since the May 2 freshet peak (2,741 m³/s).
- **Dec 4 provisional recap — recurrence of Aug 5 failure mode:** Dec 4 OPG mid-valley provisionals (read at ~22:00 UTC, 22 hours into the day) were 617/539/725 m³/s and finalized at 401/385/531. Revisions of 35–27%. The Aug 5 incident showed the same pattern. The feasibility floor argument ("22/24 × prov ≥ Dec 3 final") is insufficient — provisional daily means computed throughout the day can be systematically high and correct sharply upon midnight finalization. The only reliable defenses are: (a) the mass balance check (were upstream sources sufficient?), (b) the reservoir level consistency check (did pool levels move consistently?), and (c) the downstream response check. The Dec 4 brief failed all three in retrospect and should have flagged the claims as provisional-only. Today's Des Joachims and Otto Holden provisionals repeat the same pattern and have been held out of summary language.
- **Carillon dispatch:** HQ T19 real-time 1,426 m³/s is a confirmed hourly reading. December grid demand is a likely driver. The Carillon amont level is essentially flat (41.11 m), suggesting inflows to the headpond are roughly matching the elevated discharge, or the drawdown is gradual enough to be unmeasurable at daily resolution. This is not a signal of upstream hydrological stress.
- **Témiscaming Dec 5 prov 414 — level inconsistency note:** The Témiscaming headpond level rose 3 cm (178.59 → 178.62 m at T00). If outflow is 414 and Quinze inflow is 248, net outflow should be drawing the lake down unless lateral inflows (~166+ m³/s from direct watershed) are significant. The T00 snapshot for Dec 5 reflects midnight conditions; the full-day average outflow that finalizes may differ. The rising level is a mild flag against trusting the 414 provisional.
- **V3 posterior CSV stale:** anchors on asof 2026-06-07 (181 days stale). `freshet-forecast.json` regenerated without change. Human queue item (V3 CSV update) remains unresolved.
- **Pipeline: on main branch, clean.**
- **ORRPB next update Dec 8.** Weekly schedule (Dec 1 → Dec 8).

# Daily brief — 2026-12-10

*Generated automatically at 22:14 UTC. See `freshet-public/docs/analysis/Freshet_2026_Complete_Summary.md` for project context.*

*Data sources: cluster proxy (`freshet.xgrunt.com/history/`) HTTP 200 ✓. ORRPB conditions/forecast HTTP 200 ✓ (unchanged from Dec 8; next update Dec 15). Vigilance 1195: proxy ingest T21 UTC Dec 10 fresh. V3 posterior: ran successfully (exit 0; anchors on asof 2026-06-07 — 186 days stale, unchanged — W50 human-queue item #5 unresolved).*

---

## In plain language

### Upstream — the upper basin

Water draining from Lake Témiscaming — the upper anchor of the Ottawa River system — finalized December 9 at 419 cubic metres per second, down 40 from the provisional figure of 459 in yesterday's brief but within the normal day-end revision range, so no correction is required. That confirms the fourth straight day above 400 m³/s, following a three-week stretch of lower flows that ended December 6. Today's provisional reading is 470 m³/s, continuing the modest upward trend, though December provisional figures routinely revise slightly lower at close of day. These are entirely normal late-autumn flows.

Reservoir levels across the basin are stable, with Des Joachims pool ticking down 4 centimetres overnight while most others hold flat or rise slightly. This is routine off-season dispatch behaviour. No reservoir is rising fast enough to suggest active basin-wide retention.

### At the property — Lac Coulonge / Mansfield

The gauge at Fort-Coulonge, which measures water levels at the property reach, read 106.14 metres at 9 PM Eastern time — up about 2 centimetres from the same hour yesterday, and sitting more than 85 centimetres below the pre-alert level and more than 135 centimetres below the minor-flood threshold. The property is in a fully normal off-season state.

The dam pond at the Bryson Generating Station — well downstream along the lake's south outlet, reached only after the lake narrows and winds a fair distance, not visible from or adjacent to the Mansfield properties — is in its fourth consecutive day of routing the majority of its release through the spillway rather than the turbines: about 71% is going through the spillway. The dam pond level held flat overnight. This posture is not causing elevated river levels at the property reach.

---

## TL;DR

**Dec 9 retro: Témiscaming prov 459 → final 419 m³/s (−40 m³/s, within 50 m³/s band; no correction; D4 above-400 confirmed).**

**Day 222.** Lac Coulonge T21 **106.142 m** (+2.4 cm vs T21 Dec 9 106.118 m; etat 0, 85.8 cm below pre-alert). Bryson T19: total **445.33 m³/s** (+2.2%), turbined **127.65** (−0.1%), spilled **317.68** (+3.2%), spill share **71.3%** (D4 spill posture). Headpond T20 **105.58 m** (0 cm; D196 above band, 91 cm above ceiling). Carillon HQ T19 **1316.29 m³/s** (0% spill); ORRPB Dec 10 prov 1376 m³/s (down from Dec 9 final 1642; provisional, confirmed lower by HQ hourly). Hull T20 **41.40 m** (INACTIVE D199). Carillon amont T20 **41.12 m**. Témiscaming PSPC Dec 10 prov **470 m³/s** (Dec 9 final 419, D4 above-400). Mattawa Dec 10 prov **152.48 m** (+3 cm vs Dec 9 final 152.45 — treat as provisional per T00 artifact pattern). Pembroke Dec 10 **111.15 m** (−2 cm). Reservoir balance: **1 falling · 11 steady · 2 rising**. ORRPB forecast **unchanged from Dec 8** (next update Dec 15).

---

## Lac Coulonge (the property gauge, Vigilance 1195)

*Source: proxy `river_readings` station 1195 T21 UTC Dec 10 (PRIMARY).*

| Metric | Value |
|---|---|
| Current level (Vigilance T21 UTC Dec 10) | **106.142 m** |
| 24h delta (T21 Dec 10 vs T21 Dec 9 106.118 m) | **+2.4 cm** |
| Flood state | **etat 0 — fully normal** |
| Distance to pre-alert (107.00 m) | 85.8 cm below |
| Distance to minor flood (107.50 m) | 135.8 cm below |

---

## Bryson operating posture (HQ open-data)

*Source: `dam_releases?site_id=eq.3-46` + `dam_levels?station_id=eq.1-2964/1-2965`. Today: T19/T20 UTC Dec 10. Yesterday: T19/T20 UTC Dec 9 (from Dec 9 brief).*

| Metric | Today (T19/T20 Dec 10) | Yesterday (T19/T20 Dec 9) | Δ |
|---|---|---|---|
| Total release (m³/s) | **445.33** | 435.63 | +9.70 (+2.2%) |
| Turbined (m³/s) | **127.65** | 127.77 | −0.12 (−0.1%) |
| Spilled (m³/s) | **317.68** | 307.86 | +9.82 (+3.2%) |
| Spill share (%) | **71.3%** | 70.7% | +0.6 pp |
| Headpond / amont (m) | **105.58** (T20) | 105.58 (T20 Dec 9) | 0 cm |
| Tailwater / aval (m) | **87.23** (T20) | 87.22 (T20 Dec 9) | +1 cm |
| Δh (head differential, m) | **18.35** | 18.36 | −1 cm |

No change >5% in any metric. Headpond 105.58 m — 91 cm above the 104.67 m band ceiling. Day 196 above operating band. Day 4 of predominantly-spill posture (71% through spillway). No new step-change in posture.

---

## Main-stem cascade (HQ centrales, m³/s total release)

*Source: `latest_dam_releases` T19–T20 UTC Dec 10.*

| Site | Total (m³/s) | Spill % |
|---|---|---|
| Première-Chute (3-33) | **282.89** | 0% |
| Quinze (3-31) | **278.55** | 0.4% (1.02 m³/s) |
| Îles (3-32) | **280.41** | 0% |
| Rapide-2 (3-29) | **252.22** | 0% |
| Rapide-7 (3-28) | **157.61** | 0% |
| Bryson (3-46) | **445.33** | **71.3%** (D4 spill posture) |
| Paugan — Gatineau R. (3-65) | **212.43** | 0% |
| Rapides-Farmers — Gatineau mouth (3-67) | **227.63** | 0% |
| **Carillon — basin terminal (3-60)** | **1316.29** (HQ T19; prov) | 0% |

Carillon Dec 10 prov (ORRPB): 1376 m³/s, down from Dec 9 final 1642 m³/s (−266 m³/s, −16.2%). This decrease is confirmed by the HQ T19 hourly reading of 1316 m³/s. Feasibility floor at h=19: (19/24)×1376 = 1089 m³/s, clearly below Dec 9 final. Dispatch reduction, not an artifact. Figure remains provisional pending end-of-day finalization.

---

## Upper basin watch (Témiscaming + mid-valley)

*Sources: `orrpb_river_flows` (temiscaming); `reservoir_readings` (timiskaming PSPC cross-check); `orrpb_river_levels` (mattawa, pembroke). All cluster proxy HTTP 200 ✓.*

| Metric | Today / Latest | 7 d ago (Dec 3) | Δ | Milestone / Note |
|---|---|---|---|---|
| Témiscaming Dec 10 — PSPC prov | **470 m³/s** | 381 (Dec 3 final) | +89 | Prov; +51 m³/s vs Dec 9 final (+12.2%) — below 25%/150 m³/s thresholds; no sanity check required |
| Témiscaming Dec 9 — FINALIZED | **419 m³/s** | — | — | D4 above-400 confirmed. Prov was 459; final 419 (−40 m³/s, within 50 m³/s band). |
| Témiscaming — PSPC/ORRPB cross-check | PSPC 470 / ORRPB Dec 10 prov 470 | — | — | Exact match; no discrepancy |
| Quinze release → into lake (m³/s) | **278.55** (T19) | ~251 | +28 | Slight uptick from Dec 9's 250.94 |
| Barrière 3-24 / Cabonga 3-62 (m³/s) | 0 / 6.37 | 0 / ~6 | unchanged | Barrière closed; no diversion state change |
| Mattawa level (m) | **152.48** (Dec 10, prov) | 152.18 (Dec 3) | +30 cm (7-day, prov) | Dec 9 final 152.45; Dec 10 prov +3 cm vs Dec 9 final. Treat as provisional per T00 artifact pattern (W41–W50 documented). Direction consistent with upstream. |
| Pembroke level (m) | **111.15** (Dec 10) | 111.12 (Dec 3) | +3 cm (7-day) | Dec 9: 111.17; Dec 10: −2 cm (slight decline; noise range) |

**Dec 9 Témiscaming retro-check (mandatory):**

| Metric | Dec 9 prov (yesterday's brief) | Dec 9 final (DB) | Δ | Verdict |
|---|---|---|---|---|
| Témiscaming PSPC | 459 m³/s | **419 m³/s** | −40 m³/s | **CONFIRMED** (within 50 m³/s band; D4 above-400 unaffected) |

**Dec 9 Mattawa retro-check (mandatory):**

| Metric | Dec 9 prov (yesterday's brief) | Dec 9 final (DB) | Δ | Verdict |
|---|---|---|---|---|
| Mattawa T00 | 152.52 m (held as provisional) | **152.45 m** | −7 cm | **Artifact** (brief correctly held provisional; actual Dec 8→9 change was +4 cm, 152.41→152.45 m — direction confirmed consistent with upstream). |

**Sub-400 streak close (fully confirmed) + above-400 extension:**

| Day | Date | Flow (m³/s) | Status |
|---|---|---|---|
| D21 | Dec 6 | 375 (DB final) | LAST sub-400 day |
| D22 | Dec 7 | 407 (DB final) | above 400 |
| D23 | Dec 8 | 419 (DB final) | above 400 |
| D24 | Dec 9 | 419 (DB final; prov 459→final 419, −40 m³/s, within band) | above 400 |
| D25 prov | Dec 10 | 470 (PSPC prov) | above 400 (prov) |

**Reservoir balance (Dec 9 T00 → Dec 10 T00):**

| Reservoir | Dec 9 (T00) | Dec 10 (T00) | Δ | Status |
|---|---|---|---|---|
| Baskatong | 219.10 m | **219.10 m** | 0 cm | Steady |
| Dozois | 341.88 m | **341.88 m** | 0 cm | Steady |
| Rapide-7 | 308.97 m | **308.98 m** | +1 cm | Steady |
| Quinze | 262.90 m | **262.93 m** | +3 cm | Rising |
| Kipawa | 268.86 m | **268.87 m** | +1 cm | Steady |
| Témiscaming (PSPC) | 178.70 m | **178.71 m** | +1 cm | Steady |
| Timiskaming (WSC) | 178.68 m | **178.69 m** | +1 cm | Steady |
| Des Joachims | 152.21 m | **152.17 m** | −4 cm | Falling |
| Cabonga | 359.72 m | **359.72 m** | 0 cm | Steady |
| Mitchinamecus | 379.15 m | **379.14 m** | −1 cm | Steady |
| Kiamika | 266.48 m | **266.49 m** | +1 cm | Steady |
| Lady Evelyn | 288.81 m | **288.82 m** | +1 cm | Steady |
| Bark Lake (OPG) | 313.07 m | **313.06 m** | −1 cm | Steady |
| Poisson Blanc | 201.12 m | **201.16 m** | +4 cm | Rising |

**Balance: 1 falling · 11 steady · 2 rising** (Des Joachims −4 cm; Quinze +3, Poisson Blanc +4). No reservoir rising >10 cm/day. No active retention posture signal. Rising reservoirs (Quinze, Poisson Blanc) are consistent with moderate inflows; normal off-season posture.

**Milestone bookkeeping (W49 rollup Dec 6 anchor + DB-verified extension):**

| Milestone | W49 anchor (Dec 6) | Dec 7 | Dec 8 | Dec 9 | **Dec 10** |
|---|---|---|---|---|---|
| Days since May 2 peak (2,741 m³/s) | 218 | 219 | 220 | 221 | **222** |
| Bryson amont above band (104.67 m) | 192 | 193 | 194 | 195 | **196** |
| §15.3.5.1 trigger INACTIVE | 195 | 196 | 197 | 198 | **199** |
| Sub-400 streak | D21 (375 final) — LAST day | D22 final 407 | D23 final 419 | D24 final 419 | — (streak closed D21; now D4→D5 prov above-400) |

---

## Carillon §15.3.5.1 directive check

*Source: `dam_levels?station_id=eq.1-3675` and `eq.1-2968` — cluster proxy HTTP 200 ✓, T20 UTC Dec 10.*

| Metric | Value | Threshold | Status |
|---|---|---|---|
| Hull dock (Gatineau, 1-3675) | **41.40 m** | 42.61 m servitude | **BELOW — trigger INACTIVE Day 199** (121 cm below trigger; +3 cm vs Dec 9 T20 41.37 m) |
| Carillon amont (1-2968) | **41.12 m** | 40.08 m spring-flood ceiling (when Hull > 42.61) | Ceiling NOT in effect — trigger inactive |

§15.3.5.1 continuously inactive. Carillon amont T20 41.12 m — equal to Dec 9 T19 (41.12 m); recovered from the Dec 9 T20 drawdown low of 40.94 m. Pool refilling overnight as dispatch reduced. Ceiling not in effect while Hull is inactive.

---

## Reservoir storage (latest_reservoir_readings)

*Source: cluster proxy `reservoir_readings` HTTP 200 ✓ — T00 UTC Dec 10.*

| Reservoir | Dec 9 (T00) | Dec 10 (T00) | Δ | Note |
|---|---|---|---|---|
| Baskatong | 219.10 m | **219.10 m** | 0 cm | Steady |
| Témiscaming (PSPC) | 178.70 m | **178.71 m** | +1 cm | Slight net inflow |
| Dozois | 341.88 m | **341.88 m** | 0 cm | Steady |
| Bark Lake (OPG) | 313.07 m | **313.06 m** | −1 cm | Steady |

No reservoir rising >10 cm/day. No active retention posture signal.

---

## ORRPB forecast (today vs yesterday)

*Source: `ottawariver.ca/conditions/?display=forecast` — HTTP 200 ✓. Last Update: 2026-12-08 3:08 PM EST (2026-12-08T20:08:00Z). Next Update: 2026-12-15 4:00 PM EST (2026-12-15T21:00:00Z). Cadence: weekly.*

**Unchanged from Dec 9 / Dec 8 update.** Forecast text:

> *"Flows and water levels along the main stem of the Ottawa River are below average at most locations for this time of year. Flows and levels are expected to remain fairly stable over the coming week."*

No new flood-risk language; stable outlook through Dec 15.

---

## Anomaly flags

1. **Bryson Day 4 spill posture** (71.3% spill). Ongoing status, no step-change. Total release +2.2% from Dec 9 T19 — below 5% threshold.

2. **§15.3.5.1 trigger inactive Day 199; Bryson amont above band Day 196.** Ongoing status.

None have flood-risk implications. Lac Coulonge etat 0, 85.8 cm below pre-alert.

---

## Notes

- **Day 222** since the May 2 freshet peak (2,741 m³/s).
- **Dec 9 Témiscaming final 419 m³/s:** prov 459 → final 419 (−40 m³/s, within 50 m³/s band; CONFIRMED per rules). D4 above-400 unaffected.
- **Dec 9 Mattawa final 152.45 m:** prov 152.52 → final 152.45 (brief correctly held provisional; actual Dec 8→9 change +4 cm). Recurring T00 artifact pattern continues (W41–W50).
- **Mattawa Dec 10 prov (152.48 m):** +3 cm vs Dec 9 final 152.45. Direction consistent with upstream (Témiscaming 419→470 prov). Treat as provisional per T00 artifact.
- **Carillon Dec 10 dispatch reduction:** HQ T19 1316 m³/s vs Dec 9 T19 1611 m³/s (−295 m³/s). ORRPB prov 1376 vs Dec 9 final 1642 (−266 m³/s, −16.2%). Feasibility floor at h=19: 1089 m³/s — confirmed genuine reduction, not a provisional artifact. Carillon amont pool recovered from Dec 9 T20 drawdown low (40.94→41.12 m) as dispatch eased overnight.
- **Carillon Dec 9 retro:** ORRPB Dec 9 final 1642 m³/s; Dec 9 prov from brief was 1631 (ORRPB). Final 1642 is +11 m³/s above prov — CONFIRMED within band.
- **V3 posterior CSV stale (186 days at Dec 10 — W50; sixth-week item unresolved).** `freshet-forecast.json` regenerated (exit 0); thresholds remain at 1.0 (reflects June 7 level 106.24 m which was well past minor flood). Result is mechanically correct for the stale anchor date but uninformative at current levels. Human queue item #5.
- **Pipeline:** Dec 10 is episode 14 (detached-HEAD pattern resolved at session start via fast-forward; counting 14+ episodes per W49 tracking).

# Daily brief — 2026-12-09

*Generated automatically at 22:08 UTC. See `freshet-public/docs/analysis/Freshet_2026_Complete_Summary.md` for project context.*

*Data sources: cluster proxy (`freshet.xgrunt.com/history/`) HTTP 200 ✓. ORRPB conditions/forecast HTTP 200 ✓ (unchanged from Dec 8; next update Dec 15). Vigilance 1195: proxy ingest T21 UTC Dec 9 fresh. V3 posterior: ran successfully (exit 0; anchors on asof 2026-06-07 — 185 days stale, unchanged — W50 human-queue item #5 unresolved).*

---

## In plain language

### Upstream — the upper basin

The Lake Témiscaming outflow — measured where Lake Témiscaming drains south into the regulated Ottawa River — finalized December 8 at 419 cubic metres per second, slightly below yesterday's provisional figure of 473. The revision of 54 m³/s is outside our normal confirmation band, but the direction is unambiguous: flows have been solidly above 400 m³/s for three days now, confirming the 21-day sub-400 trough that ended December 6. Today's provisional reading is 459 m³/s, continuing the modest upward drift. These are entirely normal late-autumn flows — the basin is winding down from the spring and not signalling any early-winter concern.

Reservoir levels across the basin remain mostly steady, with a handful ticking up slightly. This is expected off-season behaviour: operators are gradually refilling storage that was used during the spring and summer dispatch. No reservoir gained more than 6 centimetres overnight, and no large-scale retention event is underway.

### At the property — Lac Coulonge / Mansfield

The gauge at Fort-Coulonge, which measures water levels at the property reach, read 106.12 metres late this evening — up about 5 centimetres from yesterday, and sitting 88 centimetres below the pre-alert level and more than 138 centimetres below the minor-flood threshold. The property is in a fully normal off-season state and there is no flood signal anywhere in the basin's current data.

The dam pond at the Bryson Generating Station — well downstream along the lake's south outlet, reached only after the lake narrows and winds a fair distance, not visible from or adjacent to the Mansfield properties — is in its third consecutive day of running predominantly through the spillway rather than the turbines: about 71% of total release is going through the spillway. The dam pond level held essentially flat overnight (+1 centimetre). This posture is not causing elevated river levels at the property reach.

---

## TL;DR

**CORRECTION (Dec 8 prov 473 → final 419 m³/s, −54 m³/s, REVISED — outside 50 m³/s band; direction confirmed above 400, sub-400 streak close at D21 unaffected).**

**Day 221.** Lac Coulonge T21 **106.118 m** (+4.7 cm vs T22 Dec 8 106.071 m; etat 0, 88.2 cm below pre-alert). Bryson T19: total **435.63 m³/s** (+4.9%), turbined **127.77** (+5.0% ⚠ borderline), spilled **307.86** (+4.9%), spill share **70.7%** (D3 spill posture). Headpond T20 **105.58 m** (+1 cm; D195 above band, 91 cm above ceiling). Carillon HQ T19 **1611.57 m³/s** (0% spill); ORRPB Dec 9 prov 1631 m³/s. Hull T20 **41.37 m** (INACTIVE D198). Témiscaming PSPC Dec 9 prov **459 m³/s** (Dec 8 final 419, D3 above-400). Mattawa Dec 9 (prov) **152.52 m** (+11 cm vs Dec 8 final 152.41 — treat as provisional per documented T00 artifact pattern; direction consistent with upstream). Pembroke **111.14 m** (−3 cm). Reservoir balance: **1 falling · 10 steady · 3 rising**. ORRPB forecast **unchanged from Dec 8** (next update Dec 15).

---

## Lac Coulonge (the property gauge, Vigilance 1195)

*Source: proxy `river_readings` station 1195 T21 UTC Dec 9 (PRIMARY).*

| Metric | Value |
|---|---|
| Current level (Vigilance T21 UTC Dec 9) | **106.118 m** |
| 24h delta (T21 Dec 9 vs T22 Dec 8 106.071 m) | **+4.7 cm** |
| Flood state | **etat 0 — fully normal** |
| Distance to pre-alert (107.00 m) | 88.2 cm below |
| Distance to minor flood (107.50 m) | 138.2 cm below |

---

## Bryson operating posture (HQ open-data)

*Source: `dam_releases?site_id=eq.3-46` + `dam_levels?station_id=eq.1-2964/1-2965`. Today: T19/T20 UTC Dec 9. Yesterday: T21 UTC Dec 8.*

| Metric | Today (T19/T20 Dec 9) | Yesterday (T21 Dec 8) | Δ |
|---|---|---|---|
| Total release (m³/s) | **435.63** | 415.32 | +20.31 (+4.9%) |
| Turbined (m³/s) | **127.77** | 121.73 | +6.04 (**+5.0%** ⚠ borderline) |
| Spilled (m³/s) | **307.86** | 293.59 | +14.27 (+4.9%) |
| Spill share (%) | **70.7%** | 70.7% | 0 pp |
| Headpond / amont (m) | **105.58** (T20) | 105.57 (T21 Dec 8) | +1 cm |
| Tailwater / aval (m) | **87.22** (T20) | 87.11 (T21 Dec 8) | +11 cm |
| Δh (head differential, m) | **18.36** | 18.46 | −10 cm |

Headpond 105.58 m — 91 cm above the 104.67 m band ceiling. Day 195 above operating band. Day 3 of predominantly-spill posture (71% through spillway). Turbined +5.0% is borderline at the 5% flag threshold; total and spilled changes are just under (+4.9%). Tailwater rose +11 cm while headpond held flat, narrowing the head differential by 10 cm. This may reflect Carillon drawdown propagating upstream. No new step-change in posture.

---

## Main-stem cascade (HQ centrales, m³/s total release)

*Source: `latest_dam_releases` T19–T20 UTC Dec 9.*

| Site | Total (m³/s) | Spill % |
|---|---|---|
| Première-Chute (3-33) | **269.79** | 0% |
| Quinze (3-31) | **250.94** | 0.4% (1.02 m³/s) |
| Îles (3-32) | **262.93** | 0% |
| Rapide-2 (3-29) | **252.73** | 0% |
| Rapide-7 (3-28) | **159.44** | 0% |
| Bryson (3-46) | **435.63** | **70.7%** (D3 spill posture) |
| Paugan — Gatineau R. (3-65) | **136.31** | **0%** (ended spilling; Dec 8 T18 had 29.41 m³/s spill) |
| Rapides-Farmers — Gatineau mouth (3-67) | **208.52** | 0% |
| **Carillon — basin terminal (3-60)** | **1611.57** (HQ T19) | 0% |

Paugan returned to 0% spill at T20 (earlier T18 still showed 29.41 m³/s). The brief Dec 8 spilling on the Gatineau arm has ended. ORRPB Carillon Dec 9 prov 1631 m³/s — consistent with HQ T19 1611.57 (no sanity-check flag; δ vs Dec 8 final 1483 is +148 m³/s / +10%, under 25% and under 150 m³/s threshold).

---

## Upper basin watch (Témiscaming + mid-valley)

*Sources: `orrpb_river_flows` (temiscaming); `reservoir_readings` (timiskaming PSPC cross-check); `orrpb_river_levels` (mattawa, pembroke). All cluster proxy HTTP 200 ✓.*

| Metric | Today / Latest | 7 d ago (Dec 2) | Δ | Milestone / Note |
|---|---|---|---|---|
| Témiscaming Dec 9 — PSPC prov | **459 m³/s** | 374 (Dec 2 final) | +85 | Prov; <25% and <150 m³/s — no sanity check required |
| Témiscaming Dec 8 — FINALIZED | **419 m³/s** | — | — | D3 above-400 confirmed. Prov was 473; final 419 (−54 m³/s REVISED). |
| Témiscaming — PSPC/WSC cross-check | PSPC 459 / WSC 178.70 m (Dec 9 T00, +2 cm) | — | — | No discrepancy flag |
| Quinze release → into lake (m³/s) | **250.94** (T19) | ~374 | flat week | Flat |
| Barrière 3-24 / Cabonga 3-62 (m³/s) | 0 / 6.37 | 0 / ~6 | unchanged | Barrière closed; no diversion state change |
| Mattawa level (m) | **152.52** (Dec 9, prov) | 152.32 (Dec 2) | +20 cm (7-day) | Dec 8 final 152.41; Dec 9 prov +11 cm vs Dec 8 final. Treat as provisional per T00 artifact pattern (W41–W49 documented). Direction consistent with upstream. |
| Pembroke level (m) | **111.14** (Dec 9) | 111.12 (Dec 2) | +2 cm (7-day) | Dec 8: 111.17; Dec 9: −3 cm (slight decline; noise range) |

**Dec 8 Témiscaming retro-check (mandatory):**

| Metric | Dec 8 prov (yesterday's brief) | Dec 8 final (DB) | Δ | Verdict |
|---|---|---|---|---|
| Témiscaming PSPC | 473 m³/s | **419 m³/s** | −54 m³/s | **REVISED** (outside 50 m³/s band; valid partial-day mean confirmed above 400; sub-400 streak close at D21 unaffected) |

**Dec 8 Mattawa retro-check (mandatory):**

| Metric | Dec 8 prov (yesterday's brief) | Dec 8 final (DB) | Δ | Verdict |
|---|---|---|---|---|
| Mattawa T00 | 152.33 m (noted as provisional/uncertain) | **152.41 m** | +8 cm | **Artifact** (brief correctly held provisional; direction "uncertain" call was correct — actual Dec 7→8 change was +3 cm, not −9 cm). No correction required; hold-out was appropriate. |

**Sub-400 streak close (fully confirmed):**

| Day | Date | Flow (m³/s) | Status |
|---|---|---|---|
| D21 | Dec 6 | **375 (DB final)** | **LAST sub-400 day** |
| D22 | Dec 7 | 407 (DB final; prev brief stated 417, further DB revision −10 m³/s — within confirmed range) | above 400 |
| D23 | Dec 8 | 419 (DB final; prov 473 → REVISED) | above 400 |
| D24 prov | Dec 9 | 459 (PSPC prov) | above 400 (prov) |

**Reservoir balance (Dec 8 T00 → Dec 9 T00):**

| Reservoir | Dec 8 (T00) | Dec 9 (T00) | Δ | Status |
|---|---|---|---|---|
| Baskatong | 219.09 m | **219.11 m** | +2 cm | Steady |
| Dozois | 341.87 m | **341.87 m** | 0 cm | Steady |
| Rapide-7 | 308.95 m | **308.97 m** | +2 cm | Steady |
| Quinze | 262.87 m | **262.90 m** | +3 cm | Rising |
| Kipawa | 268.86 m | **268.86 m** | 0 cm | Steady |
| Témiscaming (PSPC) | 178.68 m | **178.70 m** | +2 cm | Steady |
| Timiskaming (WSC) | 178.65 m | **178.67 m** | +2 cm | Steady |
| Des Joachims | 152.16 m | **152.22 m** | +6 cm | Rising |
| Cabonga | 359.72 m | **359.72 m** | 0 cm | Steady |
| Mitchinamecus | 379.15 m | **379.14 m** | −1 cm | Steady |
| Kiamika | 266.47 m | **266.48 m** | +1 cm | Steady |
| Lady Evelyn | 288.85 m | **288.80 m** | −5 cm | Falling |
| Bark Lake (OPG) | 313.09 m | **313.08 m** | −1 cm | Steady |
| Poisson Blanc | 201.06 m | **201.12 m** | +6 cm | Rising |

**Balance: 1 falling · 10 steady · 3 rising** (Lady Evelyn −5; Des Joachims +6, Quinze +3, Poisson Blanc +6). No reservoir rising >10 cm/day. No active retention posture signal. Rising reservoirs (Des Joachims, Quinze) are consistent with moderate inflows; Poisson Blanc +6 cm is on the lower Gatineau arm. Normal off-season posture.

**Milestone bookkeeping (W49 rollup Dec 6 anchor + DB-verified extension):**

| Milestone | W49 anchor (Dec 6) | Dec 7 | Dec 8 | **Dec 9** |
|---|---|---|---|---|
| Days since May 2 peak (2,741 m³/s) | 218 | 219 | 220 | **221** |
| Bryson amont above band (104.67 m) | 192 | 193 | 194 | **195** |
| §15.3.5.1 trigger INACTIVE | 195 | 196 | 197 | **198** |
| Sub-400 streak | D21 (375 final) — LAST day | D22 final 407 | D23 final 419 | — (streak closed D21; now D3 above-400) |

---

## Carillon §15.3.5.1 directive check

*Source: `dam_levels?station_id=eq.1-3675` and `eq.1-2968` — cluster proxy HTTP 200 ✓, T20 UTC Dec 9.*

| Metric | Value | Threshold | Status |
|---|---|---|---|
| Hull dock (Gatineau, 1-3675) | **41.37 m** | 42.61 m servitude | **BELOW — trigger INACTIVE Day 198** (124 cm below trigger; flat vs Dec 8 T20 41.37 m) |
| Carillon amont (1-2968) | **40.94 m** | 40.08 m spring-flood ceiling (when Hull > 42.61) | Ceiling NOT in effect — trigger inactive |

§15.3.5.1 continuously inactive. Carillon amont T20 40.94 m — an 18 cm drop from T19 (41.12 m), −14 cm from Dec 8 T20 (41.08 m). The hourly drop is likely a dispatch-driven pool drawdown (Carillon releasing 1611 m³/s HQ T19). Still 86 cm above the 40.08 m spring-flood ceiling; ceiling not in effect while Hull is inactive.

---

## Reservoir storage (latest_reservoir_readings)

*Source: cluster proxy `reservoir_readings` HTTP 200 ✓ — T00 UTC Dec 9.*

| Reservoir | Dec 8 (T00) | Dec 9 (T00) | Δ | Note |
|---|---|---|---|---|
| Baskatong | 219.09 m | **219.11 m** | +2 cm | Steady |
| Témiscaming (PSPC) | 178.68 m | **178.70 m** | +2 cm | Slight net inflow |
| Dozois | 341.87 m | **341.87 m** | 0 cm | Steady |
| Bark Lake (OPG) | 313.09 m | **313.08 m** | −1 cm | Steady (marginal) |

No reservoir rising >10 cm/day. No active retention posture signal.

---

## ORRPB forecast (today vs yesterday)

*Source: `ottawariver.ca/conditions/?display=forecast` — HTTP 200 ✓. Last Update: 2026-12-08 3:08 PM EST (2026-12-08T20:08:00Z). Next Update: 2026-12-15 4:00 PM EST (2026-12-15T21:00:00Z). Cadence: weekly.*

**Unchanged from Dec 8.** Forecast text:

> *"Flows and water levels along the main stem of the Ottawa River are below average at most locations for this time of year. Flows and levels are expected to remain fairly stable over the coming week."*

No new flood-risk language; stable outlook through Dec 15.

---

## Anomaly flags

1. **CORRECTION (mandatory): Dec 8 Témiscaming prov 473 → final 419 m³/s.** REVISED (−54 m³/s, outside 50 m³/s band). Direction confirmed above 400; sub-400 streak close at D21 (Nov 16–Dec 6) unaffected. D3 above-400 continues.

2. **Bryson Day 3 spill posture** (70.7% spill; turbined +5.0% borderline). Ongoing status, not a new step-change. Watch for posture resolution.

3. **Paugan Gatineau spill ended** (T20: 0% today, after Dec 8 T18 29.41 m³/s). The brief Dec 8 Paugan spill event resolved within roughly 24 hours. No flood implications.

None of items 1–3 have flood-risk implications. Lac Coulonge etat 0, 88.2 cm below pre-alert. §15.3.5.1 trigger inactive Day 198.

---

## Notes

- **Day 221** since the May 2 freshet peak (2,741 m³/s).
- **Dec 7 Témiscaming DB revision:** Dec 8 brief stated Dec 7 final 417 m³/s; today's DB shows 407 m³/s (−10 m³/s further revision, within confirmed range). Both above 400; no impact on streak accounting.
- **Dec 8 Mattawa T00 artifact confirmed:** prov 152.33 m → final 152.41 m (+8 cm from prov). Brief correctly held it as provisional and uncertain. Actual Dec 7→8 change: +3 cm (152.38→152.41 m). Recurring pattern continues (W41–W50).
- **Mattawa Dec 9 prov (152.52 m):** +11 cm vs Dec 8 final 152.41. Direction is consistent with upstream Témiscaming flows rising (407→419→459 m³/s), but T00 Mattawa values are systematically unreliable. Report in table as provisional.
- **Carillon amont T20 drop (40.94 from T19 41.12):** 18 cm in one hour. HQ real-time hourly variation; Carillon is dispatching 1611 m³/s. Pool is drawing down. No threshold implications while Hull inactive.
- **V3 posterior CSV stale (185 days at Dec 9 — W50; fifth-week item unresolved).** `freshet-forecast.json` regenerated (exit 0); thresholds remain at 1.0 (reflects June 7 level 106.24 m which was well past minor flood). Result is mechanically correct for the stale anchor date but uninformative at current levels. Human queue item #5.
- **Paugan Dec 8 spill (109 m³/s / 32%) duration:** approximately T18–T18 (a few hours), ending by T20 Dec 9. Brief dispatch peak on the Gatineau arm; no recurrence expected unless dispatch pattern repeats.
- **Pipeline:** clean session (main branch, no detached HEAD at session start, resolved via fetch+fast-forward at run start — W49 episode tracking: now 13+ episodes; Dec 9 is episode 13).

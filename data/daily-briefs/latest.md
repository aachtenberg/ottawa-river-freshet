# Daily brief — 2026-12-12

*Generated automatically at 23:00 UTC. See `freshet-public/docs/analysis/Freshet_2026_Complete_Summary.md` for project context.*

*Data sources: cluster proxy (`freshet.xgrunt.com/history/`) HTTP 200 ✓. ORRPB forecast HTTP 200 ✓ (unchanged from Dec 8; next update Dec 15). Vigilance 1195: proxy ingest T21 UTC Dec 12 fresh. V3 posterior: ran successfully (exit 0; anchors on asof 2026-06-07 — 188 days stale, unchanged — W50 human-queue item #5 unresolved).*

---

## In plain language

### Upstream — the upper basin

Water draining from Lake Témiscaming finalized December 11 at 455 cubic metres per second — down 44 from yesterday's provisional figure of 499, which is within the typical day-end revision range. That is the fifth straight day that flows have held above 400 m³/s. Today's provisional reading is 519 m³/s, continuing the modest upward trend, though the December T00 artifact pattern means the final will likely land a little lower. These remain routine late-autumn flows.

Reservoir levels across the basin are essentially flat. The reservoirs that were modestly rising yesterday — Lake Témiscaming, Quinze, Poisson Blanc — have all settled back into the steady band overnight, well within normal off-season variation. Mattawa river levels ticked down 4 centimetres today (provisional, treat cautiously), while the mid-valley river level at Pembroke rose 1 centimetre — both changes are in the noise range.

### At the property — Lac Coulonge / Mansfield

The gauge at Fort-Coulonge, which measures water levels at the property reach, read 106.21 metres at 5 PM Eastern time — up about 5 to 6 centimetres from the same hour Thursday. The property is sitting nearly 79 centimetres below the pre-alert level and more than 128 centimetres below the minor-flood threshold. Fully normal off-season conditions.

The dam pond at the Bryson Generating Station — well downstream along the lake's south outlet, reached only after the lake narrows and winds a fair distance, not visible from or adjacent to the Mansfield properties — is operating in the same predominantly-turbine mode established earlier this week. Total discharge ticked up slightly, with operators routing a little more water through the spillway (+11 m³/s), though the turbines remain dominant at around two-thirds of total flow. No flood-risk implications.

---

## TL;DR

**Dec 11 retros: Témiscaming prov 499 → final 455 m³/s (−44 m³/s, within 50 m³/s band; D5 above-400 confirmed; no correction). Carillon prov 1934 (correctly held out of summary) → final 1546 m³/s (brief handling confirmed correct). Mattawa prov 152.46 → final 152.45 m (clean, no ARTIFACT).**

**Day 224.** Steady state. Lac Coulonge T21 **106.213 m** (+5.5 cm vs T18 Dec 11, best 27h match; etat 0, 78.7 cm below pre-alert). Bryson spill share 31.9% → **33.6%** (+10.97 m³/s, +7.9% — 5% threshold crossed; minor dispatch adjustment, posture unchanged). Headpond **105.58 m** (D198 above band). Hull **41.38 m** INACTIVE D201. Carillon T19 **1538.94 m³/s** (0% spill). Témiscaming D6 prov **519 m³/s** (+64 m³/s, +14.1% vs D5 final; below 25%/150 m³/s sanity threshold). Reservoir: **1 falling · 13 steady · 0 rising**. ORRPB forecast unchanged (next Dec 15).

---

## Lac Coulonge (the property gauge, Vigilance 1195)

*Source: proxy `river_readings` station 1195 T21 UTC Dec 12 (PRIMARY).*

| Metric | Value |
|---|---|
| Current level (Vigilance T21 UTC Dec 12) | **106.213 m** |
| 24h delta (T21 Dec 12 vs T18 Dec 11 106.157 m — 27h match, best available) | **+5.5 cm** |
| Flood state | **etat 0 — fully normal** |
| Distance to pre-alert (107.00 m) | 78.7 cm below |
| Distance to minor flood (107.50 m) | 128.7 cm below |

---

## Bryson operating posture (HQ open-data)

*Source: `dam_releases?site_id=eq.3-46` + `dam_levels?station_id=eq.1-2964/1-2965`. Today: T19/T20 UTC Dec 12. Yesterday: T19/T19 UTC Dec 11 (precise 24h match).*

| Metric | Today (T19/T20 Dec 12) | Yesterday (T19/T19 Dec 11) | Δ |
|---|---|---|---|
| Total release (m³/s) | **447.10** | 436.00 | +11.10 (+2.5%) |
| Turbined (m³/s) | **296.98** | 296.85 | +0.13 (+0.04%) |
| Spilled (m³/s) | **150.12** | 139.15 | **+10.97 (+7.9%)** |
| Spill share (%) | **33.6%** | 31.9% | +1.7 pp |
| Headpond / amont (m) | **105.58** (T20) | 105.54 (T19 Dec 11) | +4 cm |
| Tailwater / aval (m) | **87.24** (T20) | 87.27 (T19 Dec 11) | −3 cm |
| Δh (head differential, m) | **18.34** | 18.27 | +0.07 m |

Spilled +7.9% exceeds the 5% flag threshold — minor dispatch adjustment within the same predominantly-turbine posture established Dec 10→11. Total release also above 5% threshold (+2.5% — slightly under 5% but spill crosses it; total release change flagged for completeness). Headpond 105.58 m — 91 cm above the 104.67 m band ceiling; Day 198 above operating band.

---

## Main-stem cascade (HQ centrales, m³/s total release)

*Source: `latest_dam_releases` T19 UTC Dec 12.*

| Site | Total (m³/s) | Spill % |
|---|---|---|
| Première-Chute (3-33) | **261.45** | 0% |
| Quinze (3-31) | **266.62** | 0.4% (1.1 m³/s, trace) |
| Îles (3-32) | **258.51** | 0% |
| Rapide-2 (3-29) | **239.48** | 0% |
| Rapide-7 (3-28) | **239.74** | 0% |
| Bryson (3-46) | **447.10** | **33.6%** (150.12 m³/s spill; +1.7 pp from yesterday) |
| Paugan — Gatineau R. (3-65) | **237.95** | 0% |
| Rapides-Farmers — Gatineau mouth (3-67) | **260.52** | 0% |
| **Carillon — basin terminal (3-60)** | **1538.94** | 0% |

---

## Upper basin watch (Témiscaming + mid-valley)

*Sources: `orrpb_river_flows` (temiscaming); `reservoir_readings` (timiskaming PSPC cross-check); `orrpb_river_levels` (mattawa, pembroke). All cluster proxy HTTP 200 ✓.*

| Metric | Today / Latest | 7 d ago (Dec 5) | Δ | Milestone / Note |
|---|---|---|---|---|
| Témiscaming Dec 12 — PSPC prov | **519 m³/s** | 390 (Dec 5 final) | +129 (7-day) | Prov; +64 m³/s vs Dec 11 final (+14.1%) — below 25%/150 m³/s threshold; no sanity check required |
| Témiscaming Dec 11 — FINALIZED | **455 m³/s** | — | — | D5 above-400 confirmed. Prov was 499; final 455 (−44 m³/s, within 50 m³/s band). |
| Témiscaming — PSPC/ORRPB cross-check | PSPC 519 / ORRPB prov 519 | — | — | Exact match; no discrepancy |
| Quinze release → into lake (m³/s) | **266.62** (T19) | — | — | Modest uptick from Dec 11 274.04; trace spill (1.1 m³/s, 0.4%) |
| Barrière 3-24 / Cabonga 3-62 (m³/s) | 0 / 6.36 | 0 / ~6 | unchanged | Barrière closed; no diversion state change |
| Mattawa level (m) | **152.41** (Dec 12, prov) | 152.26 (Dec 5) | +15 cm (7-day) | Dec 11 final 152.45; Dec 12 prov −4 cm vs Dec 11 final. Treat as provisional per T00 artifact pattern; −4 cm not anomalous (not the −16 cm ARTIFACT signature). |
| Pembroke level (m) | **111.22** (Dec 12) | 111.16 (Dec 5) | +6 cm (7-day) | Dec 11: 111.21; Dec 12: +1 cm (slight rise; noise range) |

**Dec 11 retro-checks (mandatory):**

| Metric | Dec 11 prov (yesterday's brief) | Dec 11 final (DB) | Δ | Verdict |
|---|---|---|---|---|
| Témiscaming PSPC | 499 m³/s | **455 m³/s** | −44 m³/s | **CONFIRMED** (within 50 m³/s band; D5 above-400 unaffected) |
| Mattawa | 152.46 m (held as provisional) | **152.45 m** | −1 cm | **CONFIRMED** (clean; no ARTIFACT; brief correctly held provisional) |
| Carillon ORRPB prov (1934 — held out of summary) | — | **1546 m³/s** | — | **Brief correct** — prov 1934 was correctly held out of summary pending sanity check; final 1546 consistent with HQ T17 1592.57 m³/s (plausible 24h average) |

**Above-400 streak (D1–D6):**

| Day | Date | Flow (m³/s) | Status |
|---|---|---|---|
| Last sub-400: Dec 6 (D21): 375 final | — | — | — |
| D1 above-400 | Dec 7 | 407 (DB final) | Confirmed |
| D2 | Dec 8 | 419 (DB final) | Confirmed |
| D3 | Dec 9 | 419 (DB final) | Confirmed |
| D4 | Dec 10 | 425 (DB final) | Confirmed |
| D5 | Dec 11 | 455 (DB final; prov 499 → 455, within band) | Confirmed |
| D6 prov | Dec 12 | 519 (PSPC prov) | Provisional — above-400 confirmed through D5 |

**Reservoir balance (Dec 11 T00 → Dec 12 T00):**

| Reservoir | Dec 11 (T00) | Dec 12 (T00) | Δ | Status |
|---|---|---|---|---|
| Baskatong | 219.11 m | **219.09 m** | −2 cm | Steady |
| Dozois | 341.86 m | **341.86 m** | 0 cm | Steady |
| Rapide-7 | 308.98 m | **308.96 m** | −2 cm | Steady |
| Quinze | 262.96 m | **262.98 m** | +2 cm | Steady |
| Kipawa | 268.86 m | **268.86 m** | 0 cm | Steady |
| Témiscaming (PSPC) | 178.78 m | **178.76 m** | −2 cm | Steady |
| Timiskaming Haileybury | 178.72 m | **178.74 m** | +2 cm | Steady |
| Des Joachims | 152.20 m | **152.22 m** | +2 cm | Steady |
| Cabonga | 359.73 m | **359.73 m** | 0 cm | Steady |
| Mitchinamecus | 379.14 m | **379.13 m** | −1 cm | Steady |
| Kiamika | 266.50 m | **266.50 m** | 0 cm | Steady |
| Lady Evelyn | 288.79 m | **288.76 m** | −3 cm | Falling |
| Bark Lake (OPG) | 313.05 m | **313.04 m** | −1 cm | Steady |
| Poisson Blanc | 201.20 m | **201.19 m** | −1 cm | Steady |

**Balance: 1 falling · 13 steady · 0 rising** (Lady Evelyn −3 cm). No reservoir rising >10 cm/day. The refill pulse seen yesterday (Témiscaming +5, Quinze +3, Poisson Blanc +3) has normalized — all three are now within the ±2 cm steady band. Normal off-season posture.

**Milestone bookkeeping (W49 rollup Dec 6 anchor + DB-verified extension):**

| Milestone | W49 anchor (Dec 6) | Dec 7 | Dec 8 | Dec 9 | Dec 10 | Dec 11 | **Dec 12** |
|---|---|---|---|---|---|---|---|
| Days since May 2 peak (2,741 m³/s) | 218 | 219 | 220 | 221 | 222 | 223 | **224** |
| Bryson amont above band (104.67 m) | 192 | 193 | 194 | 195 | 196 | 197 | **198** |
| §15.3.5.1 trigger INACTIVE | 195 | 196 | 197 | 198 | 199 | 200 | **201** |
| Above-400 streak | D21 (last sub-400) | D1 | D2 | D3 | D4 | D5 (confirmed) | **D6 prov** |

---

## Carillon §15.3.5.1 directive check

*Source: `dam_levels?station_id=eq.1-3675` and `eq.1-2968` — cluster proxy HTTP 200 ✓, T20 UTC Dec 12.*

| Metric | Value | Threshold | Status |
|---|---|---|---|
| Hull dock (Gatineau, 1-3675) | **41.38 m** | 42.61 m servitude | **BELOW — trigger INACTIVE Day 201** (123 cm below trigger; unchanged from Dec 11) |
| Carillon amont (1-2968) | **41.12 m** | 40.08 m spring-flood ceiling (when Hull > 42.61) | Ceiling NOT in effect — trigger inactive |

§15.3.5.1 continuously inactive. Day 201 without the trigger active.

---

## Reservoir storage (latest_reservoir_readings)

*Source: cluster proxy `reservoir_readings` HTTP 200 ✓ — T00 UTC Dec 12.*

| Reservoir | Dec 11 (T00) | Dec 12 (T00) | Δ | Note |
|---|---|---|---|---|
| Baskatong | 219.11 m | **219.09 m** | −2 cm | Steady |
| Témiscaming (PSPC) | 178.78 m | **178.76 m** | −2 cm | Steady; yesterday's +5 cm refill pulse normalized |
| Dozois | 341.86 m | **341.86 m** | 0 cm | Steady |
| Bark Lake (OPG) | 313.05 m | **313.04 m** | −1 cm | Steady |

No reservoir rising >10 cm/day. No active retention posture signal. Refill pulse from Dec 11 fully normalized.

---

## ORRPB forecast (today vs yesterday)

*Source: `ottawariver.ca/conditions/?display=forecast` — HTTP 200 ✓. Last Update: 2026-12-08 3:08 PM EST (2026-12-08T20:08:00Z). Next Update: 2026-12-15 4:00 PM EST (2026-12-15T21:00:00Z). Cadence: weekly.*

**Unchanged from Dec 8 / Dec 9 / Dec 10 / Dec 11 / today.** Forecast text:

> *"Flows and water levels along the main stem of the Ottawa River are below average at most locations for this time of year. Flows and levels are expected to remain fairly stable over the coming week."*

No new flood-risk language; stable outlook through Dec 15.

---

## Anomaly flags

1. **Bryson spilled +7.9%** (139.15 → 150.12 m³/s): exceeds 5% flag threshold. Total release also +2.5%. Minor dispatch adjustment within same predominantly-turbine posture established Dec 10→11; spill share 31.9% → 33.6%. No flood-risk implications.

2. **§15.3.5.1 trigger INACTIVE Day 201; Bryson amont above band Day 198.** Ongoing status.

No flood-risk implications. Lac Coulonge etat 0, 78.7 cm below pre-alert.

---

## Notes

- **Day 224** since the May 2 freshet peak (2,741 m³/s).
- **§15.3.5.1 trigger INACTIVE Day 201.**
- **Dec 11 Témiscaming final 455 m³/s:** prov 499 → final 455 (−44 m³/s, within 50 m³/s band; D5 above-400 confirmed; CONFIRMED per rules).
- **Dec 11 Mattawa final 152.45 m:** prov 152.46 → final 152.45 (brief correctly held provisional; −1 cm diff, no ARTIFACT).
- **Dec 11 Carillon retro:** ORRPB prov 1934 m³/s (correctly held out of summary in prior brief) → finalized 1546 m³/s. Brief handling was correct; final consistent with HQ T17 1592.57 m³/s.
- **Mattawa Dec 12 prov (152.41 m):** −4 cm vs Dec 11 final 152.45. Treated as provisional per T00 artifact pattern. Not the −16 cm ARTIFACT signature; this magnitude of change is physically plausible and need not be held from the data table.
- **Lac Coulonge 24h match note:** T21 Dec 12 vs T18 Dec 11 = 27h gap (best available); T21 Dec 11 not in proxy buffer. Delta +5.5 cm is directionally consistent with slow seasonal rise.
- **V3 posterior CSV stale (188 days at Dec 12 — W50; item #5 unresolved).** `freshet-forecast.json` regenerated (exit 0); thresholds remain at 1.0.
- **Pipeline:** Dec 12 is episode 16.

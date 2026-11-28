# Daily brief — 2026-11-28

*Generated automatically at 22:00 UTC. See `freshet-public/docs/analysis/Freshet_2026_Complete_Summary.md` for project context.*

*Data sources: cluster proxy (`freshet.xgrunt.com/history/`) HTTP 200 ✓ (probed: HTTP 200). ORRPB conditions forecast HTTP 200 ✓ (probed: HTTP 200; forecast UNCHANGED from Nov 24 3:17 PM update). Vigilance 1195: proxy ingest T21 UTC Nov 28 fresh. V3 posterior: ran successfully (exit 0; anchors on asof 2026-06-07 — 174 days stale, unchanged). Bryson/Carillon/cascade: `dam_releases` + `dam_levels` T19–T20 UTC Nov 28.*

*Pipeline note: session started on a detached HEAD (seventh consecutive episode). HEAD was at 6fd9fd0 (data(freshet-brief): 2026-11-27 daily brief), which after `git fetch` matched origin/main. Resolved by `git checkout main` + `git pull --ff-only` before this commit.*

---

## In plain language

### Upstream — the upper basin

Day 210 of post-peak recession. The key correction today: yesterday's brief predicted that the eleven-day run of Témiscaming outflows below 400 cubic metres per second had broken. It had not. The November 27 finalized daily figure came in at 395 — still sub-400 — extending the streak to twelve consecutive days (November 16 through 27, all confirmed). Today's provisional figure for November 28 is 438, the second straight day with a preliminary reading above 400. The floor calculation confirms the final cannot fall below roughly 401, so the streak very likely ends today, but the confirmation will come with tomorrow's finalized data.

The mid-reach dams on the upper Ottawa — Rapide-2 and Rapide-7 — have continued sharply reducing their releases for the second straight day, now at roughly 77–78 cubic metres per second each, down from 157–158 yesterday and from around 240 two days ago. Inflow from upstream (around 250 m³/s from the Quinze and Îles stations) is accumulating in the reservoir pools between dams. This is routine HQ dispatch management with no flood implication. Mattawa levels edged down 12 centimetres provisionally; Pembroke slipped 4 centimetres. Both are well within normal seasonal range.

Baskatong reservoir fell 3 centimetres, Poisson Blanc rose 3 centimetres. The other twelve tracked reservoirs are essentially flat. Normal late-autumn holding posture — no retention signal.

### At the property — Lac Coulonge / Mansfield

The gauge at Fort-Coulonge edged up another 1.6 centimetres today to 105.996 metres — a slight upward drift for the second straight day, but still fully normal, more than a metre below the first alert threshold. There is no flood concern.

The Bryson Generating Station, located well downstream of Lac Coulonge at the end of a winding reach past the south end of the lake, raised its spillway flow modestly from 28 to 42 cubic metres per second (about 12 percent of the total release). The dam pond level held flat at 105.56 metres — 90 centimetres above the top of the normal operating band, an unchanged situation that has persisted since late May. No change in Carillon's regulatory posture; the Hull dock gauge remains more than a metre below the trigger level that would activate the spring-flood ceiling.

The ORRPB weekly forecast remains unchanged from the November 24 update: flows and levels expected to remain fairly stable or slightly increase over the coming week. Next forecast update December 1.

---

## TL;DR

**CORRECTION (Nov 27):** Yesterday's brief predicted "D12 prov: 432 (above 400; streak appears broken — CONFIRM TOMORROW)." Nov 27 finalized at **395 m³/s** (sub-400) — streak D12 also confirmed sub-400. Same false-signal pattern as Nov 15 (prov 401 → final 375). Sub-400 streak now **D12 confirmed** (Nov 16–27).

**RETRO (Nov 27 Carillon):** Yesterday's brief expected Carillon final ~780–810 m³/s (mean-T19 = 759, prov excluded from headline). Actual final = **956 m³/s** — higher overnight dispatch (T20–T23) raised the daily mean. Noted for calibration; prov was correctly excluded from headline per guardrail.

**Today (Day 210):** Lac Coulonge T21 **105.996 m** (+1.6 cm vs T21 Nov 27 105.980; etat 0, 100 cm below pre-alert). ORRPB daily Nov 28 **106.00 m** (matches ✓). Bryson T19: total **338.76 m³/s**, spill **12.47%** (42.19 m³/s; was 8.62% / 28.06 — continuing rise); turbined 296.57; headpond **105.56 m** (flat; Day 184 above band). Hull dock T20 **41.30 m** (−9 cm; INACTIVE **Day 187**, 131 cm below trigger). Carillon ORRPB prov Nov 28 = **1,247 m³/s** (T12 snapshot; HQ mean-through-T19 = **1,344 m³/s**; vs Nov 27 final 956 = +30.4% — mandatory sanity check PASSES, demand-driven; expected final **~1,344–1,353 m³/s**). Témiscaming D13 prov **438 m³/s** (PSPC T00; floor 401 m³/s; CONFIRM TOMORROW). Rapide-2 **−51.2%** (157→77 m³/s), Rapide-7 **−50.6%** (158→78 m³/s) — Day 2 of HQ mid-reach dispatch reduction. Paugan (Gatineau) flat (162 m³/s). Rapides-Farmers **+15.6%** (164→189 m³/s). Reservoir balance: **1 falling · 12 steady · 1 rising** (Baskatong −3 cm; Poisson Blanc +3 cm). Forecast UNCHANGED (last Nov 24; next Dec 1).

---

## Lac Coulonge (the property gauge, Vigilance 1195)

*Source: proxy `river_readings` station 1195 T21 UTC Nov 28 (PRIMARY); `orrpb_river_levels lake-coulonge` Nov 28 (cross-check).*

| Metric | Value |
|---|---|
| Current level (Vigilance T21 UTC Nov 28) | **105.996 m** |
| ORRPB daily Nov 28 | 106.00 m |
| ORRPB daily Nov 27 (finalized) | 105.97 m |
| 24h delta (Vigilance T21 Nov 28 vs T21 Nov 27 105.980) | **+1.6 cm** |
| Flood state | **etat 0 — fully normal** |
| Distance to pre-alert (107.00 m) | 100.4 cm below |
| Distance to minor flood (107.50 m) | 150.4 cm below |

---

## Bryson operating posture (HQ open-data)

*Source: `dam_releases?site_id=eq.3-46` + `dam_levels?station_id=in.(1-2964,1-2965)`. Today: T19 (releases) / T20 (levels) UTC Nov 28. Yesterday: T20 Nov 27.*

| Metric | Today (T19/T20 Nov 28) | Yesterday (T20 Nov 27) | Δ |
|---|---|---|---|
| Total release (m³/s) | **338.76** | 325.44 | +13.32 (+4.1% — flat) |
| Turbined (m³/s) | **296.57** | 297.38 | −0.81 (−0.3% — flat) |
| Spilled (m³/s) | **42.19** | 28.06 | **+14.13 (+50.4% — flag)** |
| Spill share (%) | **12.47%** | 8.62% | **+3.85 pp (flag)** |
| Headpond / amont (m) | **105.56** (T20) | 105.57 (T20 Nov 27) | −1 cm |
| Tailwater / aval (m) | **86.96** (T20) | 86.86 (T20 Nov 27) | +10 cm |
| Δh (head differential, m) | **18.60** | 18.71 | −11 cm |

Spill increased from 28.06 to 42.19 m³/s (+50.4%) — continuation of the spill-reintroduction trend from Nov 27 (0% → 8.62% → 12.47%). Total release flat (+4.1%). Headpond held at 105.56–105.57 m (flat). Routine dispatch adjustment. Headpond 105.56 m = **90 cm above** the 104.67 m band ceiling (Day 184 above band).

---

## Main-stem cascade (HQ centrales, m³/s total release)

*Source: `latest_dam_releases` T19–T20 UTC Nov 28. Yesterday = T19–T20 Nov 27.*

| Site | Total (m³/s) | Spill % | Δ vs yesterday |
|---|---|---|---|
| Première-Chute (3-33) | **255.18** | 0% | +2.1% (flat) |
| Quinze (3-31) | **251.16** | 0.4% (1.02 m³/s) | +0.1% (flat) |
| Îles (3-32) | **252.37** | 0% | −1.7% (flat) |
| Rapide-2 (3-29) | **76.64** | 0% | **−51.2% (flag; 156.94→76.64 m³/s — Day 2 of HQ mid-reach reduction)** |
| Rapide-7 (3-28) | **77.97** | 0% | **−50.6% (flag; 157.78→77.97 m³/s — Day 2)** |
| Bryson (3-46) | **338.76** | **12.47%** | +4.1%; spill rise continues (see above) |
| Paugan — Gatineau R. (3-65) | **162.64** | 0% | +0.4% (flat) |
| Rapides-Farmers — Gatineau mouth (3-67) | **189.16** | 0% | **+15.6% (flag; 163.57→189.16 m³/s)** |
| **Carillon — basin terminal (3-60)** | **1,341.1** T19 | 0% | HQ mean-through-T19 = **1,344 m³/s**; ORRPB prov 1,247 = T12 snapshot; sanity check PASSES (see Notes); expected final ~1,344–1,353 m³/s |

### Carillon intraday pattern (HQ hourly, UTC Nov 28)

| UTC hour | m³/s | | UTC hour | m³/s |
|---|---|---|---|---|
| T00 | 1,475.21 | | T10 | 1,250.49 |
| T01 | 1,521.65 | | T11 | 1,249.42 |
| T02 | 1,489.05 | | T12 | 1,247.29 |
| T03 | 1,484.21 | | T13 | 1,249.78 |
| T04 | 1,463.25 | | T14 | 1,249.36 |
| T05 | 1,435.09 | | T15 | 1,247.53 |
| T06 | 1,415.13 | | T16 | 1,249.39 |
| T07 | 1,383.00 | | T17 | 1,254.10 |
| T08 | 1,293.82 | | T18 | 1,321.60 |
| T09 | 1,252.38 | | T19 | 1,341.10 |

Pattern: high overnight (1,383–1,522 T00–T07), midday plateau (~1,247–1,252 T08–T16), late-day ramp resuming (1,321–1,341 T18–T19). Unlike Nov 27 (absent midday spike), today is a standard Saturday high-demand profile. ORRPB prov 1,247 = T12 value (1,247.29) — same T-snapshot mechanism as prior days. Mean-through-T19 = **1,344 m³/s**. Expected final with T20–T23 continuing ramp (~1,350–1,400): **~1,344–1,353 m³/s**.

**Provisional sanity check (Carillon prov 1,247 vs Nov 27 final 956, +30.4%):** Applied per mandatory guardrail.
1. Feasibility: HQ T19 = 1,341 >> prov 1,247; mean-through-T19 = 1,344 (much higher than prov). The prov is a fixed-hour T12 snapshot, not a running mean. Expected final ~1,344–1,353 m³/s. No infeasibility — the final will exceed prov, not fall to it.
2. Mass balance / source: Carillon is the terminal regulated dam; its releases are demand-driven, not supply-limited. Carillon amont T20 = 41.12 m (−1 cm, slight pool drawdown consistent with high demand exceeding inflow). No invented source required. ✓
3. Level consistency: Hull dock T20 = 41.30 m (−9 cm — headpond being drawn down by high dispatch). ✓
4. Downstream: terminal dam, no downstream station. ✓
Result: **PASSES.** Increase is genuine demand-driven output, not artifact. Expected final ~1,344–1,353 m³/s.

---

## Upper basin watch (Témiscaming + mid-valley)

*Sources: `orrpb_river_flows` (temiscaming); `reservoir_readings` (timiskaming PSPC cross-check); `orrpb_river_levels` (mattawa, pembroke). All cluster proxy HTTP 200 ✓.*

| Metric | Today / Latest | 7 d ago (Nov 21) | Δ | Milestone |
|---|---|---|---|---|
| Témiscaming Nov 28 — PSPC prov (m³/s) | **438** | 349 (Nov 21 fin) | +89 (+25.5%) | **D13 prov above 400; floor (22/24)×438=401; streak break highly likely — CONFIRM TOMORROW** |
| Témiscaming PSPC T00 cross-check (m³/s) | **438** | — | — | Exact match ✓ (reservoir_readings timiskaming T00 Nov 28 = 438) |
| Quinze release → into lake (m³/s) | **251.16** (T19) | — | flat | Upper cascade flat |
| Barrière 3-24 / Cabonga 3-62 (m³/s) | 0 / 6.35 | — | closed/steady | No diversion state change |
| Mattawa level (m) | **152.22** (Nov 28 prov, WSC) | 152.33 (Nov 21 fin) | −11 cm | Prov — treat directionally; Nov 27 prov 152.34 m (unchanged from yesterday, confirmed) |
| Pembroke level (m) | **111.05** (Nov 28 prov) | 111.07 (Nov 21 fin) | −2 cm | Direction only |

**Reservoir balance (Nov 27 T00 → Nov 28 T00):**

| Reservoir | Nov 27 (T00) | Nov 28 (T00) | Δ | Status |
|---|---|---|---|---|
| Baskatong | 219.20 m | **219.17 m** | −3 cm | Falling |
| Dozois | 341.99 m | **341.98 m** | −1 cm | Steady |
| Rapide-7 | 308.89 m | **308.90 m** | +1 cm | Steady |
| Quinze | 262.92 m | **262.91 m** | −1 cm | Steady |
| Kipawa | 268.85 m | **268.86 m** | +1 cm | Steady |
| Témiscaming (PSPC) | 178.65 m | **178.64 m** | −1 cm | Steady |
| Des Joachims | 152.13 m | **152.14 m** | +1 cm | Steady |
| Cabonga | 359.66 m | **359.67 m** | +1 cm | Steady |
| Mitchinamecus | 379.27 m | **379.25 m** | −2 cm | Steady (boundary) |
| Kiamika | 266.51 m | **266.50 m** | −1 cm | Steady |
| Poisson Blanc | 200.57 m | **200.60 m** | +3 cm | Rising |
| Lady Evelyn | 289.00 m | **289.02 m** | +2 cm | Steady (boundary) |
| Bark Lake (OPG) | 313.37 m | **313.36 m** | −1 cm | Steady |
| Timiskaming (WSC) | 178.55 m | **178.55 m** | 0 cm | Steady |

**Balance: 1 falling · 12 steady · 1 rising** (Baskatong −3 cm; Poisson Blanc +3 cm). No reservoir rising >10 cm/day. Normal late-autumn holding posture.

**Milestone bookkeeping (W47 rollup Nov 22 anchor + DB-verified chain):**

| Milestone | W47 close (Nov 22) | Nov 23 | Nov 24 | Nov 25 | Nov 26 | Nov 27 | **Nov 28** |
|---|---|---|---|---|---|---|---|
| Days since May 2 peak (2,741 m³/s) | 204 | 205 | 206 | 207 | 208 | 209 | **210** |
| Bryson amont above band (104.67 m) | 178 | 179 | 180 | 181 | 182 | 183 | **184** |
| §15.3.5.1 trigger INACTIVE | 181 | 182 | 183 | 184 | 185 | 186 | **187** |
| Témiscaming sub-400 streak | D7 (349 fin) | D8 (373 fin ✓) | D9 (358 fin ✓) | D10 (375 fin ✓) | D11 (394 fin ✓) | D12 (**395 fin ✓ — CORRECTED: yesterday's prov 432 was a false signal; streak D12 also confirmed sub-400**) | **D13 prov: 438 (above 400; floor 401; CONFIRM TOMORROW)** |

---

## Carillon §15.3.5.1 directive check

*Source: `dam_levels?station_id=in.(1-2968,1-3675)` — cluster proxy HTTP 200 ✓, T20 UTC Nov 28.*

| Metric | Value | Threshold | Status |
|---|---|---|---|
| Hull dock (Gatineau, 1-3675) | **41.30 m** | 42.61 m servitude | **BELOW — trigger INACTIVE Day 187** (131 cm below trigger; −9 cm vs T20 Nov 27 41.39 m — pool drawn down by high Carillon dispatch) |
| Carillon amont (1-2968) | **41.12 m** | 40.08 m spring-flood ceiling (when Hull > 42.61) | Ceiling NOT in effect — trigger inactive |

§15.3.5.1 continuously inactive. Hull dock −9 cm reflects headpond drawdown under sustained high demand dispatch at Carillon (~1,250–1,521 m³/s all day).

---

## Reservoir storage (latest_reservoir_readings)

*Source: cluster proxy `reservoir_readings` HTTP 200 ✓ — T00 UTC Nov 28.*

| Reservoir | Nov 27 (T00) | Nov 28 (T00) | Δ | Note |
|---|---|---|---|---|
| Baskatong | 219.20 m | **219.17 m** | −3 cm | Falling |
| Témiscaming (PSPC) | 178.65 m | **178.64 m** | −1 cm | Steady |
| Dozois | 341.99 m | **341.98 m** | −1 cm | Steady |
| Bark Lake (OPG) | 313.37 m | **313.36 m** | −1 cm | Steady |

No reservoir rising >10 cm/day. No active retention posture.

---

## ORRPB forecast (today vs Nov 27 brief)

*Source: `ottawariver.ca/conditions/?display=forecast` — HTTP 200 ✓ (probed: HTTP 200). Last Update: 2026-11-24 3:17 PM EST (2026-11-24T20:17:00Z UTC). Next Update: 2026-12-01 4:00 PM EST (2026-12-01T21:00:00Z UTC). Cadence: weekly. `forecast/latest.json` mode=`weekly-notice`.*

**UNCHANGED from Nov 24 update** (also unchanged from Nov 25, Nov 26, and Nov 27 briefs):

> *"Flows and water levels along the main stem of the Ottawa River are close to seasonal values for this time of year. Flows and levels are expected to remain fairly stable or slightly increase over the coming week, depending on locations. At some locations, water levels are below navigational chart datums. See the SPECIAL FEATURE section on our Home Page for our summertime message."*

No flood-watch language. No change to Lac Coulonge / Britannia / Carillon-specific numeric forecasts (none given; seasonal-language-only mode).

---

## Anomaly flags

1. **CORRECTION: Témiscaming Nov 27 prov 432 → final 395 m³/s (sub-400; D12 confirmed in streak).** Yesterday's brief predicted streak broken at D12. The final value came in at 395 — still sub-400. Same false-signal pattern as Nov 15 (prov 401 → final 375). Sub-400 streak extends through D12 (Nov 16–27). D13 prov (Nov 28) = 438; floor 401; likely confirmed tomorrow.
2. **Rapide-2 (3-29) −51.2% (156.94→76.64 m³/s), Rapide-7 (3-28) −50.6% (157.78→77.97 m³/s).** Day 2 of continuing HQ mid-reach dispatch reduction (Nov 26: ~240 → Nov 27: ~157 → Nov 28: ~77 m³/s). Exceeds 5% flag threshold. Reservoir pools absorbing the upstream–downstream flow imbalance (~175 m³/s). Rapide-7 reservoir flat (+1 cm Nov 27→28 T00). No flood implication.
3. **Carillon ORRPB prov Nov 28 = 1,247 m³/s (vs Nov 27 final 956 = +30.4%) — sanity check PASSES.** Prov is a T12 snapshot (1,247.29 m³/s); HQ mean-through-T19 = 1,344 m³/s. Increase is real demand-driven output (see cascade section). Expected final ~1,344–1,353 m³/s.
4. **Rapides-Farmers (3-67) +15.6% (163.57→189.16 m³/s).** Exceeds 5% flag threshold. Continuation of Gatineau dispatch normalizing. No flood implication.
5. **Bryson spill increasing (8.62% → 12.47%, +3.85 pp; +50.4% in m³/s).** Continuing day-over-day rise from zero (Nov 26) through 8.62% (Nov 27) to 12.47% today. Headpond held flat (105.56–105.57 m). Routine operating posture; headpond 90 cm above band ceiling. No threshold implications.
6. **Pipeline: detached HEAD (seventh consecutive episode).** This run: HEAD was at 6fd9fd0 (Nov 27 brief); after `git fetch`, matched origin/main. Resolved via `git checkout main` + `git pull --ff-only`. No orphaned commits this run. Root cause unresolved (see W47 rollup Human Queue item 1).

No flood-risk implications at any point in the basin. Lac Coulonge etat 0, 100.4 cm below pre-alert. §15.3.5.1 trigger inactive Day 187.

---

## Notes

- **Day 210** since the May 2 freshet peak (2,741 m³/s).
- **V3 posterior CSV stale:** anchors on asof 2026-06-07 (174 days stale). `freshet-forecast.json` regenerated without change. Human queue item 5 (W47 rollup) remains unresolved.
- **Témiscaming streak correction context:** Nov 15 gave prov 401, final 375 (false signal). Nov 27 gave prov 432, final 395 (false signal again). The two false signals differ: Nov 15 prov was barely above 400 (401); Nov 27 prov was 37 m³/s above (432). Both finalized sub-400. The pattern suggests the PSPC T22 provisional can be ~30–40 m³/s above final when inflow is on a declining trajectory during the day. Today's prov is 438, 38 m³/s above 400 — same distance as Nov 27. Floor = 401 (river-flow physics). The streak break is probable but not certain.
- **Carillon retro Nov 27:** mean-through-T19 on Nov 27 was 759 m³/s and brief projected final 780–810. Actual final = 956 m³/s. The T20–T23 window continued the late-day ramp above 1,000 m³/s (1,009 T19 on Nov 27), lifting the final well above the mid-day mean estimate. Lesson: when T19 is already above the mean-through-T19 (indicating ramp), the expected final should include a ramp premium. Today the same situation holds (T18–T19 at 1,321–1,341, rising); expected final anchored at mean-through-T19 = 1,344.
- **Rapide-2/Rapide-7 dispatch:** The 3-day trajectory is 240→157→77 m³/s. These two mid-reach dams together have dropped from ~480 combined to ~155 m³/s, a reduction of ~325 m³/s while upstream (Première-Chute + Quinze + Îles) stayed at ~750. The ~600 m³/s difference is spread across the pool chain. This is a significant dispatch reorganization but entirely within normal HQ operating flexibility. Worth monitoring whether Bryson compensates.
- **Mattawa ORRPB daily artifact watch:** Today's Nov 28 prov = 152.22 m (−12 cm from Nov 27 fin 152.34). The W47 rollup noted this series has an artifact problem (5 of 6 provisionals in W47 were REVISED or ARTIFACT). Treat directionally only; exact value should not be quoted as fact until tomorrow's confirmation.
- **ORRPB next update Dec 1.** On weekly schedule (Nov 17 → Nov 24 → Dec 1).

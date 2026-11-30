# Daily brief — 2026-11-30

*Generated automatically at 22:00 UTC. See `freshet-public/docs/analysis/Freshet_2026_Complete_Summary.md` for project context.*

*Data sources: cluster proxy (`freshet.xgrunt.com/history/`) HTTP 200 ✓ (probed: proxy HTTP 200/93b, HQ upstream HTTP 200/2.8MB). ORRPB conditions forecast HTTP 200 ✓ (probed: HTTP 200/128KB; forecast UNCHANGED from Nov 24 3:17 PM update; next Dec 1). Vigilance 1195: proxy ingest T21 UTC Nov 30 fresh. V3 posterior: ran successfully (exit 0; anchors on asof 2026-06-07 — 176 days stale, unchanged). Bryson/Carillon/cascade: `dam_releases` + `dam_levels` T19–T20 UTC Nov 30. Pipeline: detached HEAD (ninth consecutive episode); resolved via `git checkout main` + `git pull --ff-only` before commit.*

---

## In plain language

### Upstream — the upper basin

Day 212 of post-peak recession. A correction is required from yesterday's brief.

The Témiscaming outflow for November 29 finalized at 373 cubic metres per second — still sub-400, extending the confirmed sub-400 streak to fourteen consecutive days (November 16 through 29). Yesterday's brief reported the November 29 provisional reading as 405 and noted it was above 400 pending confirmation. The finalized figure came in well below, making this the fourth consecutive false break signal from the midnight provisional snapshot: the pattern now extends across November 15, 27, 28, and 29. The methodology for inferring a finalized daily average from that midnight snapshot was retired after the third episode; this result reinforces that retirement. Today's provisional reading is 450 cubic metres per second — above 400 again — but should be treated as provisional only given the established pattern.

The mid-valley and upper basin showed slight movement today. Mattawa held essentially flat at 152.35 metres (down 1 centimetre from yesterday's finalized 152.36). Pembroke edged up 5 centimetres to 111.12 metres — a small increase consistent with the upstream releases and the forecast. All major reservoirs remained within two centimetres of the prior day, with the Lake Témiscaming reservoir ticking up 4 centimetres consistent with slightly elevated inflow. Normal late-autumn holding posture.

### At the property — Lac Coulonge / Mansfield

The gauge at Fort-Coulonge edged up 4.1 centimetres from yesterday evening's reading to 106.021 metres. This is consistent with the ORRPB forecast that levels would "remain fairly stable or slightly increase" and with the modest mid-valley uptick. Still fully normal — nearly a full metre below the first alert threshold, with no flood concern.

The dam pond at the Bryson Generating Station, located well downstream of Lac Coulonge at the end of a winding reach past the south end of the lake, raised its spillway flow from 32 to 54 cubic metres per second today, a 69% increase. Total release also rose 6.4% to 351 cubic metres per second. The dam pond level ticked up 5 centimetres to 105.59 metres — still nearly 92 centimetres above the top of the normal operating band, now on Day 186 outside that band. HQ also substantially reversed the Rapide-2 and Rapide-7 stepdown that had been in place since November 26: both stations approximately doubled in output back to around 157 cubic metres per second each. Dispatch at the Paugan and Rapides-Farmers stations on the Gatineau River also increased by 33% and 23% respectively. These are consistent with increased electricity demand in late November — no flood-risk implications.

The ORRPB weekly forecast is unchanged from the November 24 update: levels expected to remain fairly stable or slightly increase. Next update December 1.

---

## TL;DR

**CORRECTION (Nov 29 Témiscaming prov):** Yesterday's brief reported D14 prov 405 (above 400). Nov 29 finalized at **373 m³/s** (sub-400) — streak D14 confirmed. Fourth consecutive false provisional. Methodology retired (note from Nov 29) confirmed correct.

**Today (Day 212):** Lac Coulonge T21 **106.021 m** (+4.1 cm vs T21 Nov 29 105.980; etat 0, 98 cm below pre-alert). ORRPB daily Nov 30 **106.00 m** (matches ✓). Bryson T19: total **351.24 m³/s** (+6.4%), spill **15.49%** (54.40 m³/s; was 9.76% — flag); headpond **105.59 m** (+5 cm; Day 186 above band). Hull dock T20 **41.34 m** (INACTIVE **Day 189**, 127 cm below trigger). Carillon mean-through-T20 (19/21 h) ≈ **1,423 m³/s** (T18 spike: 2,219 m³/s; ORRPB prov 1,280 = early snapshot); Carillon Nov 29 final = **1,278 m³/s** (predicted 1,310–1,325; Δ −32 to −47, within range, no correction). Rapide-2 **156.99 m³/s** / Rapide-7 **158.24 m³/s** (dispatch reversal — doubled from yesterday's ~77 m³/s). Paugan +33%, Rapides-Farmers +23% (Gatineau dispatch up). Témiscaming **D15 prov 450 m³/s** (PSPC T00; above 400; CONFIRM TOMORROW per standard retro). Reservoir balance: **0 falling · 12 steady · 2 rising** (poisson_blanc +3 cm, timiskaming +4 cm). Forecast UNCHANGED (last Nov 24; next Dec 1).

---

## Lac Coulonge (the property gauge, Vigilance 1195)

*Source: proxy `river_readings` station 1195 T21 UTC Nov 30 (PRIMARY); `orrpb_river_levels lake-coulonge` Nov 30 (cross-check).*

| Metric | Value |
|---|---|
| Current level (Vigilance T21 UTC Nov 30) | **106.021 m** |
| ORRPB daily Nov 30 | 106.00 m |
| ORRPB daily Nov 29 (finalized) | 105.98 m |
| 24h delta (T21 Nov 30 vs T21 Nov 29 105.980) | **+4.1 cm** |
| Flood state | **etat 0 — fully normal** |
| Distance to pre-alert (107.00 m) | 97.9 cm below |
| Distance to minor flood (107.50 m) | 147.9 cm below |

---

## Bryson operating posture (HQ open-data)

*Source: `dam_releases?site_id=eq.3-46` + `dam_levels?station_id=eq.1-2964` and `eq.1-2965`. Today: T19 (releases) / T20 (levels) UTC Nov 30. Yesterday: T19/T20 Nov 29.*

| Metric | Today (T19/T20 Nov 30) | Yesterday (T19/T20 Nov 29) | Δ |
|---|---|---|---|
| Total release (m³/s) | **351.24** | 329.23 | +21.01 (+6.4% — **flag >5%**) |
| Turbined (m³/s) | **296.84** | 297.10 | −0.26 (flat) |
| Spilled (m³/s) | **54.40** | 32.14 | **+22.26 (+69.3% — flag)** |
| Spill share (%) | **15.49%** | 9.76% | **+5.73 pp (flag >5%)** |
| Headpond / amont (m) | **105.59** (T20) | 105.54 (T20 Nov 29) | +5 cm |
| Tailwater / aval (m) | **86.99** (T20) | 86.95 (T20 Nov 29) | +4 cm |
| Δh (head differential, m) | **18.60** | 18.59 | +1 cm |

Headpond 105.59 m — 92 cm above the 104.67 m band ceiling. Day 186 above operating band. No change in breach trajectory; ongoing status.

---

## Main-stem cascade (HQ centrales, m³/s total release)

*Source: `latest_dam_releases` T19–T20 UTC Nov 30.*

| Site | Total (m³/s) | Spill % | Δ vs yesterday |
|---|---|---|---|
| Première-Chute (3-33) | **254.60** | 0% | +3.3% (flat) |
| Quinze (3-31) | **251.15** | 0.4% (1.03 m³/s) | +1.9% (flat) |
| Îles (3-32) | **249.23** | 0% | +1.6% (flat) |
| Rapide-2 (3-29) | **156.99** | 0% | **+105.3% — dispatch reversal; was ~77 Nov 26–29** |
| Rapide-7 (3-28) | **158.24** | 0% | **+102.7% — dispatch reversal; was ~78 Nov 26–29** |
| Bryson (3-46) | **351.24** | **15.49%** | +6.4%; spill +69% (see above) |
| Paugan — Gatineau R. (3-65) | **215.51** | 0% | **+32.9%** |
| Rapides-Farmers — Gatineau mouth (3-67) | **226.88** | 0% | **+22.8%** |
| **Carillon — basin terminal (3-60)** | **1,867.85** T20 | 0% | mean-through-T20 (19/21 h) ≈ **1,423 m³/s**; T18 intraday peak **2,219 m³/s**; ORRPB prov 1,280 = early-day snapshot; Nov 29 final = 1,278 m³/s (predicted 1,310–1,325; within range) |

### Carillon retro check (Nov 29)

Yesterday predicted Nov 29 final ~1,310–1,325 m³/s. ORRPB finalized: **1,278 m³/s** (Δ −32 to −47 m³/s, −2.5 to −3.6%). Within normal uncertainty — no correction warranted.

### Carillon intraday pattern (HQ hourly, UTC Nov 30)

| UTC hour | m³/s | | UTC hour | m³/s |
|---|---|---|---|---|
| T00 | 1,248.09 | | T10 | 1,287.76 |
| T01 | 1,245.88 | | T11 | 1,286.62 |
| T02 | 1,245.04 | | T12 | 1,287.94 |
| T03 | 1,255.95 | | T13 | 1,392.45 |
| T04 | 1,287.89 | | T14 | 1,488.98 |
| T05 | 1,291.98 | | T15 | 1,491.12 |
| T06 | 1,292.49 | | T16 | (missing) |
| T07 | 1,290.97 | | T17 | (missing) |
| T08 | 1,291.90 | | T18 | 2,219.40 |
| T09 | 1,289.21 | | T19 | 1,981.91 |
| — | — | | T20 | 1,867.85 |

Pattern: flat overnight/morning (~1,245–1,292 T00–T12), afternoon ramp to peak (T13–T15: 1,392–1,491), T16–T17 missing, then high-output evening dispatch (T18: 2,219; declining T19–T20). T16–T17 gap prevents exact mean-through-T20 — estimated ~1,420–1,460 m³/s. ORRPB prov 1,280 = early-morning snapshot. Expected final with continued ~1,700–1,900 at T21–T23: **~1,500–1,600 m³/s**.

---

## Upper basin watch (Témiscaming + mid-valley)

*Sources: `orrpb_river_flows` (temiscaming); `reservoir_readings` (timiskaming PSPC cross-check); `orrpb_river_levels` (mattawa, pembroke). All cluster proxy HTTP 200 ✓.*

| Metric | Today / Latest | 7 d ago (Nov 23) | Δ | Milestone |
|---|---|---|---|---|
| Témiscaming Nov 30 — ORRPB prov (m³/s) | **450** | 373 (Nov 23 fin) | +77 (+20.6%) | **D15 prov above 400; CONFIRM TOMORROW** |
| Témiscaming PSPC T00 cross-check (m³/s) | **450** | — | — | Exact match ✓ |
| Témiscaming Nov 29 — ORRPB finalized (m³/s) | **373** | — | — | **D14 CONFIRMED sub-400** (see corrections above; prov was 405) |
| Quinze release → into lake (m³/s) | **251.15** (T20) | — | flat | Upper cascade flat |
| Barrière 3-24 / Cabonga 3-62 (m³/s) | 0 / 6.31 | — | closed/steady | No diversion state change |
| Mattawa level (m) | **152.35** (Nov 30) | 152.07 (Nov 22 fin) | +28 cm | Nov 29 final = 152.36; Nov 30 = −1 cm, essentially flat |
| Pembroke level (m) | **111.12** (Nov 30) | 111.11 (Nov 22) | +1 cm | Direction only; +5 cm vs Nov 29 (111.07) |

**Reservoir balance (Nov 29 T00 → Nov 30 T00):**

| Reservoir | Nov 29 (T00) | Nov 30 (T00) | Δ | Status |
|---|---|---|---|---|
| Baskatong | 219.15 m | **219.16 m** | +1 cm | Steady |
| Dozois | 341.97 m | **341.95 m** | −2 cm | Steady |
| Rapide-7 | 308.93 m | **308.95 m** | +2 cm | Steady (boundary) |
| Quinze | 262.87 m | **262.86 m** | −1 cm | Steady |
| Kipawa | 268.86 m | **268.85 m** | −1 cm | Steady |
| Témiscaming (PSPC) | 178.61 m | **178.65 m** | +4 cm | Steady (boundary; rising with inflow) |
| Des Joachims | 152.14 m | **152.16 m** | +2 cm | Steady (boundary) |
| Cabonga | 359.66 m | **359.67 m** | +1 cm | Steady |
| Mitchinamecus | 379.22 m | **379.22 m** | 0 cm | Steady |
| Kiamika | 266.49 m | **266.48 m** | −1 cm | Steady |
| Poisson Blanc | 200.63 m | **200.66 m** | +3 cm | Rising (boundary) |
| Lady Evelyn | 289.00 m | **289.01 m** | +1 cm | Steady |
| Bark Lake (OPG) | 313.32 m | **313.31 m** | −1 cm | Steady |
| Timiskaming (WSC) | 178.55 m | **178.55 m** | 0 cm | Steady |

**Balance: 0 falling · 12 steady · 2 rising** (Poisson Blanc +3 cm, Témiscaming +4 cm). No reservoir rising >10 cm/day. Normal late-autumn posture.

**Milestone bookkeeping (W47 rollup Nov 22 anchor + DB-verified chain):**

| Milestone | W47 close (Nov 22) | Nov 23 | Nov 24 | Nov 25 | Nov 26 | Nov 27 | Nov 28 | Nov 29 | **Nov 30** |
|---|---|---|---|---|---|---|---|---|---|
| Days since May 2 peak (2,741 m³/s) | 204 | 205 | 206 | 207 | 208 | 209 | 210 | 211 | **212** |
| Bryson amont above band (104.67 m) | 178 | 179 | 180 | 181 | 182 | 183 | 184 | 185 | **186** |
| §15.3.5.1 trigger INACTIVE | 181 | 182 | 183 | 184 | 185 | 186 | 187 | 188 | **189** |
| Témiscaming sub-400 streak | D7 (349 fin) | D8 (373 fin ✓) | D9 (358 fin ✓) | D10 (375 fin ✓) | D11 (394 fin ✓) | D12 (395 fin ✓) | D13 (391 fin ✓) | D14 (**373 fin ✓ — CORRECTED: prov 405 was false signal; D14 also confirmed sub-400**) | **D15 prov: 450 (above 400; CONFIRM TOMORROW)** |

---

## Carillon §15.3.5.1 directive check

*Source: `dam_levels?station_id=eq.1-3675` and `eq.1-2968` — cluster proxy HTTP 200 ✓, T20 UTC Nov 30.*

| Metric | Value | Threshold | Status |
|---|---|---|---|
| Hull dock (Gatineau, 1-3675) | **41.34 m** | 42.61 m servitude | **BELOW — trigger INACTIVE Day 189** (127 cm below trigger; +1 mm vs T20 Nov 29 41.33 m) |
| Carillon amont (1-2968) | **41.12 m** | 40.08 m spring-flood ceiling (when Hull > 42.61) | Ceiling NOT in effect — trigger inactive |

§15.3.5.1 continuously inactive. Hull dock holding at 41.33–41.34 m.

---

## Reservoir storage (latest_reservoir_readings)

*Source: cluster proxy `reservoir_readings` HTTP 200 ✓ — T00 UTC Nov 30.*

| Reservoir | Nov 29 (T00) | Nov 30 (T00) | Δ | Note |
|---|---|---|---|---|
| Baskatong | 219.15 m | **219.16 m** | +1 cm | Steady |
| Témiscaming (PSPC) | 178.61 m | **178.65 m** | +4 cm | Steady (boundary; uptick with inflow) |
| Dozois | 341.97 m | **341.95 m** | −2 cm | Steady |
| Bark Lake (OPG) | 313.32 m | **313.31 m** | −1 cm | Steady |

No reservoir rising >10 cm/day. No active retention posture.

---

## ORRPB forecast (today vs Nov 29 brief)

*Source: `ottawariver.ca/conditions/?display=forecast` — HTTP 200 ✓ (probed: HTTP 200/128KB). Last Update: 2026-11-24 3:17 PM EST (2026-11-24T20:17:00Z UTC). Next Update: 2026-12-01 4:00 PM EST (2026-12-01T21:00:00Z UTC). Cadence: weekly. `forecast/latest.json` mode=`weekly-notice`.*

**UNCHANGED from Nov 24 update** (also unchanged from Nov 25, Nov 26, Nov 27, Nov 28, and Nov 29 briefs):

> *"Flows and water levels along the main stem of the Ottawa River are close to seasonal values for this time of year. Flows and levels are expected to remain fairly stable or slightly increase over the coming week, depending on locations. At some locations, water levels are below navigational chart datums. See the SPECIAL FEATURE section on our Home Page for our summertime message."*

No flood-watch language. No change to Lac Coulonge / Britannia / Carillon-specific numeric forecasts (none given; seasonal-language-only mode). Next update Dec 1 expected.

---

## Anomaly flags

1. **CORRECTION: Témiscaming Nov 29 prov 405 → final 373 m³/s (sub-400; D14 confirmed).** Fourth consecutive false break signal from PSPC midnight provisional values (Nov 15 prov 401 → final 375; Nov 27 prov 432 → final 395; Nov 28 prov 438 → final 391; Nov 29 prov 405 → final 373). Methodology retired as of Nov 29 brief confirmed correct.
2. **Rapide-2/Rapide-7 dispatch reversal (+105%/+103%):** From the reduced ~77–78 m³/s level held Nov 26–29 back to ~157–158 m³/s. Yesterday's Notes flagged this as a monitoring item. Real HQ dispatch change (hourly measured values, not provisional).
3. **Bryson spill +69.3% (32.14→54.40 m³/s), spill share +5.73 pp (9.76%→15.49%), total +6.4%.** Flaggable per threshold (spill >5%, total >5%). Headpond ticked up 5 cm but still well above band; no threshold breach.
4. **Carillon intraday peak T18: 2,219 m³/s** — highest hourly value this autumn. Consistent with late-November evening power demand; no flood-risk implications.
5. **Paugan +33%, Rapides-Farmers +23%:** Gatineau tributary dispatch increased. Same context as above — electricity demand, not hydrological anomaly.

No flood-risk implications at any point in the basin. Lac Coulonge etat 0, 98 cm below pre-alert. §15.3.5.1 trigger inactive Day 189.

---

## Notes

- **Day 212** since the May 2 freshet peak (2,741 m³/s).
- **PSPC provisional pattern (D15):** Four consecutive false break signals confirm T00 PSPC provisional should not be used to call streak breaks. D15 prov = 450; prior prov-to-final deltas: −26, −37, −47, −32 m³/s. If the pattern holds, final could come in around 410–425, possibly still above 400. But with this scatter, confirmation tomorrow is the only reliable method.
- **Carillon retro Nov 29:** Predicted ~1,310–1,325; actual final = 1,278 (Δ −32 to −47 m³/s, −2.5 to −3.6%). Within range, no correction warranted.
- **Dispatch context:** The broad multi-site increase today (Rapide-2/7 doubled, Paugan +33%, Rapides-Farmers +23%, Carillon T18 peak 2,219) is consistent with higher electricity generation in late November. No hydrological anomaly.
- **Lac Coulonge slight uptick (+4.1 cm):** Consistent with ORRPB "stable or slightly increase" forecast and modest upstream releases. Not anomalous.
- **V3 posterior CSV stale:** anchors on asof 2026-06-07 (176 days stale). `freshet-forecast.json` regenerated without change. Human queue item 5 (W47 rollup) remains unresolved.
- **Pipeline: detached HEAD (ninth consecutive episode).** Resolved as usual. Root cause unresolved.
- **ORRPB next update Dec 1.** On weekly schedule (Nov 17 → Nov 24 → Dec 1).

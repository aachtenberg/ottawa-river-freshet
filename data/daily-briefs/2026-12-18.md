# Daily brief — 2026-12-18

*Generated automatically at 23:04 UTC. See `freshet-public/docs/analysis/Freshet_2026_Complete_Summary.md` for project context.*

*Sources: cluster proxy HTTP 200 (primary); ORRPB forecast HTTP 200 128649b (unchanged — last updated Dec 15 3:43 PM ET; next Dec 22). Vigilance 1195 proxy ingest fresh (T21 UTC Dec 18).*

## In plain language

### Upstream — the upper basin

**Correction to yesterday:** yesterday's brief called the jump in flow at the Chenaux, Des Joachims and Otto Holden stations (all well downstream of the property) a "real" increase. Those were partial-day figures that finalized much lower (for example Chenaux 1,050 → 795 m³/s), so there was no such jump. Yesterday's Témiscaming figure held up (506 → 549 m³/s).

Water leaving Lake Témiscaming has now stayed above 400 cubic metres per second for twelve straight days. Today's partial-day figure is 660, but partial-day numbers run unreliable, so treat the trend as "slowly climbing" rather than a surge. The Cabonga diversion that opened Dec 15 is steady at about 81 m³/s. Most reservoirs are holding steady (three drifting down, two up a few centimetres), which is normal winter behaviour.

### At the property — Lac Coulonge / Mansfield

The Lac Coulonge gauge read 106.40 m this afternoon, up about 1 cm in 24 hours and still creeping upward very slowly. That is about 60 cm below the pre-alert level and 110 cm below minor flood, so conditions are normal. The dam pond at the Bryson Generating Station, well downstream of the lake, is level at 105.55 m with a bit over half the flow going through the turbines. Nothing there needs attention.

The regional forecast is unchanged from Dec 15: levels rising gradually then stabilizing. The next update is Dec 22.

## TL;DR

**CORRECTION: Dec 17 mid-valley provisionals were ARTIFACTS, not "real" — Chenaux prov 1050 → final 795 (floor (23/24)×1050 = 1006 > 795, infeasible), Des Joachims 771 → 643 (floor 739), Otto Holden 693 → 539 (floor 664). Yesterday's "all 4 checks pass" call was wrong. Témiscaming Dec 17 prov 506 → final 549 (CONFIRMED, within 50).** Otherwise steady: Lac Coulonge 106.40 m (+1.2 cm, etat 0); Bryson 547 m³/s, 46.1% spill, pond 105.55 m (0 cm); Carillon all-turbine 2,339 m³/s; Hull 41.74 m (trigger inactive).

## Lac Coulonge (the property gauge, Vigilance 1195)

| Metric | Value |
|---|---|
| Current level (T21 UTC Dec 18) | 106.40 m |
| 24h delta (vs T21 Dec 17 106.389 m) | +1.2 cm |
| Flood state | etat 0 (normal) |
| Distance to next threshold | 59.9 cm to pre-alert (107.00 m); 109.9 cm to minor flood (107.50 m) |

## Bryson operating posture (HQ open-data)

*T19 UTC Dec 18 vs T19 Dec 17 (levels T20).*

| Metric | Today | Yesterday | Δ |
|---|---|---|---|
| Total release (m³/s) | 546.72 | 535.90 | +10.82 (+2.0%) |
| Turbined (m³/s) | 294.48 | 294.79 | −0.31 (−0.1%) |
| Spilled (m³/s) | 252.24 | 241.11 | +11.13 (+4.6%) |
| Spill share (%) | 46.1 | 45.0 | +1.1 pp |
| Headpond (amont, m) | 105.55 | 105.55 | 0 cm |
| Tailwater (aval, m) | 87.54 | 87.49 | +5 cm |
| Δh (head differential, m) | 18.01 | 18.06 | −0.05 |

No change >5%. Headpond reported as a level only; no operating band is published for Bryson.

## Main-stem cascade (HQ centrales, m³/s total release)

| Site | Total | Spill % |
|---|---|---|
| Première-Chute | 280.38 | 0% |
| Quinze | 279.63 | 0.4% |
| Îles | 284.84 | 0% |
| Rapide-2 | 157.74 | 0% |
| Rapide-7 | 156.32 | 0% |
| Bryson | 546.72 | 46.1% |
| Paugan (Gatineau) | 347.95 | 0% |
| Rapides-Farmers (Gatineau mouth) | 395.68 | 0% |
| Carillon (basin terminal) | 2338.51 | 0% |

## Upper basin watch (Témiscaming + mid-valley)

| Metric | Today | 7 d ago (Dec 11) | Δ | Milestone |
|---|---|---|---|---|
| Témiscaming outflow (m³/s) | 660 (provisional) | 448 | +212 | D12 above 400 (Dec 17 final 549; D11 confirmed); 230 days past May 2 peak (2,741) |
| Témiscaming — PSPC cross-check (m³/s) | 660 | 448 | — | Agrees with ORRPB exactly; lake 178.78 m (+3 cm) |
| Quinze release → lake (m³/s) | 279.63 | — | — | Steady |
| Barrière 3-24 / Cabonga 3-62 (m³/s) | 81.18 / 6.40 | 0 / ~6 | — | Open since Dec 15; no state change |
| Mattawa level (m) | 152.48 (prov) | 152.36 | +12 cm | Dec 17 final 152.44 (prov was 152.35); direction up |
| Pembroke level (m) | 111.33 (prov) | 111.25 | +8 cm | Flat vs yesterday |

Mid-valley, downstream of the property (provisional, **failed/unrun sanity check — not headlined, see Notes**): Des Joachims 831, Otto Holden 691, Chenaux 885, Chats Falls 1062, Carillon 2378 (matches HQ real-time).

Reservoir balance (Dec 17 → Dec 18, 14 reservoirs): **3 falling · 9 steady · 2 rising.** Falling: Dozois −4, Des Joachims −4, Témiscaming (Haileybury) −3 cm. Rising: Témiscaming PSPC +3, Kiamika +3 cm. Falling outnumbers rising; none >10 cm/day.

## Carillon §15.3.5.1 directive check

| Metric | Value | Threshold | Status |
|---|---|---|---|
| Hull dock | 41.74 m | 42.61 m servitude | Below — trigger inactive (D207) |
| Carillon amont | 41.13 m | 40.08 m ceiling (when Hull > 42.61) | Ceiling not in effect |

## Reservoir storage (latest_reservoir_readings)

| Reservoir | Dec 17 | Dec 18 | Δ |
|---|---|---|---|
| Baskatong | 219.12 | 219.12 | 0 cm |
| Témiscaming (PSPC) | 178.75 | 178.78 | +3 cm |
| Dozois | 341.76 | 341.72 | −4 cm |
| Bark Lake | 313.03 | 313.03 | 0 cm |

No active retention posture.

## ORRPB forecast (today vs yesterday)

Unchanged from prior brief (last update Dec 15; next Dec 22).

## Anomaly flags

1. Retraction of yesterday's Dec 17 mid-valley "real increase" call (see TL;DR) — data-quality correction, no property-reach implication.

## Notes

- The Dec 17 mid-valley figures failed the feasibility back-out on finalization; the earlier "mass balance/pool" reasoning does not rescue an infeasible partial. Today's provisional mid-valley values (Des Joachims +29%, Otto Holden +28% vs Dec 17 finals) are held out of headlines pending finalization.
- Bryson "above band" streak retired per the 2026-12-18 community note; not carried forward.
- V3 posterior regenerated; unchanged (daily CSV anchor stale).

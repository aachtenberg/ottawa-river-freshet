# Daily brief — 2026-12-19

*Generated automatically at 23:08 UTC. See `freshet-public/docs/analysis/Freshet_2026_Complete_Summary.md` for project context.*

*Sources: cluster proxy HTTP 200 (primary); ORRPB forecast HTTP 200 128638b (unchanged — last updated Dec 15 3:43 PM ET; next Dec 22). Vigilance 1195 proxy ingest fresh (T21 UTC Dec 19).*

## In plain language

### Upstream — the upper basin

Retro-check of yesterday: Témiscaming's partial-day 660 m³/s finalized at 605 (within 10%), so "slowly climbing" held up. Water leaving Lake Témiscaming has now stayed above 400 cubic metres per second for thirteen straight days; today's partial-day figure is 621, and the lake operator's own reading agrees. The Cabonga diversion that opened Dec 15 is steady at about 81 m³/s. Of 14 reservoirs, only two are drifting down and one is up a few centimetres — ordinary winter behaviour.

### At the property — Lac Coulonge / Mansfield

The Lac Coulonge gauge read 106.35 m this afternoon, down about 5 cm in 24 hours — the first clear drop after a slow creep upward. That is about 65 cm below the pre-alert level and 115 cm below minor flood, so conditions are normal. The dam pond at the Bryson Generating Station, well downstream of the lake, is level at 105.50 m, with a bit over half the flow going through the turbines. Nothing there needs attention.

The regional forecast is unchanged from Dec 15 (levels rising gradually, then stabilizing); the next update is Dec 22. The lake is currently easing rather than rising.

## TL;DR

Steady state: Lac Coulonge 106.35 m (−5.4 cm, etat 0); Bryson 532 m³/s, 44.7% spill, pond 105.50 m (−5 cm); Hull 41.68 m (Carillon trigger inactive); Témiscaming D13 above 400 (prov 621).

## Lac Coulonge (the property gauge, Vigilance 1195)

| Metric | Value |
|---|---|
| Current level (T21 UTC Dec 19) | 106.35 m |
| 24h delta (vs T21 Dec 18 106.400 m) | −5.4 cm |
| Flood state | etat 0 (normal) |
| Distance to next threshold | 65.4 cm to pre-alert (107.00 m); 115.4 cm to minor flood (107.50 m) |

## Bryson operating posture (HQ open-data)

*T20 UTC Dec 19 vs T20 Dec 18.*

| Metric | Today | Yesterday | Δ |
|---|---|---|---|
| Total release (m³/s) | 532.47 | 546.86 | −14.39 (−2.6%) |
| Turbined (m³/s) | 294.30 | 294.88 | −0.58 (−0.2%) |
| Spilled (m³/s) | 238.17 | 251.98 | −13.81 (−5.5%) |
| Spill share (%) | 44.7 | 46.1 | −1.4 pp |
| Headpond (amont, m) | 105.50 | 105.55 | −5 cm |
| Tailwater (aval, m) | 87.51 | 87.54 | −3 cm |
| Δh (head differential, m) | 17.99 | 18.01 | −0.02 |

Spill fell 5.5% (turbines unchanged, so only the river's excess dropped; release eased steadily through the afternoon). Headpond reported as a level only; no operating band is published for Bryson.

## Main-stem cascade (HQ centrales, m³/s total release)

| Site | Total | Spill % |
|---|---|---|
| Première-Chute | 280.42 | 0% |
| Quinze | 279.61 | 0.4% |
| Îles | 285.27 | 0% |
| Rapide-2 | 157.79 | 0% |
| Rapide-7 | 156.32 | 0% |
| Bryson | 532.47 | 44.7% |
| Paugan (Gatineau) | 361.48 | 0% |
| Rapides-Farmers (Gatineau mouth) | 395.53 | 0% |
| Carillon (basin terminal) | 2272.56 | 0% |

## Upper basin watch (Témiscaming + mid-valley)

| Metric | Today | 7 d ago (Dec 12) | Δ | Milestone |
|---|---|---|---|---|
| Témiscaming outflow (m³/s) | 621 (provisional) | 432 | +189 | D13 above 400 (Dec 18 final 605; prov was 660); 231 days past May 2 peak (2,741) |
| Témiscaming — PSPC cross-check (m³/s) | 621 | 432 | — | Agrees with ORRPB; lake 178.72 m (−5 cm) |
| Quinze release → lake (m³/s) | 279.61 | — | — | Steady |
| Barrière 3-24 / Cabonga 3-62 (m³/s) | 80.56 / 6.40 | 0 / ~6 | — | Open since Dec 15; no state change |
| Mattawa level (m) | 152.53 (prov) | 152.34 | +19 cm | Dec 18 final 152.48; direction up |
| Pembroke level (m) | 111.32 (prov) | 111.21 | +11 cm | Dec 18 final 111.37; direction flat/slightly up |

Mid-valley provisionals (table only): Des Joachims 800, Otto Holden 708, Chats Falls 1261, Britannia 1250, Carillon 2400. Chenaux 1230 (+51% vs Dec 18 final 812) is **provisional — failed sanity check, see Notes**.

Reservoir balance (Dec 18 → Dec 19, 14 reservoirs): **2 falling · 11 steady · 1 rising.** Falling: Dozois −3, Témiscaming (PSPC) −5 cm. Rising: Des Joachims +4 cm. Falling outnumbers rising; none >10 cm/day.

## Carillon §15.3.5.1 directive check

| Metric | Value | Threshold | Status |
|---|---|---|---|
| Hull dock | 41.68 m | 42.61 m servitude | Below — trigger inactive (D208) |
| Carillon amont | 41.13 m | 40.08 m ceiling (when Hull > 42.61) | Ceiling not in effect |

## Reservoir storage (latest_reservoir_readings)

| Reservoir | Dec 18 | Dec 19 | Δ |
|---|---|---|---|
| Baskatong | 219.12 | 219.11 | −1 cm |
| Témiscaming (PSPC) | 178.77 | 178.72 | −5 cm |
| Dozois | 341.71 | 341.68 | −3 cm |
| Bark Lake | 313.03 | 313.03 | 0 cm |

No active retention posture.

## ORRPB forecast (today vs yesterday)

Unchanged from prior brief (last update Dec 15; next Dec 22).

## Anomaly flags

None.

## Notes

- Chenaux provisional 1230 m³/s fails the feasibility check: even at 18 h into the day the floor is (18/24)×1230 ≈ 920, well above its recent finals (730–810) and out of line with Otto Holden/Des Joachims upstream (708/800). Not treated as news; mass-balance, pool and downstream checks not run — claim held out.
- Lac Coulonge is easing (−5 cm) while ORRPB text says levels will keep increasing; qualitative forecast, no numeric deviation to score.
- V3 posterior regenerated; daily CSV anchor may be stale.

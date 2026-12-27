# The Barrière diversion reopened on December 15. It reached full flow in two hours, and this time nothing came off the Gatineau.

**Compiled 2026-12-27, in response to Dan's December Barrière infographic and post on the Facebook page "Northern Reservoirs, Ottawa River, Tourism, Wildlife, Flood Watch". The restart date and the current flow are right. The chart's shape, the "90 m³/s", the September shutdown date and the Gatineau framing need adjusting, and the post misses the larger move that morning: Dozois doubled its own release.**

![Barrière diversion, December 2026](figures/2026-12-27_barriere_diversion_december.png)

## Plain language summary

Hydro-Québec reopened the Barrière gate, on the north-west side of the Cabonga reservoir, on Tuesday December 15. It went from closed to full flow between 10 AM and noon Eastern and has eased slowly since, the usual pattern for this gate. The four-day climb in the graphic's chart did not happen.

In August, opening Barrière came with a cut at the Cabonga dam, the outlet toward the Gatineau. In December there was nothing left to cut: that outlet has run near its required minimum since early October and did not move. All of the diverted water is extra drawdown of Cabonga, whose pool turned from rising to falling that day.

The graphic stops at Dozois. Starting an hour before Barrière opened, the Dozois outlet (the Bourque dam) doubled its release. Dozois now sends down about 125 m³/s more than before and receives about 80 more, so it is falling faster than it was, not refilling.

None of this can be read at the property reach. Lac Coulonge rose about 15 cm in the three days after the opening, too soon to be this water: Rapide-7, the next dam below Dozois, ran lower that week, and ORRPB's forecast that day put the rise down to recent rain. The lake is 62 cm below pre-alert.

## Claim by claim

| Claim in the post or graphic | Verdict | What the data shows |
|---|---|---|
| Restarted December 15, 2026 | **Confirmed** | Barrière (3-24): 0 at 15:00 UTC, 43.0 at 16:00, 85.7 at 17:00. The tailwater gauge (1-2950) began rising that afternoon |
| Current flow about 78 m³/s | **Confirmed** | 78.7 m³/s at 19:00 UTC on December 26 |
| "Approximately 90 m³/s" | **About 5 percent high** | This run peaked at 85.7. Ninety was August's figure (92.4) |
| Chart: a four-day climb to about 92 on December 19 | **Not what happened** | Full flow within two hours. Daily means 84.0 on December 16, 78.8 on December 26 |
| Inactive since September 25 | **Three days late** | Release reached zero at 19:00 UTC on September 22. The tailwater kept draining until the 25th, probably the origin of that date |
| Redirected "eastward" | **Westward** | Dozois lies west of Cabonga, as noted in August |
| Water bound for the Gatineau is redirected | **Not this time** | Cabonga dam (3-62): 6.4 m³/s on December 14 and on December 16, and 6.3 to 6.6 every day since October 1 |
| Increases inflows to Dozois | **Confirmed, and Dozois passes on more** | Bourque (3-25): 129 m³/s on December 14, 258 on December 16, 252 on December 26. The step began at 15:00 UTC |
| More generating stations than on the Gatineau route | **Confirmed** | Five Hydro-Québec stations before Lake Timiskaming alone, against four on the Gatineau (August note) |
| Authorized July to the end of February, 1,080 hm³ maximum | **Confirmed, with a source** | Hydro-Québec's annual report under Quebec decree 1276-2017 states both, plus a 4.2 m³/s minimum at the Cabonga dam at all times |
| No freshet diversion unless the Planning Board votes an emergency order, as in 2017 | **Substance right, wording unsupported** | Barrière was opened "exceptionally" on May 4 to 14, 2017, after the Planning Board accepted Hydro-Québec's proposal, and on May 21 to 27, 2022, "tel qu'entendu au préalable" (as agreed beforehand) with the Board. Neither source mentions an order or a vote. We have not read the decree itself |

## The reservoirs

Daily mean levels from Hydro-Québec's hourly gauges:

| | December 1 | December 15 | December 26 | Before the opening | Since |
|---|---|---|---|---|---|
| Cabonga pool (1-2944) | 359.68 m | 359.75 m | 359.67 m | +7 cm in 14 days | −9 cm in 11 days |
| Dozois at the Bourque dam (1-2943) | 341.94 m | 341.85 m | 341.51 m | −9 cm in 14 days | −34 cm in 11 days |

Dozois stands 1.23 m below its 1991 to 2020 median for the date (ORRPB).

## The authorization, in numbers

Barrière passed 252 hm³ in the August 18 to September 22 run and 78 hm³ from December 15 to 26: about 330 hm³ since July, 31 percent of the ceiling. At the present rate to the end of February the total would be about 765 hm³. Hydro-Québec's report shows the same kind of winter run in 2022-23: November 29 to March 1, 641 hm³, daily flow easing from 89 to 75 m³/s.

The two freshet openings sent Cabonga water toward Dozois during a flood. ORRPB's 2017 summary gives the purpose: to delay the arrival of 85 m³/s in the Gatineau and Ottawa rivers by about two weeks. That water does not leave the system. It goes into Dozois and comes down the upper Ottawa, past Lac Coulonge, when the operators release it.

## What this exposed in our own stack

- **The daily brief caught the opening the same evening.** The Barrière watch added after August worked.
- **No brief reported the Dozois release doubling.** Bourque (3-25) was not on the brief's watch list. It is now.
- **The December 16 brief blamed the Dozois drop on OPG at Des Joachims.** Dozois is a Hydro-Québec headwater reservoir above Lake Timiskaming, and its own outlet had doubled. The brief now carries a correction, and its prompt requires reading a reservoir's own outflow before naming a cause.

## Source and methodology

- **Releases (3-24, 3-25, 3-62) and levels (1-2944, 1-2943, 1-2950):** Hydro-Québec open data, hourly, through the cluster's `dam_releases` and `dam_levels`, retrieved 2026-12-27. Levels are daily means by UTC day. Hydro-Québec's own feed keeps about ten days, so the December 15 opening hours were only in the cluster by the compile date. The two agree to 0.1 m³/s on every day they share (December 17 to 26).
- **Dozois median:** `orrpb_station_history`, station dozois. Per ORRPB's terms this note presents derived statistics, not the published tables.
- **Lac Coulonge:** Vigilance station 1195, 106.38 m at 01:00 UTC on December 27, against a 107.00 m pre-alert.
- **Rapide-7 (3-28):** daily mean release near 240 m³/s on December 12 and 13, 156 from December 15 to 20, near 240 again from December 22.
- **ORRPB forecast of December 15:** "With rainfall received recently across the basin, flows and levels increased gradually along the main stem", quoted in that day's [daily brief](../daily-briefs/2026-12-15.md).
- **The graphic's chart** is drawn on the figure from values read off the image by eye. They are approximate.
- **Authorization:** Hydro-Québec, *Dérivation Cabonga-Dozois, rapport annuel du 1er avril 2022 au 31 mars 2023* (décret 1276-2017), April 2023: https://pannes.hydroquebec.com/data/loi-sur-acces/pdf/DAI-2025-0545-document-6.pdf
- **2017 opening:** ORRPB, *Summary of the 2017 Spring Flood*, page 9: https://ottawariver.ca/wp-content/uploads/2019/02/2017-Spring-Flood-Summary.pdf and Ottawa River Regulating Committee, *Annual Report 2017*: https://ottawariver.ca/wp-content/uploads/2022/03/2017_ORRC-AnnualReport.pdf
- **Figure and numbers:** `ingesters/climate-history/barriere_diversion_december.py`.
- Times are UTC unless marked Eastern. December is EST (UTC−5); September was EDT (UTC−4).

## Related case-file material

- [Barrière diversion restart, August 2026](2026-08-21_barriere_diversion_restart.md): the first episode, with the mass balance on Cabonga
- [Daily brief 2026-12-16](../daily-briefs/2026-12-16.md): the brief that misread the Dozois drop, with its correction

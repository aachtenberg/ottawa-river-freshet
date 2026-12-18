# Ottawa River Freshet — community flood-monitoring stack and case file

A self-contained, browser-rendered flood-monitoring dashboard for the **Ottawa
River watershed** (Mansfield / Fort-Coulonge / Lac Coulonge area), paired with
a multi-year analytical case file investigating the post-2017 regime change in
freshet (spring flood) behaviour at the regulated reach. Live telemetry + historical context +
quantitative analysis + community engagement, all in one repository.

> **Status**: production-ready monitoring stack + actively maintained case file.
> Live at **[freshet.xgrunt.com](https://freshet.xgrunt.com/)**, served from the
> maintainer's homelab; this repo is the upstream source.

## What this project is

Two complementary halves around the same data:

```
┌─────────────────────────────────────┐  ┌─────────────────────────────────────┐
│  LIVE MONITORING STACK              │  │  ANALYTICAL CASE FILE               │
│                                     │  │                                     │
│  • Browser dashboard with live      │  │  • 9-exhibit editorial-style        │
│    gauge, reservoir, dam and snow   │  │    argument (Exhibits 0, A–H)       │
│    telemetry, EN/FR, mobile-ready   │  │  • Test A peak step-location at     │
│  • Hourly to daily ingest from      │  │    2017                             │
│    Vigilance, HQ, WSC, ECCC, ORRPB  │  │  • Test B climate forcing           │
│  • Daily reservoir storage scrape   │  │  • Test C annual volume + Test C    │
│  • TimescaleDB + PostgREST proxy    │  │    addendum (window cherry-pick,    │
│  • Threshold alerter via ntfy       │  │    snow-vs-rain decomposition)      │
│  • Daily brief routine (Claude      │  │  • Carillon §15.3.5.1 directive     │
│    agent committing to git)         │  │    enforcement gap                  │
│  • Carillon §15.3.5.1 directive     │  │  • Bryson refurbishment timeline    │
│    auto-check                       │  │  • Community-notes archive of FB    │
│                                     │  │    threads, CBC article, contacts   │
└─────────────────────────────────────┘  └─────────────────────────────────────┘
            ▲                                        ▲
            │                                        │
   Public APIs (no auth):                Multi-decade historical
   Vigilance, HQ open-data,              (1915–2026, depending on
   WSC HYDAT + realtime, ECCC,           gauge): WSC HYDAT bulk
   open-meteo, ORRPB                     archive, ORRPB monthly
                                         summaries, ECCC station
                                         daily climate, plus
                                         operator open-data feeds
```

## The case-file argument in brief

The Ottawa River had **one major flood at Lac Coulonge between 1972 and
2016** (45 years, one event). Since 2017, it has had **four**: 2017, 2019,
2023, 2026. That's an 18-fold increase in super-flood frequency in a single
decade.

The case file decomposes that regime change into **two simultaneous co-drivers**:

1. **A basin-wide ~+17 % increase in annual integrated flow volume** at
   Britannia (Welch t = 2.85, p ≈ 0.004), preserved through downstream gauges
   at Pointe-Calumet (+0.18 m annual mean) and Pointe-Claire (+0.21 m). About
   half is associated with annual-precipitation increases at watershed
   stations; the other half is unexplained at station-level data and likely
   reflects land-use change or upper-basin precipitation the case file's
   station sample misses. **This part is climate / land-use driven and not
   in operator control.**
2. **A sharp peak-shape step at exactly 2017** at Lac Coulonge (+59 cm in
   mean annual peak), spatially concentrated near the regulated reach, that
   dissipates by Pointe-Claire downstream of Beauharnois. Climate-forcing
   tests cannot reproduce its shape or its spatial concentration. **The case
   file attributes this part to operations, by elimination.** It coincides in
   time with the Bryson 2017–2023 refurbishment, but the dam's own readings
   do not show Bryson holding the lake up (Exhibit D).

The two findings are **additive, not competing**: a bigger river, plus spring
peaks that operations are not holding down. The case file tested the stronger
claim, that Bryson amplifies the lake's peak, and it did not hold: for a given
river flow the lake rises no more than it did before 2017. What changed is how
often a big freshet arrives, under an operating playbook that was not adapted
to it. The policy ask is correspondingly two-part: yes,
adapt to climate; AND adapt the operating playbook (snowpack-indexed earlier
drawdown, enforce HQ's own published Carillon Water Management Plan
ceilings during freshet).

Read [`docs/exhibits/Exhibit_0_Plain_Language.html`](docs/exhibits/Exhibit_0_Plain_Language.html)
first for the plain-English version. Lettered exhibits show the work. Full
case file: [`docs/analysis/Freshet_2026_Complete_Summary.md`](docs/analysis/Freshet_2026_Complete_Summary.md).

## Quick start (Docker Compose)

```bash
git clone https://github.com/aachtenberg/ottawa-river-freshet.git
cd ottawa-river-freshet/deploy/docker-compose
cp .env.example .env   # edit DB password, station list, etc.
docker compose up -d
# Dashboard at http://localhost:8080 — first ingest runs immediately,
# subsequent ones on the cron schedule.
```

See [`deploy/docker-compose/README.md`](deploy/docker-compose/README.md) for
details, or [`deploy/kubernetes/README.md`](deploy/kubernetes/README.md) for a
plain-Kubernetes deployment example.

## Repo layout

| Path | Contents |
|---|---|
| [`dashboard/`](dashboard/) | Static HTML + nginx config. The whole UI is one self-contained `index.html`. |
| [`alerter/`](alerter/) | Hourly threshold-crossing alerter that posts to ntfy. |
| **Live ingesters** | |
| [`ingesters/river-history/`](ingesters/river-history/) | Hourly Vigilance + KiWIS ingest → TimescaleDB; reanalysis weather from open-meteo. |
| [`ingesters/reservoir-ingest/`](ingesters/reservoir-ingest/) | Daily ORRPB reservoir scrape (stdlib only). |
| [`ingesters/hq-ingest/`](ingesters/hq-ingest/) | Hourly Hydro-Québec open-data ingest: generating-station releases, station levels, and 17 automatic snow stations in the basin. |
| [`ingesters/wsc-ingest/`](ingesters/wsc-ingest/) | Hourly Water Survey Canada realtime ingest. |
| [`ingesters/eccc-ingest/`](ingesters/eccc-ingest/) | ECCC daily climate ingest (precipitation, temperature), every six hours. |
| [`ingesters/orrpb-river-ingest/`](ingesters/orrpb-river-ingest/) | Daily ORRPB main-stem average daily flows + levels, Temiscaming to Carillon (the OPG dams the HQ feed lacks). Feeds the Flow tab. |
| [`ingesters/orrpb-station-history/`](ingesters/orrpb-station-history/) | Daily ORRPB per-location history: observed / 1991–2020 median / historic envelope for 13 stations and 12 reservoirs, plus reservoir operating limits. Feeds the cascade storage proxy. |
| [`ingesters/swe-ingest/`](ingesters/swe-ingest/) | Snowpack, as snow water equivalent. Models → `swe_daily`: CaLDAS-NSRPS daily analysis (ECCC GeoMet, no auth) and ERA5-Land back to 1950 (Copernicus CDS, free account, Kubernetes only). Measured: a one-shot CanSWE in-situ loader, and daily NBMCA field snow surveys → `snow_surveys`. Feeds the dashboard's Snowpack section. |
| **Historical / analytical ingesters** | |
| [`ingesters/climate-history/`](ingesters/climate-history/) | One-shot loaders and analytical scripts: `wsc_hydat_load.py` (178k rows from 9 Ottawa-basin stations 1915–2025), `stepchange_analysis.py` (Test A), `lc_brit_regression.py` (per-event amplification), `annual_volume_test.py` (Test C), `seasonal_window_analysis.py` (Test C addendum), `lac_coulonge_climate_regression.py`, and the season-end flood-probability forecast shown on the dashboard's Forecast tab (`freshet_probability.py`, `freshet_conditional.py`, `freshet_posterior.py`; see `FRESHET_PROBABILITY.md`). |
| [`ingesters/lac-coulonge-daily/`](ingesters/lac-coulonge-daily/) | One-shot scraper for the daily Lac Coulonge level record from ORRPB's location page (the forecast's input). |
| [`ingesters/orrpb-location-history/`](ingesters/orrpb-location-history/) | One-shot scraper for daily level history at ORRPB's other locations. |
| [`ingesters/wayback-reservoir-mine/`](ingesters/wayback-reservoir-mine/) | One-shot miner that rebuilds reservoir history since 2020 from Wayback Machine captures of ORRPB's conditions page. |
| [`ingesters/orrpb-historical-summaries/`](ingesters/orrpb-historical-summaries/) | One-shot loader for ORRPB published monthly summaries 1972–2025. |
| **Analysis and exhibits** | |
| [`docs/analysis/`](docs/analysis/) | `Freshet_2026_Complete_Summary.md` — the full case file with all tests, regulatory analysis, and findings. |
| [`docs/exhibits/`](docs/exhibits/) | Editorial-style HTML+PNG exhibits: 0 (plain-language reader), A (regime change), B (winter baseline), C (storage capacity), D (Bryson timeline), E (climate tested), F (corrective failure), G (selected window), H (climate overlay). Rendered via `render_pngs.js`. |
| [`docs/reports/`](docs/reports/) | Primary-source documents and extracts, including the McNeil 2019 report (Ontario's Special Advisor on Flooding), the 2004 Carillon IWMP operating envelope, the 2002 Haxton-Chubbuck extract and ORFA's 2025 *Eight Ways to End the Super Floods*. |
| [`docs/`](docs/) | `architecture.md`, `methodology.md`, `data-sources.md`, `backlog.md`. |
| **Reference and community data** | |
| [`data/`](data/) | Reference / archival CSVs: 54-year Lac Coulonge monthly means, ORRPB historic peaks 1972–2025, ORRPB monthly summaries by gauge (Britannia, Carillon, Pembroke, etc.), WSC HYDAT extracts (9 stations), ECCC climate (12 stations), HQ open-data ledger, the CanSWE snow archive. |
| [`data/daily-briefs/`](data/daily-briefs/) | Daily basin-state briefs generated by the freshet-daily-brief routine, committed automatically. |
| [`data/rollups/`](data/rollups/) | Weekly and monthly audit documents generated by scheduled routines, layered on the daily briefs. |
| [`data/community-notes/`](data/community-notes/) | Dated archives of community-discussion artifacts (CBC article + FB threads, named contributors, validation tables). |
| **Scheduled remote agents** | |
| [`routines/`](routines/) | Prompt-as-code source for scheduled Claude Code routines (daily brief, weekly and monthly rollups, ingest health-check). Live routines on claude.ai are kept in sync with these files. |
| **Deployment** | |
| [`deploy/`](deploy/) | Docker Compose + generic Kubernetes deploy recipes. |

## Configuration

Ingesters are configured by environment variables; the dashboard by a few
constants. The four things to customize for your own watershed or property:

1. **Property GPS** — `HOME_PIN` constant in [`dashboard/index.html`](dashboard/index.html). Or wire a live source via the `/history/esp_gps` view if you have a GPS device feeding the same TimescaleDB.

2. **Property thresholds** — `PROPERTY_THRESHOLDS` constant in `dashboard/index.html` and `THRESHOLDS` list in [`alerter/alerter.py`](alerter/alerter.py). Both hard-coded to match the Mansfield property's 2019 flood observations; replace with your own observed levels.

3. **Stations of interest** — `STATION_IDS` env var on the river-history ingester (Vigilance station numeric IDs). The dashboard's `MAP_STATIONS`, `REGIONAL_STATIONS`, and `CORRIDOR_BAR_STATIONS` arrays should match.

4. **Reservoir limits** — [`dashboard/reservoir-limits.json`](dashboard/reservoir-limits.json). Calibrated against ORRPB-published readings; methodology documented in [`docs/methodology.md`](docs/methodology.md).

## Data sources

| Source | License / terms | Used for |
|---|---|---|
| [Quebec MSP Vigilance](https://vigilance.geo.securite.gouv.qc.ca/) | Public data, no auth | Live river levels for Quebec gauges |
| [Hydro-Québec open-data](https://www.hydroquebec.com/data/documents-donnees/donnees-ouvertes/) | CC BY-NC 4.0 (attribution, non-commercial) | Live generating-station releases (turbined / spilled / total), headpond / tailwater levels, and snow depth and water content at automatic snow stations |
| [WSC real-time hydrometric](https://api.weather.gc.ca/) (ECCC) | Open Government Licence — Canada | Live levels for Ontario stations |
| [WSC HYDAT bulk archive](https://collaboration.cmc.ec.gc.ca/cmc/hydrometrics/www/) | Open Government Licence — Canada | Daily flow / level historical record (1915–) at 9 Ottawa-basin stations |
| [ECCC daily climate](https://climate.weather.gc.ca/) | Open Government Licence — Canada | Multi-decade daily precipitation + temperature at 12 watershed stations |
| [open-meteo](https://open-meteo.com/) | CC BY 4.0 (free tier) | Hourly temperature + precipitation forecasts |
| [ORRPB](https://ottawariver.ca/) | Disclaimed — see their site | Reservoir levels and flows (scraped daily); published monthly historical summaries |
| [Kisters KiWIS](https://www.kisters.net/kiwis/) | Per-instance terms (this repo uses the public MVCA endpoint) | Optional: Mississippi Valley Conservation Authority gauges |
| [ECCC GeoMet, CaLDAS-NSRPS](https://eccc-msc.github.io/open-data/msc-geomet/readme_en/) | Open Government Licence — Canada | Modelled snow water equivalent today, sampled at named points |
| [Copernicus ERA5-Land](https://cds.climate.copernicus.eu/) | Copernicus licence (free account and token) | Modelled snow water equivalent back to 1950, for "normal for the date" |
| [CanSWE](https://doi.org/10.5281/zenodo.4734371) | Open Government Licence — Canada (Hydro-Québec's records: CC BY-NC-SA 4.0) | Historical snow surveys and snow-sensor records |
| [NBMCA snow surveys](https://nbmca.ca/watershed-management/snow-survey/) | Public web pages (scraped daily) | Field snow surveys near North Bay, about twice a month in winter |

See [`docs/data-sources.md`](docs/data-sources.md) for endpoint shapes and
caveats. **Only ERA5-Land needs an account** (free), and it is optional; nothing
else requires auth. All API calls go either from the visitor's browser directly
or from the in-cluster cron jobs.

## Daily-brief routine

A scheduled remote Claude Code agent runs daily at 6 PM Eastern (22:00 UTC in
summer, 23:00 in winter), after ORRPB's afternoon update. It queries the
PostgREST proxy, scrapes the ORRPB conditions page, and commits a structured
markdown brief to [`data/daily-briefs/`](data/daily-briefs/). The brief
auto-checks: Lac Coulonge level + flood state, Bryson operating posture,
the full HQ cascade, the Carillon §15.3.5.1 directive (the spring-flood
ceiling of 40.08 m in Hydro-Québec's own water management plan), top-4 reservoir
storage deltas, and ORRPB forecast text changes. Anomalies above documented
thresholds are flagged in a dedicated section.

Weekly and monthly rollup routines audit the briefs and write to
[`data/rollups/`](data/rollups/).

The prompt source-of-truth lives at [`routines/freshet-daily-brief.md`](routines/freshet-daily-brief.md).
Live routine is kept in sync via the `RemoteTrigger` API — see
[`routines/README.md`](routines/README.md).

## Methodology highlights

- **Reservoir percent-full** — linear interpolation between published low/high
  operating limits per reservoir. Calibrated against community-published
  values. Full notes in [`docs/methodology.md`](docs/methodology.md).
- **Datum offsets** — Ontario gauges via ECCC's "assumed datum" report ~100 m
  below MASL. The dashboard converts on display via per-station offsets.
- **Synthetic flood-state classification** — for stations Vigilance can't
  classify (e.g. Mattawa, Témiscaming village), the dashboard falls back to
  ORRPB reference-year crossings, then ECCC long-record percentile.
- **Step-change tests** — Britannia annual-peak shift maximises sharply at
  2017 (+19.3 % median); Pointe-Calumet AMJ-mean +40 cm in 2016–24 with no
  equivalent step at the more distant Pointe-Claire (spatial signature of
  operations, not climate). Detail in
  [`docs/analysis/Freshet_2026_Complete_Summary.md`](docs/analysis/Freshet_2026_Complete_Summary.md)
  and the source scripts in [`ingesters/climate-history/`](ingesters/climate-history/).
- **Annual integrated volume** — Britannia daily-flow integration 1960–2024;
  +17 % step pre/post-2017 confirmed at downstream Pointe-Calumet and
  Pointe-Claire annual-mean levels. Cherry-pick check on the ORRPB May 2026
  "50-year record precipitation" claim shows it survives only in the
  selected 6-week window; surrounding seasonal windows show 2026 as
  middle-of-the-pack or 2nd-driest. Temperature decomposition shows the
  upper-basin "precipitation" was snowfall on a frozen basin, not rain.

## Community engagement

The case file develops in dialogue with the local riparian community,
particularly the Northern Reservoirs / Ottawa River / Tourism / Wildlife /
Flood Watch Facebook group. Major threads, technical exchanges, and named
contributors are archived in [`data/community-notes/`](data/community-notes/)
with engagement-validation tables tying community claims to repository
analyses. Active investigation tracks (e.g. the proposed **Exhibit I —
Ecological regime change**) are scoped in [`docs/backlog.md`](docs/backlog.md) and
mirrored to public GitHub issues for collaborator visibility.

## Disclaimers

This is a **community-maintained, unofficial** project. The monitoring
dashboard is not authoritative for emergency decisions — always consult the
[Ottawa River Regulation Planning Board](https://ottawariver.ca/forecasts)
and local emergency management authorities for official guidance.

The reservoir percent-full methodology is approximate and uses public-domain
operating limits; operators apply additional non-linear and seasonal factors
that this dashboard doesn't model.

The case-file analyses are the maintainer's own work, drawing on community
contributions where credited. Findings are reproducible from the source
scripts and public data, but conclusions are the maintainer's
interpretation; all claims are open to review and refutation.

## License

[MIT](LICENSE). Pull requests welcome — see [`CONTRIBUTING.md`](CONTRIBUTING.md).

## Acknowledgements

- **Contributor A** for the regime-change empirical analysis (Lac Coulonge
  yearly peaks 1972–2026; the 18-fold super-flood frequency increase that
  anchors Exhibit A).
- **Contributor B** for the reservoir percent-full methodology,
  operating-limit calibration, and operator-side mechanism validation.
- The **Northern Reservoirs / Ottawa River / Tourism / Wildlife / Flood
  Watch** Facebook group community for context, historical observations,
  and continuing challenge of the case-file argument. Public-thread
  contributions and verbatim quotes are archived (with attribution to the
  posters' public posts) in [`data/community-notes/`](data/community-notes/).
- The **Ottawa River Regulation Planning Board** and the operating agencies
  (Hydro-Québec, Ontario Power Generation, MELCCFP, Evolugen, Public
  Services and Procurement Canada) for the public data feeds.
- The **Ottawa Riverkeeper** for ecological-monitoring research that
  informs the Exhibit I ecological-regime scoping.

See [`CONTRIBUTORS.md`](CONTRIBUTORS.md) for the full attribution policy.
Specific community members whose private/working-document contributions
underpin case-file analysis are referenced by placeholder labels rather
than by name.

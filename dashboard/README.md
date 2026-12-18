# Dashboard

Single-file static HTML dashboard. The whole UI is one `index.html` (~300 KB
including inline CSS and JS) plus a few static assets. No build step.

> **⚠ Editing in the private `freshet-deploy` repo?** This directory is a
> **generated downstream mirror** — the canonical, cluster-served copy is
> `apps/files/freshet-dashboard/`. Edit `index.html` (and the JSON assets)
> *there*, then run `scripts/sync-dashboard-to-public.sh` to update this copy.
> Changes made directly here are **overwritten by the next sync and never
> deployed** (the `build-dashboard.yml` image build only fires on
> `apps/files/freshet-dashboard/**`). See `WORKFLOW.md` for the full flow.
>
> *(In the public `ottawa-river-freshet` repo there is no `apps/` tree — this
> copy is the canonical source you deploy via Docker Compose or your own k8s.)*

## Files

| File | Purpose |
|---|---|
| `index.html` | Main dashboard — all CSS, JS, HTML inline |
| `nginx.conf` | nginx server config: serves the static files, proxies `/history/` to PostgREST |
| `favicon.svg` | The teal-pulse-on-blue favicon |
| `orw-dams.json` | Hydroelectric stations + major dams + principal reservoirs from the ArcGIS layer (~24 KB) |
| `reservoir-limits.json` | Operating limits + capacities for the % full computation |

## Product / personalized mobile (next)

Specs for a PWA that turns the constants below into a per-user profile (home
gauge, cottage marks, up/down neighbors): see
[`docs/product/`](../docs/product/).

## Customizing for your watershed

The dashboard's "shape" comes from a handful of constants near the top of the
`<script>` block in `index.html`. The most relevant ones:

| Constant | What it controls |
|---|---|
| `STATIONS` | Which stations get a per-station chart on the Overview tab |
| `PROPERTY_THRESHOLDS` | Property-specific level thresholds (status banner + property-thresholds card) |
| `HISTORICAL_PEAKS` | Peak years to overlay on the primary chart. Later flood years join by themselves (`pastFloodPeaks`) |
| `lcAnnualPeaks` | Lac Coulonge's highest level of each year since 1972, for ranks and the "years reached" counts. A year joins the record when it ends; from 2027 its peak is read from the history tier |
| `floodPhase` | Which year's flood the summary describes: last year's in January and February, this year's from 1 March |
| `FREEZE_STATIONS` | Basin weather points (lat/lon, role, group) |
| `REGIONAL_STATIONS` | Stations on the regional context row |
| `MAP_STATIONS` / `MAP_STATION_ROLES` | Stations on the map drawer |
| `RIVER_ROUTE` | Hand-curated waypoints for the animated river polyline |
| `STATION_NAMES` | Per-station EN/FR display names |
| `ORRPB_HISTORIC_PEAKS` | Per-station ORRPB reference peaks + datum offset |
| `RESERVOIR_LOCATIONS` | Reservoir lat/lon for the map's reservoir card layer |
| `RESERVOIR_ORDER` | Hydrological upstream→downstream order for the Reservoirs tab |
| `TRIBUTARY_STATIONS` | Stations on the Tributaries tab (Gatineau, Lièvre, etc.) |
| `HQ_OPERATIONS` | HQ centrale cards on the Operations tab (main stem, Gatineau, lower St-Lawrence) |
| `CASCADE_CHAINS` | Hydrologic-order chains for the Cascade map layer (with case-file reach overlay) |
| `HOME_PIN` | Property location pin (placeholder by default) |

## Theming

Light/dark theme uses CSS variables on `:root`, with explicit overrides via a
`data-theme="light"|"dark"` attribute (set by the toolbar toggle, persisted in
`localStorage.theme`). If neither is set, the OS `prefers-color-scheme`
media query wins.

## Localization

EN/FR toggle lives in the header (also persisted in `localStorage.pageLang`).
Static labels carry `data-i18n="<key>"` attributes; translation lookup happens
in `applyPageLang()`. Map-only strings live in `MAP_LABELS`. Add a third
language by extending each dictionary.

## Backend dependencies

- **Vigilance API** at `https://inedit.geo.securite.gouv.qc.ca/` — fetched
  directly from the browser. No proxy needed.
- **open-meteo** at `https://api.open-meteo.com/` — direct from the browser.
- **ECCC HYDAT OGC API** at `https://api.weather.gc.ca/` — direct from the
  browser, lazy-loaded for the synthetic-etat fallback.
- **ArcGIS Online** at `https://www.arcgis.com/sharing/rest/...` — only
  consulted when refreshing `orw-dams.json` from upstream.
- **PostgREST** under `/history/` — proxied by `nginx.conf` to your in-cluster
  PostgREST instance. This is the only piece that requires non-public
  infrastructure.

## Refreshing `orw-dams.json`

The dam/reservoir feature collection comes from a public ArcGIS web map
(`ab7d7778cb9b4730959f6903c576c6cd` — "Dams in the Ottawa River watershed").
A small Python extractor isn't shipped here yet; happy to upstream one if
useful. For now, the file in this repo is a snapshot.

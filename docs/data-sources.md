# Data sources

Every external data source the dashboard reads from, with endpoint shapes,
licensing, and notes on stability.

## 1. Quebec MSP Vigilance

- **Base URL**: `https://inedit.geo.securite.gouv.qc.ca`
- **Endpoints**:
  - `/station_details_metadata_api?id=eq.<vigilance_id>` — station metadata
  - `/station_details_readings_api?id=eq.<vigilance_id>` — ~72 h reading buffer
- **Auth**: none, CORS-friendly
- **Format**: PostgREST JSON (`[{ ... }]`)
- **Cadence**: Vigilance updates hourly on the hour, data lands within ~10 min.
  This stack polls the browser every 10 min and the cron ingester every hour
  at :12.
- **License**: Public data published by Quebec's Ministry of Public Safety.
- **Stability**: Undocumented but stable for years. Schema evolves rarely.

Used for: live river levels for 18 main-stem + Gatineau + Lièvre stations
(STATION_IDS env var on the river-history ingester).

## 2. Hydro-Québec open-data

- **Base URL**: `https://www.hydroquebec.com/data/documents-donnees/donnees-ouvertes/json/`
- **Endpoints**:
  - `Donnees_VUE_CENTRALES_ET_OUVRAGES.json` — generating-station release telemetry (~3 MB)
  - `Donnees_VUE_STATIONS_ET_TARAGES.json` — water-level + meteo station readings (~15 MB)
- **Auth**: none
- **Discovery**: linked from `hydroquebec.com/production/debits-niveaux-eau.html` via the page's `crues.min.js` widget
- **Format**: per-site JSON with hourly + daily series under `Composition.Donnees`
- **Cadence**: HQ refreshes ~twice daily; rolling ~10-day window per pull
- **License**: CC BY-NC 4.0 (attribution, non-commercial), as listed on [Données Québec](https://www.donneesquebec.ca/recherche/dataset/donnees-hydrometeorologiques); HQ's "use at your own risk" caveat applies
- **Stability**: filename suggests "rating curves" (TARAGES) but content is pure level/flow telemetry — no Q-vs-H tables

### Access path: relay + fallback chain

`hq-ingest` does **not** hit `hydroquebec.com` directly. The homelab cluster's
egress IP gets adverse treatment from HQ's edge — intermittent
`SSLV3_ALERT_HANDSHAKE_FAILURE`, and when a connection does succeed, a **stale
cached copy** of the JSON frozen hours or days behind the live feed. The
ingester walks a three-tier chain instead:

1. **Cloudflare Worker relay** — `https://hq-feed-relay.aachten.workers.dev`
   with paths `/centrales` and `/stations`. A path-pinned proxy (not an open
   proxy) deployed with `wrangler` from
   [`cloudflare/hq-feed-relay/`](../../cloudflare/hq-feed-relay/); see that
   directory's `README.md` for deploy steps. It egresses from Cloudflare,
   which HQ serves the fresh feed. 15-minute edge cache.
2. **Relay `?nocache=1`** — appended automatically when the relayed feed looks
   frozen; skips the Worker's edge cache *and* busts HQ's own CDN cache with a
   unique query string.
3. **GitHub-Actions mirror** — release assets on the public
   `ottawa-river-freshet` repo, refreshed hourly by
   [`mirror-hq-feeds.yml`](../../.github/workflows/mirror-hq-feeds.yml) from a
   GitHub runner on independent egress. Last resort, used when HQ has degraded
   the Cloudflare colo too.

If the newest release data is still more than `HQ_ALERT_HOURS` old after every
path has been tried, `hq-ingest` posts a one-shot ntfy alert (on the
transition, not every run), and another when the feed recovers. Relay and fallback URLs are env vars
on [`k3s/base/data/hq-ingest.yml`](../../k3s/base/data/hq-ingest.yml).

**Expected lag vs real staleness.** A healthy HQ open-data feed’s newest point
lags wall-clock by ~3 h during the day (HQ publish cadence, not our ingest). HQ
publishes nothing overnight, so every night the age climbs to about 16 h by
morning on all paths and is back to ~3 h within the hour; that is normal too.
Seeing the same age on relay, `?nocache=1`, and the GitHub mirror means the
chain is working — that is not a relay outage. Diagnose path failure when
sources **disagree** on freshness. Two thresholds: past `HQ_STALE_HOURS`
(default 6) the ingester tries the next path; past `HQ_ALERT_HOURS` (default
18, set above the nightly peak) it sends the one-shot ntfy. ntfy alert `Title` headers are ASCII-only (HTTP
latin-1); icons go in ntfy `Tags`.

Used for: the Operations tab and the live Bryson Δh / spill-share evidence in Exhibit D. Centrale release goes to `dam_releases`, station levels to `dam_levels`.

The station feed also carries automatic snow stations: depth, and snow water
equivalent from gamma sensors. The 17 that drain to the Ottawa are stored in
`snow_station_readings` and shown in the dashboard's Snowpack section. The gamma
sensors read 0 under thin snow, so use the screened `snow_station_daily` view,
not the raw rows.

## 3. WSC realtime hydrometric

- **Endpoint**: `https://wateroffice.ec.gc.ca/services/real_time_data/csv/inline?stations[]=<wsc_code>&parameters[]=46&parameters[]=47&start_date=...&end_date=...`
- **Parameters**: `46` = water level (m), `47` = discharge (m³/s)
- **Auth**: none
- **Format**: CSV with one row per (station, timestamp, parameter) — 5-minute cadence
- **Cadence**: 5-minute upstream; we pull hourly
- **License**: Open Government Licence — Canada
- **Why this alongside Vigilance**: Vigilance often publishes only level. WSC publishes both level AND discharge for the same gauges (e.g. Britannia 02KF005), plus stations Vigilance doesn't cover.

Used for: discharge values not in Vigilance. Lands in `wsc_readings`.

## 4. ECCC Real-Time Hydrometric

- **Base URL**: `https://api.weather.gc.ca`
- **Endpoints**:
  - `/collections/hydrometric-stations/items?STATION_NUMBER=<wsc_id>` — station metadata
  - `/collections/hydrometric-realtime/items?STATION_NUMBER=<wsc_id>` — live data
  - `/collections/hydrometric-annual-statistics/items?STATION_NUMBER=<wsc_id>` — historical annual peaks (used for percentile fallback)
- **Auth**: none
- **Format**: GeoJSON FeatureCollection
- **Cadence**: ~5 min refresh
- **License**: Open Government Licence — Canada
- **Stability**: ECCC's OGC API is well-documented and stable.

Used for: historical annual peaks (synthetic flood-state classification for
stations Vigilance can't classify).

## 5. ECCC daily climate (bulk CSV)

- **Endpoint**: `https://climate.weather.gc.ca/climate_data/bulk_data_e.html?format=csv&stationID=<id>&Year=<yyyy>&Month=1&Day=1&timeframe=2`
- **Auth**: none (be polite — public-funded)
- **Format**: CSV with header on row 1 (preceded by UTF-8 BOM); one row per day, ~365 rows per per-year request
- **Cadence**: daily data lags 1–3 days; we pull every 6 hours
- **Stations tracked**: 9 watershed stations (Ottawa CDA, Maniwaki, Barrage Témiscamingue, Mont-Laurier, Parent, Val-d'Or, Rouyn, North Bay, Pembroke)
- **Why complementary to open-meteo**: open-meteo is modelled / reanalysis; ECCC is the official Canadian observation network. For freshet correlation work that needs to align with the historical record, ECCC is authoritative.
- **License**: Open Government Licence — Canada

Used for: climate-residual analysis (Exhibit E), step-change tests, snowpack correlation. Lands in `eccc_climate_daily`.

## 6. open-meteo

- **Base URL**: `https://api.open-meteo.com/v1/forecast`
- **Auth**: none (free tier covers this stack's volume)
- **Format**: JSON
- **Cadence**: refreshed by open-meteo every ~30 min; this stack polls every
  10 min from the browser
- **License**: CC BY 4.0
- **Multi-location support**: pass comma-separated lat/lon and get an array
  back. The dashboard uses this to fetch all 6 freeze-tracker stations in one
  HTTP call (avoids per-IP rate limit on parallel single-location requests).

Used for: hourly temperature + 48 h precipitation forecasts at the basin
weather points.

## 7. ORRPB Conditions

- **URL**: `https://www.ottawariver.ca/conditions/?display=reservoir`
- **Format**: HTML table, 8-day rolling window
- **Auth**: none (public page)
- **Cadence**: ORRPB updates daily, mid-afternoon Eastern. The reservoir
  ingester runs at 21:30 UTC (~17:30 EDT / 16:30 EST) to land just after.
- **License**: ORRPB asserts "use at your own risk"; this stack scrapes the
  public page and re-displays for community awareness only. Always direct
  authoritative inquiries to ORRPB.

Used for: reservoir levels and flows. The HTML structure has been stable but
isn't a contract — if it breaks, the parser at
[`ingesters/reservoir-ingest/scrape.py`](../ingesters/reservoir-ingest/scrape.py)
needs adjustment.

The same conditions page also exposes the **`?display=river` "Average Daily
Flows (m3/s)" table** — main-stem Ottawa River discharge at Temiscaming, Otto
Holden, Des Joachims, Chenaux, Chats Falls, Britannia and Carillon (8-day
rolling window). [`ingesters/orrpb-river-ingest/ingest.py`](../ingesters/orrpb-river-ingest/ingest.py)
loads it into `orrpb_river_flows`. This is the only public source for the OPG
main-stem dams (Otto Holden, Des Joachims, Chenaux, Chats Falls), which are not
in the Hydro-Québec open-data feed — and it's the data behind the "Current vs
Median" flow charts. The reservoir scrape also captures the "Flow - <agency>"
rows now (`reservoir_readings.flow_cms`: Des Joachims, Temiscaming outflow,
reservoir releases).

## 8. Kisters KiWIS (optional)

- **Base URL**: instance-specific. The river-history ingester is wired to
  `https://waterdata.quinteconservation.ca/KiWIS/KiWIS` for Mississippi
  Valley Conservation Authority gauges (Buckhams Bay etc.) but easily
  retargetable.
- **Auth**: none for the public MVCA endpoint
- **Format**: JSON via `getTimeseriesValues`
- **Cadence**: ~hourly updates
- **License**: per-instance — check terms for any KiWIS instance you query.

Used for: optional non-Vigilance gauges (set the `MVCA_STATIONS` env var to
enable; default is one station as a working example).

## 9. Snow water equivalent — CaLDAS-NSRPS (ECCC GeoMet)

- **URL**: `https://geo.weather.gc.ca/geomet` — WMS layer
  `CaLDAS-NSRPS_2.5km_SnowWaterEquiv` ("Snow water equivalent (land surface)
  [mm]"), the Canadian operational land-data-assimilation analysis at 2.5 km.
- **Format**: queried via WMS `GetFeatureInfo` (JSON) at a fixed list of named
  basin points — no GIS dependency. Sub-basin means are an aggregate query
  over `swe_locations.subbasin`.
- **Auth**: none.
- **Cadence**: assimilates ~hourly; this stack samples it once a day. GeoMet
  serves only the *current* analysis (single timestamp), so the archive
  accumulates forward from when the ingester starts — source #10 below carries
  the back-history.
- **License**: ECCC GeoMet — Open Government Licence — Canada.

Used for: SWE by sub-basin, joinable against the flow/level tables for "did
the snowpack the maps showed match what actually came down" type analysis.
Lands in `swe_daily` (source `caldas-nsrps`). Ingester:
[`ingesters/swe-ingest/caldas_ingest.py`](../ingesters/swe-ingest/caldas_ingest.py).

## 10. Snow water equivalent — ERA5-Land (Copernicus CDS)

- **Dataset**: `reanalysis-era5-land`, variable `snow_depth_water_equivalent`
  (despite the name, this *is* SWE — units: m of water equivalent), via the
  Copernicus Climate Data Store API.
- **Format**: NetCDF for an Ottawa-basin bounding box, one timestep/day
  (00:00 UTC — SWE is slowly varying); ingester computes basin / north-half /
  south-half means.
- **Auth**: a CDS Personal Access Token in `CDS_API_KEY`; the ERA5-Land
  licence must be accepted once on the CDS website or requests 403.
- **Cadence**: ERA5-Land lags ~5 days; daily cron with a 14-day lookback.
  History back to **1950** — this is the deep-history feed for correlation.
- **License**: Copernicus / ECMWF licence (free, attribution).

Used for: the long SWE record. Lands in `swe_daily` (source `era5land`).
Ingester: [`ingesters/swe-ingest/era5_ingest.py`](../ingesters/swe-ingest/era5_ingest.py)
— supports a one-shot 1950→present backfill via `ERA5_START` / `ERA5_END`
(fetched year-by-year, resumable). Needs `cdsapi` + `netCDF4`.

## 11. Field snow surveys — North Bay-Mattawa Conservation Authority

- **Pages**: one per snow course, under
  https://nbmca.ca/watershed-management/snow-survey/ (Chisholm, Corbeil,
  North Bay), each with a table for the season.
- **Cadence**: surveyed about twice a month, mid-November to mid-May, and
  posted that afternoon; checked daily.
- **Auth**: none.
- **Quirks**: dates carry no year (the table header names the season). Only
  the Chisholm course drains to the Ottawa; the others drain to Lake Nipissing.

Used for: checking the snow models against measured depth and water. CaLDAS is
sampled at the same three places. Lands in `snow_surveys` (source `nbmca`).
Ingester: [`ingesters/swe-ingest/nbmca_ingest.py`](../ingesters/swe-ingest/nbmca_ingest.py).

## 12. ntfy (outbound, alerter only)

- **Default**: `https://ntfy.sh` (public free tier)
- **Self-host option**: any ntfy instance reachable from your cron.

Used for: threshold-crossing notifications. Configure via `NTFY_URL` and
`NTFY_TOPIC` env vars on the alerter.

## Storage

The river-history and reservoir-ingest jobs write to a TimescaleDB instance
(any Postgres ≥ 13 with the TimescaleDB extension). Schema:
[`ingesters/river-history/bootstrap.sql`](../ingesters/river-history/bootstrap.sql).

The dashboard reads from TimescaleDB via PostgREST under a `/history/` path —
configured by [`dashboard/nginx.conf`](../dashboard/nginx.conf). PostgREST is
the entire backend: no FastAPI, no Express, no custom middleware. The schema
view layer is the API.

## Caveats summary

| Source | Stability concern | Fallback |
|---|---|---|
| Vigilance | Undocumented JSON | Site change → fix client code |
| Hydro-Québec open-data | Cluster IP gets TLS rejects + stale cached feed | Cloudflare Worker relay → `?nocache=1` → GitHub-Actions mirror; one-shot ntfy alert if the data is over 18 h old on every path |
| hq-feed-relay (Cloudflare Worker) | Worker or Cloudflare colo could be degraded too | Ingester falls through to the GitHub-mirror release assets |
| WSC realtime | Inline-CSV endpoint, not heavily documented | If broken, fall back to ECCC OGC API |
| ECCC realtime | Stable OGC API | Quota / 429 not seen yet |
| ECCC bulk daily | Stable, but be polite | Throttle if needed |
| open-meteo | Free-tier limits | Bulk-call pattern stays under |
| ORRPB | HTML scraping | Fix parser if structure changes |
| KiWIS (MVCA) | Per-instance | Skip if endpoint moves |
| CaLDAS-NSRPS (GeoMet) | Layer name / domain could change; current-analysis only | Re-point to a new layer; ERA5-Land covers the gap |
| NBMCA snow surveys | Page redesign or a new table layout | The run fails and alerts; update the parser in `nbmca_ingest.py` |
| ERA5-Land (CDS) | Needs CDS token + licence accepted; ~5-day lag; CDS queue latency | If `CDS_API_KEY` missing the cron just fails loudly; backfill is resumable |

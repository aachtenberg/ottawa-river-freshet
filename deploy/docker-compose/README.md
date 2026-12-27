# Docker Compose deploy

Single-host deployment of the freshet stack. Brings up TimescaleDB, PostgREST,
nginx serving the dashboard, plus ten cron-style sidecars: river ingester
(Vigilance + KiWIS + open-meteo), reservoir scraper, Hydro-Québec open-data
ingester, WSC realtime ingester, ECCC daily-climate ingester, ORRPB
main-stem flows scraper, ORRPB per-station history scraper, CaLDAS
snow-water-equivalent ingester, NBMCA snow-survey ingester, and the threshold-crossing alerter.

## Prerequisites

- Docker Engine ≥ 24
- Docker Compose v2 (`docker compose` not `docker-compose`)

## First run

```bash
cp .env.example .env
$EDITOR .env             # set POSTGRES_PASSWORD and NTFY_TOPIC at minimum
docker compose up -d
```

The dashboard becomes available at `http://localhost:8080` once the
TimescaleDB schema initializes (a few seconds on first start). Sidecar
schedules:

| Sidecar | Cadence | Source |
|---|---|---|
| `cron-river` | hourly | Vigilance + KiWIS + open-meteo |
| `cron-reservoir` | daily | ORRPB conditions page (HTML scrape) |
| `cron-hq` | hourly | Hydro-Québec open-data JSON feeds |
| `cron-wsc` | hourly | WSC realtime CSV inline endpoint |
| `cron-eccc` | every 6h | ECCC daily-climate bulk CSV |
| `cron-orrpb-river` | daily | ORRPB conditions page, main-stem average daily flows + levels (Temiscaming … Carillon) → Flow tab |
| `cron-orrpb-station-history` | daily | ORRPB per-location pages: observed / median / historic envelope for 13 stations + 12 reservoirs, reservoir operating limits → cascade storage proxy |
| `cron-swe-caldas` | daily | ECCC GeoMet CaLDAS-NSRPS snow-water-equivalent at 19 points → `swe_daily` |
| `cron-snow-surveys` | daily | NBMCA field snow surveys (depth and water) at three snow courses → `snow_surveys` |
| `cron-alerter` | hourly | Vigilance + ntfy POST on threshold crossing |

Not in compose: the ERA5-Land SWE history feed. It needs a Copernicus CDS
account, a licence click and an hours-long first backfill, so in this tier
it runs on Kubernetes only (`85-swe-ingest-cron.yaml`); see
[`ingesters/swe-ingest/README.md`](../../ingesters/swe-ingest/README.md).

Each runs the script immediately on startup, then on its cadence.

## Triggering an immediate ingest

```bash
docker compose exec cron-river                 python /app/ingest.py
docker compose exec cron-reservoir             python /app/scrape.py
docker compose exec cron-hq                    python /app/ingest.py
docker compose exec cron-wsc                   python /app/ingest.py
docker compose exec cron-eccc                  python /app/ingest.py
docker compose exec cron-orrpb-river           python /app/ingest.py
docker compose exec cron-orrpb-station-history python /app/scrape.py
docker compose exec cron-swe-caldas            python /app/caldas_ingest.py
docker compose exec cron-snow-surveys          python /app/nbmca_ingest.py
```

## Upgrading the schema on an existing volume

`bootstrap.sql` only runs on the first start of an empty `tsdb-data` volume.
When a newer checkout adds tables or views, re-apply it once — the file is
idempotent, so this is safe to repeat. Tables added since the first public
release that a sidecar will 404 against until you do: `swe_daily`,
`swe_locations` and `latest_swe_daily` (for `cron-swe-caldas`),
`snow_surveys` (for `cron-snow-surveys`), `swe_normals` (for the Snowpack
section; empty without ERA5-Land history), `snow_station_readings` and
`dam_station_flows` (for `cron-hq`), and
`orrpb_station_history`, `orrpb_station_limits`, `reservoir_capacity` and the
`reservoir_storage_proxy` views (for `cron-orrpb-station-history` and the
Reservoirs tab's storage chart).

```bash
docker compose exec -T timescaledb psql -U freshet -d freshet -v ON_ERROR_STOP=1 \
  < ../../ingesters/river-history/bootstrap.sql
```

Until that is done the dashboard's Reservoirs tab shows "Storage proxy
unavailable" in place of the cascade storage chart; the rest of the page is
unaffected.

## Inspecting the database

```bash
docker compose exec timescaledb psql -U freshet -d freshet
freshet=# SELECT reservoir_id, level_m, time
freshet-#   FROM latest_reservoir_readings ORDER BY reservoir_id;
```

## Customizing for your watershed

The default `STATION_IDS` in `.env.example` is the full Ottawa River corridor
ingested by the upstream maintainer. To monitor a different river:

1. Find Vigilance station IDs via [vigilance.geo.securite.gouv.qc.ca](https://vigilance.geo.securite.gouv.qc.ca/).
   Ontario / non-Quebec gauges via ECCC HYDAT (`https://api.weather.gc.ca/`)
   are also supported but require small adaptations to the dashboard's
   `MAP_STATIONS` / `REGIONAL_STATIONS` arrays.
2. Set `STATION_IDS` in `.env`.
3. Edit [`dashboard/index.html`](../../dashboard/index.html) — update the
   relevant station-array constants, `STATION_NAMES`, `RIVER_ROUTE`,
   `HOME_PIN`, etc. The constants are clustered near the top of the script
   block.

## Production hardening

These are deliberate omissions for the quickstart; address them for any
serious deployment:

- The cron sidecars use `sleep` loops. Replace with systemd timers, host
  cron, or a real scheduler (Kubernetes CronJobs — see
  [`../kubernetes/`](../kubernetes/)).
- TimescaleDB has no backups configured.
- PostgREST runs as the DB owner (`PGRST_DB_ANON_ROLE` = the user). For
  production, create a read-only role and use that.
- nginx runs HTTP only. Front with a TLS-terminating reverse proxy
  (Caddy / Traefik / Cloudflare Tunnel) in production.

## Stopping & cleaning up

```bash
docker compose down            # stop, keep volumes
docker compose down -v         # stop and delete the database volume too
```

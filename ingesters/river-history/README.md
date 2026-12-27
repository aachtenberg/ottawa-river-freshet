# River-history ingester

Hourly Python script that pulls live river readings + reanalysis weather
observations and upserts them into TimescaleDB via PostgREST.

Stdlib-only — no `pip install` required at runtime, just Python 3.10+.

## What it ingests

1. **Vigilance readings**, one HTTP call per station listed in `STATION_IDS`.
   Writes to `river_readings` (the level, and the flow where the station
   publishes one) and metadata to `river_stations`.
2. **MVCA / KiWIS readings** (optional), for stations listed in
   `MVCA_STATIONS`. Writes to the same `river_readings` hypertable using
   synthetic station IDs ≥ 99000. The KiWIS service carries several
   conservation authorities (Mississippi Valley, Rideau Valley, South Nation),
   so an entry can name its provider and water body.
3. **Open-meteo weather observations** for the points listed in `UPSTREAM_WX`.
   One bulk call (comma-separated lat/lon) writes to `weather_observations`.

## Schema

[`bootstrap.sql`](bootstrap.sql) creates four hypertables and one view. Idempotent
— safe to rerun on every cron tick (which is what the upstream homelab deploy
does).

## Configuration (env)

| Variable | Default | Notes |
|---|---|---|
| `POSTGREST_URL` | `http://postgrest:3000` | Your PostgREST endpoint: set by the compose file (service name) and the k8s manifests (`http://postgrest.freshet.svc.cluster.local:3000`); the script's own default is the upstream cluster's `postgrest.data.svc.cluster.local:3000`, so set it for a bare run |
| `STATION_IDS` | `1195,1004,951,545,1279,984,548,550,981,1264,442,994,982,983,522,196,211,300,257,39,1007,991,1277,101,394` | Comma-separated Vigilance numeric IDs: Ottawa main stem, Gatineau cascade 442/994/982/983, Lièvre cascade 522/196/211/300, Kipawa 257, Rouge 39, Petite Nation 1007/1277, Gatineau East 991, upper river around Dozois 101/394. This is what the compose file and k8s manifest set; the script's own fallback is the ten main-stem gauges |
| `MVCA_STATIONS` | `99001:48242042:Buckhams Bay,99002:102674042:Chats Falls,99003:60937042:Cumberland:RVCA` | `stationId:kiwisTsId:Label[:Provider[:Water body]]`, comma-separated. The default shown is what the compose file and k8s manifest set (the script's own fallback is Buckhams Bay alone). Provider and water body are `MVCA` and `Ottawa River` when left out; name the provider for any other authority, because the alerter's freshness sweep groups and limits by it. Example with a Rideau Valley gauge: `99001:48242042:Buckhams Bay,99003:60937042:Cumberland:RVCA`. Empty disables KiWIS ingest. |
| `MVCA_LOOKBACK_HOURS` | `24` | Override for one-shot historical backfill |

## Schedule

Vigilance updates hourly on the hour with ~10 min publish delay. Run at `:12`
past each hour for the freshest data.

## Cadence + idempotency

Each hourly run pulls Vigilance's ~72 h reading buffer, plus a configurable
window of MVCA history. Upserts are `Prefer: resolution=ignore-duplicates`
(server-side conflict resolution on the `(station_id, time)` PK), so re-runs
are free.

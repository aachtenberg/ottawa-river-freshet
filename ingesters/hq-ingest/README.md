# HQ-ingest

Hourly Python script that pulls Hydro-Québec's two public open-data JSON feeds
and upserts them into TimescaleDB via PostgREST. Captures release telemetry
(turbine + spillway + total) for every HQ generating station in the Ottawa
basin, plus headpond/tailwater levels for the gauging stations near each dam.

Stdlib-only — no `pip install` required at runtime, just Python 3.10+.

## What it ingests

1. **`Donnees_VUE_CENTRALES_ET_OUVRAGES.json`** — per-station hourly discharge
   series (`Débit total`, `Débit turbiné - <name>`, `Débit déversé - <name>`)
   plus daily filtered local inflow (`Apport filtré`). Writes to:
   - `dam_releases` — hourly total/turbined/spilled by `site_id`.
   - `dam_inflows` — daily filtered local inflow.
   - `dam_sites` — site metadata (name, region, coords, commissioning date).
2. **`Donnees_VUE_STATIONS_ET_TARAGES.json`** — hourly water-level readings at
   the gauging-station network, and a gauged river flow (`Débit`) at a few of
   them. (Despite "TARAGES" in the filename, no Q-vs-H rating curves are
   included.) Writes to:
   - `dam_levels` — hourly level by `station_id`.
   - `dam_station_flows` — hourly river flow at the stations that gauge one
     (five in the Ottawa basin, among them Rocher-Fendu aval `1-3077` and
     Maniwaki `1-3033`). A measured flow, not a release through a structure.
     Hours in which nearly every station reads exactly 0 are a feed glitch and
     are skipped; Hydro-Québec corrects them within about a day. Like snow, a
     failure here never blocks the dam data but fails the run at the end.
   - `dam_sites` — same metadata table, with `kind='station'`.
   - `snow_station_readings` — hourly snow depth, and snow water equivalent where
     there is a gamma sensor, at the 17 automatic snow stations that drain to the
     Ottawa (`SNOW_STATIONS` in the script; the bounding box does not apply).
     Stored as published. A snow failure never blocks the dam data, but it does
     fail the run at the end.

Each pull contains roughly 10 days of hourly history (~245 readings per series),
which keeps inserts cheap and lets the cron tolerate missed runs.

## Schema

Schema lives in the consuming TimescaleDB bootstrap file (see
`deploy/kubernetes/10-timescaledb.yaml` in this repo's `freshet/init-sql`
ConfigMap, or whatever your equivalent is). Five hypertables/views are
created idempotently:

- `dam_releases` (hypertable)
- `dam_inflows` (hypertable)
- `dam_levels` (hypertable)
- `dam_sites` (regular table — used for upserts via merge-duplicates)
- `latest_dam_releases`, `latest_dam_levels` (views)
- `dam_station_flows` (hypertable) and `latest_dam_station_flows` (view)
- `snow_station_readings` (hypertable), `snow_station_daily` (daily medians with
  sensor faults screened out) and `latest_snow_stations` (latest day beside the
  typical water content from CanSWE; that column is empty without a CanSWE load)

If you are upgrading, re-apply `bootstrap.sql` first: without the snow table or
the station-flow table the run stores the dam data and then exits 1.

## Geographic filter

The script filters to the Ottawa basin window by default (lat 45–48, lon
-80 to -74). Adjust `HQ_LAT_MIN`/`HQ_LAT_MAX`/`HQ_LON_MIN`/`HQ_LON_MAX` to
cover the Saguenay, Manicouagan, La Grande, etc.

## TLS quirk

`hydroquebec.com`'s CDN refuses Python's default Alpine OpenSSL handshake
with `SSLV3_ALERT_HANDSHAKE_FAILURE`. The script lowers the security level
to 1 (`ctx.set_ciphers('DEFAULT:@SECLEVEL=1')`) and sets a polite UA.
Don't remove either if you refactor.

## Configuration (env)

| Variable | Default | Notes |
|---|---|---|
| `POSTGREST_URL` | `http://postgrest:3000` | Your PostgREST endpoint: set by the compose file and the k8s manifests; the script's own default is the upstream cluster's `postgrest.data.svc.cluster.local:3000` |
| `HQ_CENTRALES_URL` | (HQ canonical URL) | Override for testing against a local file |
| `HQ_STATIONS_URL`  | (HQ canonical URL) | Same — both URLs accept `file://` paths |
| `HQ_LAT_MIN` / `HQ_LAT_MAX` | `45.0` / `48.0` | Bounding box (degrees) |
| `HQ_LON_MIN` / `HQ_LON_MAX` | `-80.0` / `-74.0` | Bounding box (degrees) |
| `HQ_POST_BATCH` | `2000` | Rows per PostgREST POST; 2000 keeps each request well under 1 MB |

## Schedule

HQ refreshes its open-data JSON roughly twice per day. Pulling hourly is
overkill but cheap (~26 s, ~21 k rows ignored as duplicates) and gives
prompt visibility when the upstream feed lands. Offset the cron from your
other ingesters (e.g. `:27 past the hour`) so the API hits don't all stack
on `:00`.

## Cadence + idempotency

Each pull re-uploads the full ~10-day buffer with
`Prefer: resolution=merge-duplicates` (against the `(site_id, time)` /
`(station_id, time)` PKs, and the `dam_sites` PK for metadata), so every run
also picks up HQ's revisions to hours already stored. This used to be
`ignore-duplicates` for the hypertables, which silently dropped back-fills —
the Aug 18 2026 Barrière restart sat as zeros for 17 h because of it.

Two guards drop feed glitches rather than store them: a release hour where
almost every station reads exactly 0 at once (2026-07-06 15:00Z zeroed 19
of 21 sites) is skipped whole, since 0 is a real value for one site but
never for the whole cascade; and a level reading of 0 or below is dropped,
since every basin level station is an elevation far above 0 m.

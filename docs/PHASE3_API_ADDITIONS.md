# New and changed API endpoints (PARALLAX-URBAN, updated edition)

All 44 original endpoints keep their URLs, methods and response shapes (verified by regression test against the
recorded original behaviour). **Behaviour change by design:** every `/api/*` endpoint now requires a signed-in manager of a
permitted role (401 without a session, 403 for the wrong role). `/` and `/health` stay public. Set
`PARALLAX_AUTH_ENFORCED=false` to restore the old open behaviour for legacy tooling (never in production).

## Access policy (enforced on the server, default deny)

| Path | Who may call it |
|---|---|
| `/api/weather/*` | Weather Manager |
| `/api/flood/*` (including `/api/flood/evidence`) | Flood Manager |
| `/api/traffic/*` | Traffic Manager |
| `/api/parking/*` | Parking Manager |
| `/api/prediction/*` (including `/rainfall/series`) | Weather and Flood Managers |
| `/api/osm/*`, `GET /api/events/*` | any signed-in manager |
| `POST/PUT/DELETE /api/events/*` | **Traffic Manager only** |
| `/api/scenario/*`, `/api/intelligence/*`, `/api/alerts*` | any signed-in manager (responses are projected to the caller's role) |
| `POST /api/auth/login`, `GET /`, `GET /health` | public |
| anything else | denied |

Unsafe methods (POST/PUT/DELETE) by a signed-in user must send the header `X-CSRF-Token` (value returned by login and
`/api/auth/me`). Login itself requires `X-Requested-With`. Sessions are an `HttpOnly`, `SameSite=Lax` cookie (`pu_session`).

## New endpoints (12)

| Method and path | Purpose |
|---|---|
| `POST /api/auth/login` | Body `{manager, manager_id, password}` where `manager` is `weather\|flood\|traffic\|parking`. Wrong password, unknown ID and wrong workspace all return the same 401. Lockout/rate limit return 429 with `Retry-After` |
| `POST /api/auth/logout` | Revokes the session on the server and clears the cookie |
| `GET /api/auth/me` | Current manager, CSRF token and session timing. Does not extend the idle timeout |
| `GET /api/scenario/options` | What the scenario form may offer: rainfall limits and presets (provisional thresholds, highest day in the series), documented events (with whether they are inside the study area), named roads, unsupported parameters and why |
| `POST /api/scenario/assess` | Run a what-if scenario. Inputs: `rainfall_mm_per_day` (0 to 400), `date`, optional `event` (`documented` by id, or `hypothetical` with type and a point inside the study area), optional `closed_roads` (up to 10 names). Unsupported inputs (`expected_attendance`, `parking_capacity_change_pct`) are reported as ignored with the reason. No role field exists: the role comes from the session |
| `GET /api/intelligence/signals` | Cross-module insight cards. Full detail for your own domain and shared reference data; headlines only for others |
| `GET /api/intelligence/readiness` | Data-readiness matrix (6 modules by 5 columns), computed from the project's files and records. Other managers' rows show status only |
| `GET /api/intelligence/study-area` | The single study area definition |
| `GET /api/alerts` | Rule-derived alerts and data notices for your domain, plus rainfall indicators as headline-only context for others |
| `POST /api/alerts/{alert_id}/acknowledge` | Record that your role acknowledged an active alert of yours (404 otherwise) |
| `GET /api/prediction/rainfall/series?start&end` | Daily rainfall from the local CSV (extended file when present) with coverage and gaps. Gaps are never filled |
| `GET /api/flood/evidence` | The historical flood evidence register, with live download status |

### Scenario response (shape)

`viewer`, `scenario` (echo plus `ignored_inputs`), `generated_at`, `data_through`, `labels` (`explanation: "Rule-Based – No LLM"`),
`warnings`, `baseline`, `comparison`, `domains` (four blocks: `headline` and `coverage` for everyone, `dimensions` only for the
caller's own domain), `spatial` (GeoJSON features visible to the caller's role), `explanation` (caller's domain only),
`indicators` (provisional, never official warnings). Each dimension carries `status` (`answered`, `analogue_only`,
`not_estimable`, `not_applicable`, `error`), `evidence_type` (`live`, `documented`, `derived`, `rule_based`), `basis`,
`data_window`, `limitations`, `sources`, and for unavailable items `reason` and `enable_with`.

## Changed existing code (all additive or tiny)

* `backend/main.py`: registers the new routers and two middleware; interactive docs off unless `PARALLAX_ENABLE_DOCS=true`; adds keys to the `/` index.
* `weather_service.py`: successful current/forecast results are cached (10 / 30 minutes) so dashboards that poll do not call Open-Meteo or write a raw snapshot on every request.
* `prediction_service.py`: reads the extended rainfall file when it exists (original CSV untouched), and the model-info endpoint now reports the real dataset name, date range and columns instead of hard-coded text.

## Known behaviour of existing endpoints (not changed)

`/api/flood/rainfall`, `/api/traffic/rainfall` and `/api/parking/rainfall` answer `success: true` with `0 mm` and empty
forecasts when the live weather call fails. The new interface treats a missing timestamp as "live data unavailable" and never shows that as zero rain.

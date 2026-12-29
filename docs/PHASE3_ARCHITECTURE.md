# Architecture of the updated edition

```
Browser (React 19, TypeScript, Leaflet; no new libraries)
   | same origin: Vite proxies /api and /health in development
   v
FastAPI (main.py)  GZip > CORS > Security headers > AUTH POLICY MIDDLEWARE > routes
   |  Auth policy table (app/auth/policy.py): default deny, role per path, CSRF, session cookie
   |  Existing routers (unchanged) + new routers: auth, scenario, intelligence, alerts, rainfall, flood_evidence
   v
Services (existing, reused read-only by the new engine)
   WeatherService (cached), PredictionService (thresholds, series), EventService (the live in-memory instance),
   Traffic/Parking/Flood services, GeoJSON files under data/
   v
Shared intelligence: scenario_engine -> projection (role allow-list) -> HTTP response
SQLite (data/sqlite/parallax.db): managers, sessions, audit_log, alert_acks only
```

## Shared intelligence and role permissions

The engine (`services/scenario_engine.py`) computes across weather, flood, traffic, parking, events and GIS using injected
providers. `services/projection.py` is the single place that decides what each role sees, built from an explicit allow-list:
full dimensions for the caller's own domain; headline, chip and coverage counts for the others; spatial features and
explanations filtered to the caller's domain. A test asserts no foreign-domain detail leaks for any role, and that a new
unlisted field stays hidden. Raw cross-domain endpoints remain refused (403).

## Honesty rules built into the code

* Every result has a status and an evidence type. `not_estimable` items contain no numbers (tested) and give a reason plus what would enable them.
* Documented facts live in one module (`documented_facts.py`) and a test checks they still appear in the project's own records. The 334.2 mm city figure is an event-period total and is never used as a daily value; 177.2 mm (2024-08-31) is the daily figure.
* Spatial output says "proximity", never "exposure". Hazard polygons are reported as not overlapping the study area.
* Alerts withhold severity and are labelled provisional; forecast outages become visible data notices.
* Missing data is never filled: the rainfall gap, absent parking features and absent traffic data stay absent.

## Modular for future models

Each domain assessor (`_weather`, `_flood`, `_traffic`, `_parking`) is a separate function returning dimensions; a validated
model can replace or extend one without touching validation, projection or the interface.

## Frontend structure

`src/app`-level: `App.tsx` (routes and guards), `router/` (small History-API router), `auth/` (session context, idle warning),
`api/` (typed client, CSRF, all endpoints in one file), `data/query.ts` (request cache), `config/` (study area, managers),
`components/` (ui kit, charts, map), `layouts/DashboardShell.tsx`, `pages/` (Welcome, selection, login),
`dashboard/` (sections, per-manager modules, shared panels), `styles/` (tokens and CSS). Original code: `src/legacy/`.

## Deviations from the Phase 2 plan (and why)

| Plan | Delivered | Reason |
|---|---|---|
| SQLAlchemy + Alembic | `sqlite3` with versioned migrations | Could not be installed or tested offline; fewer dependencies |
| argon2-cffi | scrypt (standard library) | Same reason; scrypt is an accepted memory-hard algorithm |
| React Router, TanStack Query, Recharts | Own small router, request cache and SVG charts | New libraries could not be installed or checked against React 19 offline |
| Sora and Inter fonts | System font stack (Segoe UI Variable on Windows) | Fonts could not be downloaded offline |
| Night dashboard theme (D2) | Deferred; public pages use the navy look | Scope decision |
| Context events (D7) | Applied with a 2 km labelled margin (`VITE_CONTEXT_MARGIN_KM`) | You did not answer D7; the reversible default was used |

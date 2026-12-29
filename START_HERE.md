# PARALLAX-URBAN (updated edition): setup and run guide

AI-Driven Counterfactual Digital Twin for Urban Decision Intelligence. Study area: **Ajit Singh Nagar, Vijayawada** (one area only).

This edition adds a four-manager platform (Weather, Flood, Traffic, Parking) with backend authentication, a shared
intelligence layer, a what-if scenario engine, rule-derived alerts, reports and a redesigned interface. All original
datasets, APIs and source files are preserved (see `docs/PHASE3_CHANGE_LOG.md`). Read `docs/PHASE3_TESTING_REPORT.md`
for exactly what was and was not tested.

## 1. What is in the archive

| Folder | Contents |
|---|---|
| `backend/` | FastAPI backend: the original 7 route modules plus new `auth`, `scenario`, `intelligence`, `alerts`, `rainfall` and `flood_evidence` routes |
| `frontend/` | React 19 + TypeScript + Vite app. The original pages are preserved untouched in `frontend/src/legacy/` (not routed) |
| `data/` | All original datasets, unchanged, plus 4 new files (extended rainfall series + metadata, flood evidence register, `sqlite/README.md`) |
| `docs/` | Original reports plus the `PHASE3_*` reports, the flood evidence investigation and screenshots |

The archive does **not** contain `backend/.venv`, `frontend/node_modules` or `frontend/dist` (they are machine-specific
and are recreated by the commands below). Your existing virtual environment and `node_modules` still work if you
prefer to keep using them: just run the `pip install` and `npm install` steps again so everything is current.

## 2. Requirements

* Windows with **Python 3.13** (the version the project already used) and **Node.js** (the version your existing frontend used).
* No new Python or JavaScript packages are required beyond `backend/requirements.txt` and `frontend/package.json`.
  (Password hashing uses scrypt and the database uses SQLite, both from the Python standard library.)

## 3. First-time setup (PowerShell, from the extracted folder)

```powershell
# --- Backend ---
cd backend
py -3.13 -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt

# Create the database and the four manager accounts (prints the passwords ONCE: copy them now)
python -m app.auth.manage bootstrap

# --- Frontend (a second PowerShell window, starting in the extracted folder) ---
cd frontend
npm install
```

If PowerShell blocks `Activate.ps1`, run `Set-ExecutionPolicy -Scope Process RemoteSigned` first.

### Initial manager accounts

`bootstrap` creates these Manager IDs. **Passwords are generated randomly and printed once; nothing is stored in plain
text and no password exists in the source code.** To choose your own instead, run `python -m app.auth.manage bootstrap --prompt`.

| Manager ID | Workspace |
|---|---|
| `WEATHER-01` | Weather Manager |
| `FLOOD-01` | Flood Manager |
| `TRAFFIC-01` | Traffic Manager |
| `PARKING-01` | Parking Manager |

Other account commands (run from `backend/` with the virtual environment active):

```powershell
python -m app.auth.manage list
python -m app.auth.manage reset-password --manager-id FLOOD-01            # prompts for a new password
python -m app.auth.manage reset-password --manager-id FLOOD-01 --generate # prints a new random one
python -m app.auth.manage create --manager-id TRAFFIC-02 --role traffic_manager --display-name "Traffic Manager 2"
python -m app.auth.manage disable --manager-id FLOOD-01                   # and: enable
```

The database file is `data/sqlite/parallax.db` (created automatically; never commit it).

## 4. Run it (every time)

```powershell
# Window 1: backend
cd backend
.\.venv\Scripts\Activate.ps1
python -m uvicorn main:app --host 127.0.0.1 --port 8000 --reload

# Window 2: frontend
cd frontend
npm run dev
```

Open **http://localhost:5173**. Flow: Welcome, choose a manager, sign in, dashboard. Sign in with the matching
Manager ID on the matching workspace (a Flood account cannot sign in to the Weather workspace).

The browser talks only to `localhost:5173`; Vite forwards `/api` and `/health` to the backend on port 8000
(`frontend/vite.config.ts`). This keeps the session cookie same-site. **Do not set `VITE_API_BASE_URL`** to
`http://127.0.0.1:8000` (the old example did): login would then appear to work but the session cookie would not be kept.
The login page warns if it detects this.

## 5. Tests

```powershell
cd backend
.\.venv\Scripts\Activate.ps1
python -m unittest discover -s tests -v
```

154 tests: authentication, role policy, the scenario engine, role projection, alerts, data integrity and regression of the
existing API against its recorded original behaviour. They use a throw-away database, never contact the internet and never
write to `data/`. Frontend type check: `cd frontend; npx tsc -p tsconfig.app.json --noEmit`.

## 6. Configuration (optional)

Backend settings are read from the process environment (see `.env.example`), for example:

```powershell
$env:PARALLAX_COOKIE_SECURE = "true"      # when served over HTTPS
$env:PARALLAX_SESSION_IDLE_MINUTES = "20"
```

Frontend settings: `frontend/env.example` (map tile URL, context margin, backend address for the dev proxy).

## 7. Making the data current (needs internet)

* **Rainfall gap.** The extended rainfall series joins the original 2022 to 2024 file and the 2025-11-16 to 2026-11-16 file.
  **2025-01-01 to 2025-11-15 (319 days) is missing and is deliberately left empty.** To fetch it from Open-Meteo, validate it
  and rebuild the extended file (originals are never modified):
  `python scripts/build_extended_rainfall_series.py --force --fetch-gap`
* **Flood evidence maps.** `python scripts/fetch_flood_evidence.py` downloads the catalogued NRSC/APSAC PDFs into
  `data/raw/flood/evidence/` with checksums. They are then **not yet georeferenced**; follow `docs/FLOOD_EVIDENCE_INVESTIGATION.md`.

## 8. Troubleshooting

| Symptom | Cause and fix |
|---|---|
| Login succeeds, then you are sent back to the login page | The frontend is using a cross-origin API address. Empty `VITE_API_BASE_URL` in `frontend/.env`, restart `npm run dev` |
| "The server could not be reached" | Backend not running on port 8000, or `VITE_DEV_BACKEND_URL` points elsewhere |
| "Too many failed attempts" | 5 wrong passwords lock an account for 15 minutes (configurable). Reset with `reset-password` |
| Weather values show "Live feed unavailable" | Open-Meteo is unreachable from the backend. The UI says so instead of showing zeros |
| Map shows grey tiles | The tile server is unreachable; check `VITE_TILE_URL` and the provider's terms |
| `python -m app.auth.manage` says no module `app` | Run it from the `backend` folder |
| API docs at `/docs` return 404 | Intentional. Set `PARALLAX_ENABLE_DOCS=true` for development only (it exposes docs without login) |

## 9. Production notes

Serve the built frontend (`npm run build`, then `dist/`) and the API from **one origin** behind a reverse proxy over
HTTPS, and set `PARALLAX_COOKIE_SECURE=true`. Keep `PARALLAX_AUTH_ENFORCED=true`. Sessions and the login rate limiter
assume a single server process. Choose a map tile provider whose terms allow your usage.

## 10. Important limitations (details in the reports)

* There is **no verified live traffic or parking data**. Those dashboards show data readiness and say what is missing.
* **Alert thresholds are provisional** (derived from one event, not validated). No severity is assigned and nothing is an official warning.
* **AI Explanation is rule-based. No LLM is used.** It is labelled "Rule-Based – No LLM" everywhere.
* The Krishna and reservoir flood polygons **do not overlap the study area** (nearest edge about 1.25 km); only the documented 2024 Budameru breach point lies inside it.
* Event creation/editing is restricted to the Traffic Manager on the server, but this edition has **no event-management screen**.
* Scenario results live in the browser session only; reloading the page clears them.

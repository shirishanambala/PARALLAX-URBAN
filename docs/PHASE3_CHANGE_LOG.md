# Change log (updated edition)

Generated from SHA-256 comparison against the original upload. **No original file was deleted.**

* Files created: **99**
* Original files modified: **12**
* Original frontend files moved (unchanged) into `frontend/src/legacy/`: **20**
* Original files deleted: **0**

## Original files modified

| File | Change |
|---|---|
| `.env.example` | Appended documentation of the new PARALLAX_* settings |
| `.gitignore` | Appended runtime DB and dist entries |
| `backend/app/core/__init__.py` | Was an empty placeholder package; now holds a docstring |
| `backend/app/services/prediction_service.py` | Prefers the extended rainfall file when present; models info reports the real dataset text |
| `backend/app/services/weather_service.py` | Adds a 10/30-minute cache decorator to current/forecast |
| `backend/main.py` | Registers new routers and two middleware; docs off by default; extra keys on the `/` index |
| `frontend/index.html` | Page title set to PARALLAX-URBAN |
| `frontend/src/App.tsx` | Original moved to legacy/App.tsx; new routed App written at this path |
| `frontend/src/api/endpoints.ts` | Original moved to legacy/api/endpoints.ts; new typed endpoint map at this path |
| `frontend/src/lib/geo.ts` | Original moved to legacy/lib/geo.ts; new road-class helpers at this path |
| `frontend/src/main.tsx` | Original moved to legacy/main.tsx; new entry written at this path |
| `frontend/vite.config.ts` | Adds the /api and /health dev proxy |

## Original frontend files moved (content unchanged)

* `frontend/src/api/client.ts` -> `frontend/src/legacy/api/client.ts`
* `frontend/src/components/Icon.tsx` -> `frontend/src/legacy/components/Icon.tsx`
* `frontend/src/components/Layout.tsx` -> `frontend/src/legacy/components/Layout.tsx`
* `frontend/src/components/MapView.tsx` -> `frontend/src/legacy/components/MapView.tsx`
* `frontend/src/components/ui.tsx` -> `frontend/src/legacy/components/ui.tsx`
* `frontend/src/config.ts` -> `frontend/src/legacy/config.ts`
* `frontend/src/hooks/useApi.ts` -> `frontend/src/legacy/hooks/useApi.ts`
* `frontend/src/hooks/useOsmData.ts` -> `frontend/src/legacy/hooks/useOsmData.ts`
* `frontend/src/index.css` -> `frontend/src/legacy/index.css`
* `frontend/src/pages/DigitalTwin.tsx` -> `frontend/src/legacy/pages/DigitalTwin.tsx`
* `frontend/src/pages/Events.tsx` -> `frontend/src/legacy/pages/Events.tsx`
* `frontend/src/pages/Flood.tsx` -> `frontend/src/legacy/pages/Flood.tsx`
* `frontend/src/pages/Overview.tsx` -> `frontend/src/legacy/pages/Overview.tsx`
* `frontend/src/pages/Parking.tsx` -> `frontend/src/legacy/pages/Parking.tsx`
* `frontend/src/pages/Planned.tsx` -> `frontend/src/legacy/pages/Planned.tsx`
* `frontend/src/pages/Prediction.css` -> `frontend/src/legacy/pages/Prediction.css`
* `frontend/src/pages/Prediction.tsx` -> `frontend/src/legacy/pages/Prediction.tsx`
* `frontend/src/pages/Traffic.tsx` -> `frontend/src/legacy/pages/Traffic.tsx`
* `frontend/src/pages/Weather.tsx` -> `frontend/src/legacy/pages/Weather.tsx`
* `frontend/src/types/api.ts` -> `frontend/src/legacy/types/api.ts`

## Files created

**backend/app** (26)

* `backend/app/auth/__init__.py`
* `backend/app/auth/manage.py`
* `backend/app/auth/middleware.py`
* `backend/app/auth/policy.py`
* `backend/app/auth/runtime.py`
* `backend/app/auth/service.py`
* `backend/app/core/config.py`
* `backend/app/core/database.py`
* `backend/app/core/geo.py`
* `backend/app/core/security.py`
* `backend/app/core/study_area.py`
* `backend/app/core/ttl_cache.py`
* `backend/app/routes/alerts.py`
* `backend/app/routes/auth.py`
* `backend/app/routes/flood_evidence.py`
* `backend/app/routes/intelligence.py`
* `backend/app/routes/rainfall.py`
* `backend/app/routes/scenario.py`
* `backend/app/services/adapters.py`
* `backend/app/services/alert_service.py`
* `backend/app/services/documented_facts.py`
* `backend/app/services/intelligence_service.py`
* `backend/app/services/projection.py`
* `backend/app/services/rainfall_series.py`
* `backend/app/services/scenario_engine.py`
* `backend/app/services/spatial_facts.py`

**backend/scripts** (2)

* `backend/scripts/build_extended_rainfall_series.py`
* `backend/scripts/fetch_flood_evidence.py`

**backend/tests** (14)

* `backend/tests/__init__.py`
* `backend/tests/engine_helpers.py`
* `backend/tests/fixtures/existing_api_baseline.json`
* `backend/tests/helpers.py`
* `backend/tests/regression_utils.py`
* `backend/tests/test_app_integration.py`
* `backend/tests/test_auth_service.py`
* `backend/tests/test_data_integrity.py`
* `backend/tests/test_flood_evidence.py`
* `backend/tests/test_policy.py`
* `backend/tests/test_projection_intelligence_alerts.py`
* `backend/tests/test_scenario_engine.py`
* `backend/tests/test_security_core.py`
* `backend/tests/tools/record_baseline.py`

**data/processed** (3)

* `data/processed/flood/evidence/flood_evidence_register.json`
* `data/processed/weather/ajit_singh_nagar_precipitation_daily_extended.csv`
* `data/processed/weather/ajit_singh_nagar_precipitation_daily_extended_metadata.json`

**data/sqlite** (1)

* `data/sqlite/README.md`

**docs** (1)

* `docs/FLOOD_EVIDENCE_INVESTIGATION.md`

**docs/preservation** (1)

* `docs/preservation/original_data_manifest.sha256`

**frontend/src** (51)

* `frontend/src/api/http.ts`
* `frontend/src/api/types.ts`
* `frontend/src/auth/AuthContext.tsx`
* `frontend/src/components/charts/Charts.tsx`
* `frontend/src/components/map/MapCanvas.tsx`
* `frontend/src/components/ui/ErrorBoundary.tsx`
* `frontend/src/components/ui/Icon.tsx`
* `frontend/src/components/ui/LogoMark.tsx`
* `frontend/src/components/ui/kit.tsx`
* `frontend/src/config/app.ts`
* `frontend/src/config/managers.ts`
* `frontend/src/dashboard/context.tsx`
* `frontend/src/dashboard/data.ts`
* `frontend/src/dashboard/modules/flood.tsx`
* `frontend/src/dashboard/modules/parking.tsx`
* `frontend/src/dashboard/modules/traffic.tsx`
* `frontend/src/dashboard/modules/weather.tsx`
* `frontend/src/dashboard/sections/Alerts.tsx`
* `frontend/src/dashboard/sections/DataAnalysis.tsx`
* `frontend/src/dashboard/sections/Explanation.tsx`
* `frontend/src/dashboard/sections/LiveMonitoring.tsx`
* `frontend/src/dashboard/sections/Overview.tsx`
* `frontend/src/dashboard/sections/Prediction.tsx`
* `frontend/src/dashboard/sections/Reports.tsx`
* `frontend/src/dashboard/shared/AlertsView.tsx`
* `frontend/src/dashboard/shared/EventsTimeline.tsx`
* `frontend/src/dashboard/shared/ExplanationView.tsx`
* `frontend/src/dashboard/shared/Generic.tsx`
* `frontend/src/dashboard/shared/IntelligencePanels.tsx`
* `frontend/src/dashboard/shared/ManagerMap.tsx`
* `frontend/src/dashboard/shared/ReportBuilder.tsx`
* `frontend/src/dashboard/shared/ScenarioWorkbench.tsx`
* `frontend/src/dashboard/useTab.ts`
* `frontend/src/data/query.ts`
* `frontend/src/layouts/DashboardShell.tsx`
* `frontend/src/legacy/App.tsx`
* `frontend/src/legacy/api/endpoints.ts`
* `frontend/src/legacy/lib/geo.ts`
* `frontend/src/legacy/main.tsx`
* `frontend/src/lib/format.ts`
* `frontend/src/pages/Forbidden.tsx`
* `frontend/src/pages/Login.tsx`
* `frontend/src/pages/NotFound.tsx`
* `frontend/src/pages/SelectManager.tsx`
* `frontend/src/pages/Welcome.tsx`
* `frontend/src/router/router.tsx`
* `frontend/src/styles/base.css`
* `frontend/src/styles/components.css`
* `frontend/src/styles/dashboard.css`
* `frontend/src/styles/public.css`
* `frontend/src/styles/tokens.css`

## Preserved

All 222 original files under `data/` are byte-identical to the upload (checked by `backend/tests/test_data_integrity.py` against `docs/preservation/original_data_manifest.sha256`). The original rainfall CSVs were never edited; the extended series is a new file.

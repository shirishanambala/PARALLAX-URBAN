# Testing report (updated edition)

Date of testing: 2026-12-21. Be aware of **what the test environment could and could not do**: it had no internet access
and could not run the project's Windows-only virtual environment or `node_modules`. Results below are labelled accordingly.
Anything marked "Not tested" should be checked on your computer with the commands in `START_HERE.md`.

## Test environment and its substitutes

| Needed | Used here | Effect on the evidence |
|---|---|---|
| FastAPI + Pydantic | **A small stand-in** implementing only the FastAPI features this project uses, on top of the **real Starlette** (taken from the project's own virtual environment), served by real Uvicorn | The project's real route files, services, middleware and data were exercised. Real FastAPI itself was **not** run. I did read the real FastAPI source in your environment to confirm the APIs I rely on (`add_api_route`, `Request`, `TestClient`, the empty-path rule) |
| Vite build and `npm run lint` (oxlint) | TypeScript 6.0.3 with the project's strict `tsconfig`, an **esbuild** production-style bundle (code-split) and headless **Chromium** | Type safety and real browser behaviour verified. **`vite build`, `vite dev` and `oxlint` were not run** |
| Open-Meteo | Offline, plus a synthetic Open-Meteo-shaped payload in the test server only | The live feed was never contacted. Charts were tested with synthetic values; failure handling was tested with the feed unreachable |
| Map tiles | Not available offline | Base-map tiles were not tested. Vector layers, bounds and markers were |

## Results

| Suite | Result |
|---|---|
| Backend unit, HTTP and regression tests (`python -m unittest discover -s tests`) | **154 of 154 passed** |
| Browser suite, simulated weather provider (Chromium) | **77 of 77 checks passed** |
| Browser suite, weather provider unreachable | **9 of 9 checks passed** |
| TypeScript strict type check (app and Vite config) | **0 errors** (68 files; an injected error was caught, so the checker was verified to work) |
| Backend tracebacks in server logs during browser runs | **0** |
| Console errors or page errors in the browser | **0** |

Backend test modules: security core 8, role policy 12, auth service 20, scenario engine 32, projection/readiness/signals/alerts 24,
data integrity and rainfall series 18, flood evidence 11, HTTP integration, role matrix and regression 29.

## Coverage against the 19 requested areas

| # | Area | Status | Evidence |
|---|---|---|---|
| 1 | Frontend startup | Tested (bundle served and loaded in Chromium) | `vite dev` itself not run |
| 2 | Backend startup | Tested under the stand-in; real Uvicorn served it | Real FastAPI not run |
| 3 | Manager selection | Tested in the browser | |
| 4 | Manager authentication | Tested: wrong password, wrong workspace, malformed input, lockout, rate limit, cookie flags, relogin, logout, tampered cookie, idle and absolute expiry (controllable clock), disabled and reset accounts | HTTPS `Secure` cookie not tested |
| 5 | Role-based access | Tested: every probe for every role (incl. events write), CSRF, default deny, path tricks; browser redirects to a "forbidden" page; server refuses with 403 | |
| 6 | Dashboard navigation | Tested: 4 managers x 7 sections, no errors or junk values | |
| 7 | Existing API functionality | Tested: 35 file-based endpoints compared with the recorded behaviour of the **original** backend (identical bodies apart from three documented, intentional differences) | Live-data endpoints compared by shape only where offline |
| 8 | New API functionality | Tested | |
| 9 | GIS map rendering | Tested: Leaflet map, study-area outline, context margin, road classes, hazard polygons, breach point, event markers, scenario overlays, click-to-place event | Base tiles not tested |
| 10 | Weather integration | **Partly**: simulated payloads and the unreachable-feed behaviour tested; live Open-Meteo **not** tested | Run it online to confirm |
| 11 | Cross-module data flow | Tested: shared engine, role projection, signals, readiness matrix | |
| 12 | What-if scenario execution | Tested at unit, HTTP and browser level, including offline | |
| 13 | Prediction and explanation outputs | Tested: baselines on real data, evaluation, explanation steps, rule-based label | |
| 14 | Alerts | Tested: rules, provisional labelling, no severity, acknowledgement per role, forecast outage notice | With a simulated forecast |
| 15 | Data limitations | Tested explicitly (see next section) | |
| 16 | Responsive layouts | **Partly**: desktop 1440 px and mobile 390 px tested (no horizontal overflow on the pages checked, bottom navigation) | Tablet widths not browser-tested |
| 17 | React console errors | None observed | |
| 18 | Backend errors | None observed | |
| 19 | Regression | Tested: API regression, data checksums (222 original data files byte-identical) | |

## Data limitations that are tested

* Items with no data report `not_estimable`, contain no numbers, and state a reason and what would enable them.
* A failed live forecast becomes a visible notice or an error on that one question; other questions still answer. A crashing domain is isolated.
* The rainfall series gap (319 days) and staleness are reported and never filled.
* An event outside the study area is used as context only; hypothetical events outside it are rejected.
* The flood endpoint's "0 mm when the feed failed" behaviour is not shown as zero rain.
* A documented fact is checked against the project's records so the two cannot drift apart.

## Defects found by testing, and fixed

1. **GIS responses are wrapped** (`data` / `geojson`), which crashed the Flood and Traffic overviews. Fixed in the API layer.
2. **Cross-role requests**: report and "no model" panels requested other managers' endpoints (refused with 403). Fixed: hooks are role-gated.
3. **Contrast defect**: gradient buttons had light text (a global link colour overrode the navy label). Fixed.
4. Engine text contained hard-coded counts (road names, road lines, parking features). Now computed from the data.
5. `/api/prediction/models` printed a hard-coded dataset name and date range. Now reports the real file.
6. A style collision made sidebar status dots render as large circles. Fixed.
7. The register entry for the APSAC mirror did not state its limits. Fixed.
8. Several test-harness mistakes (regex, off-screen click, fixture shape) were corrected; none affected the product.

## Corrections to my own earlier statements

* The "334.2 mm" Vijayawada figure is an **event-period** figure in the project's records, not a daily value. The only documented daily figure is 177.2 mm (Prakasam Barrage, 2024-08-31); the reanalysis series maximum is 175.2 mm on the same date. My earlier suggestion that the reanalysis "underestimates extremes" was unsupported.
* The Krishna and reservoir flood polygons are described in earlier documents as "in the study area". Geometrically they are not (nearest edge about 1.25 km); only the documented breach point is inside.
* An earlier draft of the evidence register stated a specific breach date that the project's records do not contain; it was removed.

## Not tested (please check on your machine)

`vite dev` / `vite build` / `npm run lint`; live Open-Meteo and live APSDMA calls; real FastAPI startup (the install is yours); HTTPS
and the `Secure` cookie; map tiles; tablet widths; multi-worker deployment; the download of NRSC/APSAC maps and the gap-fill
of the rainfall series (both need internet); any browser other than Chromium. There are no frontend unit tests in the project
(no test runner is installed); the browser checks above were run with a sandbox harness that is not part of the archive.

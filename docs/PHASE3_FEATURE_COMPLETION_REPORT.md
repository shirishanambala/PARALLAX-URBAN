# Feature completion report

Status key: **Done** = implemented and tested (see the testing report for the exact environment).
**Done, with substitutes** = implemented and tested only with the sandbox substitutes described there (simulated weather payloads, FastAPI stand-in).
**Partial** = works for part of the requirement. **Honestly unavailable** = the data does not exist, and the interface says so.
**Pending** = not built.

## Application workflow (Part 3)

| Requirement | Status |
|---|---|
| Welcome page with the signature gradient hero | Done |
| Four manager selection cards with honest data-status chips | Done |
| Individual manager login pages (role-specific) | Done |
| Backend authentication (scrypt hashes, SQLite sessions, lockout, rate limit, CSRF, audit log, logout, idle and absolute expiry) | Done (HTTPS cookie flag not tested) |
| Role-based access enforced by the server, with default deny | Done |
| Dedicated dashboard per manager with the seven required sections | Done |

## Design (Part 2)

| Requirement | Status |
|---|---|
| Palette and signature gradient on hero, primary buttons, selected navigation, highlights | Done |
| Navy sidebar, clean light dashboard canvas, consistent cards, responsive layouts | Done (desktop and mobile browser-tested, tablet not) |
| Accessible contrast: navy text on gradient fills, deeper variants for text on light backgrounds | Done (ratios computed; one violation found and fixed) |
| Charts and interactive GIS maps from real responses | Done (own SVG charts, Leaflet; every chart has a table view) |
| Modern typography | Partial: system font stack (Segoe UI Variable), no custom web fonts (could not be installed) |

## Manager dashboards (Part 4)

| Manager | Requirement | Status |
|---|---|---|
| Weather | Current weather, forecast | Done, with substitutes (live feed untested) |
| Weather | Historical rainfall, rainfall trends | Done (monthly totals, threshold-day counts, date ranges, real data) |
| Weather | Weather prediction | Done as labelled **baselines** (persistence, moving average) with evaluation; no trained model exists |
| Weather | Weather-related urban impact | Done through the shared scenario (rule-based indicator, history frequency, documented analogue); not a simulation |
| Flood | Historical flood information | Done: documented September 2024 record and the evidence register |
| Flood | Flood-related GIS layers | Done: breach point and context hazard polygons on the map |
| Flood | Rainfall analysis | Done (history); live rainfall Done, with substitutes |
| Flood | Flood-prone locations | **Partial**: the documented breach point and hazard-polygon proximity only; no dataset of flood-prone locations exists |
| Flood | River and flood information | **Honestly unavailable**: manual-access sources are listed; no gauge or flood-extent feed |
| Flood | Flood risk assessment | **Partial**: provisional rainfall indicator plus hazard proximity; there is no flood risk model |
| Traffic | Road network and classification | Done (OSM, by class, on the map) |
| Traffic | Available traffic information, readiness | Done: source catalogue and readiness views |
| Traffic | Event-related traffic analysis | Done: proximity of roads to an event and documented affected roads (text) |
| Traffic | Weather-related traffic impact; cross-module congestion | **Honestly unavailable**: congestion and delay are "Not estimable" (no observations) |
| Traffic | Flood-related road accessibility | **Partial**: roads near the documented breach point, documented NH-65 closure; no inundation data |
| Parking | Parking information, locations and sources | Done as a source catalogue; **no verified parking locations exist** (0 in OSM) |
| Parking | Event, weather and traffic-related parking impact | **Honestly unavailable**: demand, occupancy and access are "Not estimable"; the documented Dasara record is shown as an analogue |

## Shared intelligence engine (Part 5)

| Requirement | Status |
|---|---|
| One shared engine over weather, flood, traffic, parking, events and GIS | Done |
| Manager-specific results from the same scenario, with role-projected detail | Done (leak tests for every role) |
| Cross-module signals and a data-readiness matrix | Done |
| Sources, evidence type, confidence and limitations on every result | Done: confidence is a count of answered questions and an evidence type, never an invented percentage |

## What-if scenario engine (Part 6)

| Parameter or output | Status |
|---|---|
| Rainfall intensity (single-day total) and date | Done |
| Event occurrence (documented, or hypothetical inside the study area) | Done |
| Road-closure assumptions | Done as arithmetic on road length; no traffic or detour model |
| Event size | **Not supported**, stated in the form with the reason (no data or model) |
| Parking capacity changes | **Not supported**, stated in the form (no verified capacity baseline) |
| Baseline versus scenario comparison, affected modules, spatial impact, evidence, limitations | Done |
| "Not estimable" with a reason where data is missing | Done |
| Modular for future machine learning | Done (per-domain assessors) |
| Saving scenarios on the server | Pending: results are kept in the browser session only |

## Prediction, explanation, alerts (Part 7)

| Requirement | Status |
|---|---|
| Distinguish model predictions, baselines, derived indicators, scenario estimates, provider forecasts | Done (legend on the Prediction page; no trained model exists) |
| AI Explanation labelled "Rule-Based – No LLM"; no chatbot | Done |
| Alerts from validated rules with source, location, evidence, timestamp, acknowledgement | Done |
| Severity | Intentionally withheld: thresholds are provisional and unvalidated |
| Operational warnings | None are issued; everything is labelled "not an official warning" |

## Historical flood evidence (Part 8)

| Requirement | Status |
|---|---|
| Investigate and preserve available evidence; register of sources, dates and limits | Done (`docs/FLOOD_EVIDENCE_INVESTIGATION.md`, register, API and dashboard view) |
| Distinguish occurrence evidence from street-level observations | Done |
| Download NRSC/ISRO and APSAC maps | **Pending**: no internet in the build environment; a safe script is provided |
| Georeference satellite maps and validate coverage | **Pending**: needs the downloaded files; procedure documented |
| No fabricated depth, duration, buildings or street-level inundation | Done (tested): modelled depths are never displayed |

## Backend and decisions (Parts 9 and 10)

| Item | Status |
|---|---|
| SQLite credentials and sessions at `data/sqlite/parallax.db`, created at runtime | Done |
| Protected endpoints, documented additive API | Done (`PHASE3_API_ADDITIONS.md`) |
| Only the Traffic Manager may create, edit and delete events (server-enforced) | Done |
| Event management screen | **Pending**: not in the required navigation |
| Extended rainfall series as a new validated file | Done from existing files; **the 2025-01-01 to 2025-11-15 gap remains** until the builder is run with internet |
| Provisional thresholds not published as warnings | Done |
| New frontend libraries checked against React 19 | None added, so nothing to verify |
| Configurable map tile provider | Done |

## Integration (Part 11)

23 of the 44 original endpoints (22 data endpoints and `/health`) are used by the new interface; the other 21 stay available and unchanged (several are redundant,
for example "unavailable" placeholders, or have no screen in the required navigation). 12 new endpoints were added.
No decorative buttons: controls either act or are shown as unavailable with a reason.
Loading, error, empty and unavailable states exist for every data panel.

## Still pending or recommended next

* Run `vite build` and `npm run lint` and the browser checks on your machine.
* Fill the 2025 rainfall gap; download and georeference the satellite maps.
* Have a domain expert validate the rainfall thresholds; only then consider assigning severity.
* Add verified traffic and parking data sources; the interface will pick them up where the readiness views say.
* An event management screen for the Traffic Manager; server-side scenario history if required.
* Tablet-width browser testing; an accessibility audit with a screen reader.

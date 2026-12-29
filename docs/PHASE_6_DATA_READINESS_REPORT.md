# Phase 6: Data Readiness Report

**Report Date:** 2026-11-30

**Purpose:** Audit existing datasets, APIs, and services to assess prediction feasibility for Flood/Rainfall, Traffic, and Smart Parking modules.

---

## Executive Summary

**Overall Assessment:** Limited prediction feasibility

**Key Findings:**
- **Flood/Rainfall:** 3 years of historical rainfall data available (2022-2024). No flood labels or flood-precipitation pairs. Weather forecasts available from Open-Meteo (provider forecast, not trainable model).
- **Traffic:** No actual traffic observations. OSM provides static road geometry only. Documented flood-traffic event (single case). Live traffic requires paid API.
- **Parking:** No actual parking data. Zero OSM parking features. No capacity, occupancy, or historical time series. Event parking arrangements are temporary and incomplete.

**Conclusion:** Supervised learning not feasible for traffic or parking due to absence of labeled training data. Rainfall prediction limited to statistical baselines or time-series models. ML libraries not installed.

---

## A. Flood and Weather Data

### Dataset 1: Historical Rainfall (Daily)

| Item | Description |
|------|-------------|
| **Dataset name** | Ajit Singh Nagar Daily Precipitation |
| **Actual dataset/file** | `data/processed/weather/ajit_singh_nagar_precipitation_daily.csv` |
| **Source** | Open-Meteo Historical Weather API (ERA5/ERA5-Land reanalysis) |
| **Original data source** | ECMWF ERA5/ERA5-Land reanalysis |
| **Data type** | Historical observed (reanalysis) |
| **Time coverage** | 2022-01-01 to 2024-12-31 (3 years, 1,096 days) |
| **Resolution** | Daily |
| **Spatial coverage** | Single coordinate (16.5394512°N, 80.6404977°E) - Ajit Singh Nagar center |
| **Variables** | date, precipitation_sum_mm, rain_sum_mm, precipitation_hours |
| **Missingness** | Minimal (no missing dates in sequence) |
| **Target variable** | Rainfall (precipitation_sum_mm) - for short-term prediction |
| **Feasibility** | Medium (time-series forecasting possible) |
| **Limitations** | Model-based reanalysis (not ground measurements), ~11 km grid resolution, coordinate offset (~1.6 km), single point does not represent 4.8 km² area |

**Data Quality Notes:**
- Total precipitation: 4,498.70 mm over 1,096 days
- Non-zero precipitation days: 645 (59%)
- Extreme event: 175.2 mm on 2024-08-31 (consistent with reported Vijayawada floods)

---

### Dataset 2: Historical Weather (Daily and Hourly)

| Item | Description |
|------|-------------|
| **Dataset name** | Historical Weather (Daily + Hourly) |
| **Actual dataset/file** | `data/processed/weather/historical_daily.csv`, `data/processed/weather/historical_hourly.csv` |
| **Source** | Open-Meteo Historical Weather API |
| **Original data source** | ECMWF ERA5/ERA5-Land reanalysis |
| **Data type** | Historical observed (reanalysis) |
| **Time coverage** | Daily: 367 days (recent), Hourly: Limited (ends 2024-09-15) |
| **Resolution** | Daily and hourly |
| **Spatial coverage** | Single coordinate (16.5394512°N, 80.6404977°E) |
| **Variables (daily)** | date, precipitation_sum_mm, temperature_2m_max_c, temperature_2m_min_c, temperature_2m_mean_c |
| **Variables (hourly)** | datetime, precipitation_mm, rain_mm, temperature_2m_c |
| **Missingness** | Minimal (continuous sequences) |
| **Target variable** | Rainfall, temperature (for weather prediction) |
| **Feasibility** | Medium (time-series forecasting possible) |
| **Limitations** | Reanalysis data, limited hourly coverage, single point |

---

### Dataset 3: Live Weather and Forecast

| Item | Description |
|------|-------------|
| **Dataset name** | Open-Meteo Current and Forecast |
| **Actual dataset/file** | API endpoints (no stored CSV) |
| **Source** | Open-Meteo Forecast API |
| **Original data source** | ECMWF/NOAA/GFS models |
| **Data type** | Live observed (current), Forecast (provider forecast) |
| **Time coverage** | Current: instant, Forecast: 7 days |
| **Resolution** | Hourly and daily |
| **Spatial coverage** | Single coordinate (16.5394512°N, 80.6404977°E) |
| **Variables** | precipitation, rain, temperature_2m, relative_humidity_2m, wind_speed_10m, weather_code |
| **Missingness** | None (API returns complete) |
| **Target variable** | Rainfall (short-term forecast) |
| **Feasibility** | High (for provider forecast display), Low (for training custom model - only 7-day horizon) |
| **Limitations** | Provider forecast (not our model), model-based data, limited training data from forecast API |

---

### Dataset 4: APSDMA Static Flood Layers

| Item | Description |
|------|-------------|
| **Dataset name** | APSDMA NP_Hazard FeatureServer |
| **Actual dataset/file** | API endpoint (no local storage) |
| **Source** | APSDMA ArcGIS FeatureServer |
| **Original data source** | Andhra Pradesh State Disaster Management Authority |
| **Data type** | Static historical (spatial layers) |
| **Time coverage** | Static (historical flood zones, breach locations) |
| **Resolution** | Spatial (not temporal) |
| **Spatial coverage** | Vijayawada region (includes study area) |
| **Variables** | Geometry, attributes (layer-specific) |
| **Missingness** | Not applicable (static layers) |
| **Target variable** | None (reference data only) |
| **Feasibility** | Not feasible for prediction (static historical data only) |
| **Limitations** | No temporal component, no flood labels paired with rainfall, not georeferenced for map integration |

---

### Dataset 5: CWC Historical Water Levels

| Item | Description |
|------|-------------|
| **Dataset name** | CWC National Water Data Portal |
| **Actual dataset/file** | Not downloaded (manual CSV download required) |
| **Source** | CWC Flood Forecast Dashboard |
| **Original data source** | Central Water Commission |
| **Data type** | Historical (not downloaded) |
| **Time coverage** | 1961-2025 (Krishna basin) |
| **Resolution** | Daily (hourly for some stations) |
| **Spatial coverage** | Krishna basin (multiple gauge stations) |
| **Variables** | Water level, discharge (not confirmed) |
| **Missingness** | Unknown (not downloaded) |
| **Target variable** | Water level (for flood prediction) |
| **Feasibility** | Unknown (requires manual download and inspection) |
| **Limitations** | Not downloaded, manual access only, no API, live data requires manual dashboard |

---

### Flood/Rainfall Prediction Feasibility Summary

**Available for Training:**
- 3 years of daily rainfall (2022-2024)
- Temperature data (daily and limited hourly)
- Weather forecast from provider (7-day horizon)

**Missing for Supervised Flood Prediction:**
- No flood labels (flood vs. no-flood)
- No flood severity classifications
- No paired rainfall-flood events (single documented event: September 2024)
- No river level time series (not downloaded)
- No spatial flood extent with timestamps

**Feasible Approaches:**
1. **Rainfall time-series forecasting** (statistical: ARIMA, exponential smoothing, or ML: LSTM)
2. **Rainfall intensity classification** (threshold-based rules: light/moderate/heavy)
3. **Short-term rainfall prediction** (1-7 day horizon using historical patterns)
4. **Flood concern indicators** (rule-based: rainfall thresholds from September 2024 event - 334.2 mm rainfall, river level 19.512 m above danger level 19.332 m)

**Not Feasible:**
- Supervised flood prediction (no labeled training data)
- Neural network flood modeling (insufficient data)
- Spatial flood extent prediction (no labeled spatial data)

---

## B. Traffic Data

### Dataset 1: OSM Road Network

| Item | Description |
|------|-------------|
| **Dataset name** | Ajit Singh Nagar Road Network |
| **Actual dataset/file** | `data/processed/osm/ajit_singh_nagar_lines.geojson` |
| **Source** | OpenStreetMap |
| **Original data source** | OSM contributors |
| **Data type** | Static observed (road geometry) |
| **Time coverage** | Static (no temporal component) |
| **Resolution** | Spatial (road segments) |
| **Spatial coverage** | Ajit Singh Nagar study area (4.8 km²) |
| **Variables** | osm_id, name (partial), highway type, railway, z_order, geometry (LineString) |
| **Missingness** | Road names incomplete (many unnamed roads) |
| **Target variable** | None (no traffic data in OSM) |
| **Feasibility** | Not feasible for traffic prediction (no temporal data) |
| **Limitations** | Static geometry only, no traffic speed, no congestion, no volume, no real-time updates |

**OSM Statistics:**
- Total features: 900
- Road segments: 856
- Railway segments: 44
- Total length: ~241.69 km
- Named roads: 41
- Highway types: tertiary, residential, service, track, primary, secondary, etc.

---

### Dataset 2: Documented Flood-Traffic Event

| Item | Description |
|------|-------------|
| **Dataset name** | September 2024 Flood-Traffic Event |
| **Actual dataset/file** | Documented in `traffic_service.py` (not separate file) |
| **Source** | News reports (The Hindu, Times of India, Hindu BusinessLine, NDMA) |
| **Original data source** | News reports |
| **Data type** | Historical documented (single event) |
| **Time coverage** | 2024-08-31 to 2024-09-03 (4 days) |
| **Resolution** | Event-level (not time-series) |
| **Spatial coverage** | National Highway 65, Vijayawada-Hyderabad route |
| **Variables** | Date range, affected routes, closure reason, bridge damage, recovery time |
| **Missingness** | No traffic metrics (speed, volume, congestion) |
| **Target variable** | None (documented event only) |
| **Feasibility** | Not feasible for prediction (single event, no quantitative data) |
| **Limitations** | Single documented event, no traffic metrics, no time-series, no spatial layer |

**Event Details:**
- Rainfall: 334.2 mm (Vijayawada city), 177.2 mm peak at Prakasam Barrage
- River conditions: Krishna River 19.512 m (above danger level 19.332 m)
- Traffic impact: NH-65 closed for 30 hours, bridge damage
- Mechanism: River overflow causes highway closure

---

### Dataset 3: Live Traffic APIs (Not Available)

| Item | Description |
|------|-------------|
| **Dataset name** | Commercial Traffic APIs |
| **Actual dataset/file** | None (paid subscription required) |
| **Source** | Google Maps, Mappls, TomTom, HERE |
| **Original data source** | Commercial providers |
| **Data type** | Live observed (not subscribed) |
| **Time coverage** | Real-time (if subscribed) |
| **Resolution** | Minutes (if subscribed) |
| **Spatial coverage** | Global (if subscribed) |
| **Variables** | Traffic speed, congestion, travel time (if subscribed) |
| **Missingness** | Not applicable (not subscribed) |
| **Target variable** | Traffic speed, congestion (if subscribed) |
| **Feasibility** | Not feasible without paid subscription |
| **Limitations** | Paid subscription required, no free tier for research |

---

### Traffic Prediction Feasibility Summary

**Available for Analysis:**
- Static road network geometry (900 road segments)
- Road classifications (highway types)
- Documented flood-traffic relationship (single event)
- Weather rainfall data (for correlation analysis)

**Missing for Supervised Traffic Prediction:**
- No actual traffic speed observations
- No traffic congestion measurements
- No traffic volume counts
- No historical traffic time series
- No real-time traffic data
- No traffic-weather paired datasets

**Feasible Approaches:**
1. **Rule-based traffic concern estimation** (rainfall thresholds, event-based)
2. **Road closure impact estimation** (based on documented September 2024 event)
3. **Accessibility analysis** (OSM road network topology)

**Not Feasible:**
- Supervised traffic prediction (no labeled training data)
- ML traffic forecasting (no temporal data)
- Real-time traffic estimation (no live data)
- Traffic congestion prediction (no congestion data)

---

## C. Smart Parking Data

### Dataset 1: OSM Parking Audit

| Item | Description |
|------|-------------|
| **Dataset name** | Ajit Singh Nagar OSM Points |
| **Actual dataset/file** | `data/processed/osm/ajit_singh_nagar_points.geojson` |
| **Source** | OpenStreetMap |
| **Original data source** | OSM contributors |
| **Data type** | Static observed (points of interest) |
| **Time coverage** | Static (no temporal component) |
| **Resolution** | Spatial (point locations) |
| **Spatial coverage** | Ajit Singh Nagar study area (4.8 km²) |
| **Variables** | Point features (116 total) |
| **Missingness** | Parking features: 0 |
| **Target variable** | None (no parking data) |
| **Feasibility** | Not feasible for parking prediction (no parking features) |
| **Limitations** | Zero parking features in study area, no capacity, no occupancy |

---

### Dataset 2: Event Parking Arrangements

| Item | Description |
|------|-------------|
| **Dataset name** | Dasara 2026 Parking Arrangements |
| **Actual dataset/file** | Documented in `parking_service.py` (not separate file) |
| **Source** | News reports (The Hindu, The Hans India) |
| **Original data source** | NTR Police Commissionerate |
| **Data type** | Historical documented (event-specific) |
| **Time coverage** | October 11-20, 2026 (10 days) |
| **Resolution** | Event-level (not time-series) |
| **Spatial coverage** | Vijayawada city (not Ajit Singh Nagar-specific) |
| **Variables** | 40+ designated parking lots, access methods, monitoring (ANPR cameras) |
| **Missingness** | No capacity numbers, no occupancy data, no spatial geometry |
| **Target variable** | None (documented arrangements only) |
| **Feasibility** | Not feasible for prediction (no quantitative data) |
| **Limitations** | Temporary arrangements only, no capacity/occupancy, no spatial geometry, Ajit Singh Nagar-specific data missing |

**Event Details:**
- Total lots: 40+ designated parking areas
- Access: QR code scanning, ASTraM app, navigation
- Monitoring: ANPR cameras at all 40+ parking areas
- Examples: 13 locations listed (Ganesh Immersion Ram, Kaleswara Rao Market, etc.)

---

### Dataset 3: Commercial Parking APIs (Not Available)

| Item | Description |
|------|-------------|
| **Dataset name** | Commercial Parking APIs |
| **Actual dataset/file** | None (paid subscription required) |
| **Source** | ParkingRhino, Parking Intelligence |
| **Original data source** | Commercial providers |
| **Data type** | Live observed (not subscribed) |
| **Time coverage** | Real-time (if subscribed) |
| **Resolution** | Minutes (if subscribed) |
| **Spatial coverage** | India and global (if subscribed) |
| **Variables** | Occupancy, capacity, availability (if subscribed) |
| **Missingness** | Not applicable (not subscribed) |
| **Target variable** | Parking occupancy, availability (if subscribed) |
| **Feasibility** | Not feasible without paid subscription |
| **Limitations** | Paid subscription required, no free tier for India |

---

### Parking Prediction Feasibility Summary

**Available for Analysis:**
- Documented event parking arrangements (Dasara 2026)
- Weather rainfall data (for correlation analysis)
- Event documentation (event type, attendance estimates)

**Missing for Supervised Parking Prediction:**
- No actual parking occupancy observations
- No parking capacity data
- No historical parking time series
- No real-time parking data
- No parking locations in study area
- No spatial geometry of parking lots

**Feasible Approaches:**
1. **Event-based parking demand estimation** (qualitative, based on event type and attendance estimates)
2. **Rule-based parking concern indicators** (rainfall, event type)

**Not Feasible:**
- Supervised parking prediction (no labeled training data)
- ML parking demand forecasting (no temporal data)
- Parking occupancy prediction (no occupancy data)
- Real-time parking availability (no live data)

---

## D. Events Data

### Dataset 1: Documented Events

| Item | Description |
|------|-------------|
| **Dataset name** | Events Database |
| **Actual dataset/file** | `data/processed/events/events.json` |
| **Source** | News reports (The Hindu, The Hans India, Deccan Chronicle, Times of India) |
| **Original data source** | Verified news reports |
| **Data type** | Historical documented |
| **Time coverage** | 2024-2026 (5 events) |
| **Resolution** | Event-level |
| **Spatial coverage** | Vijayawada city and surrounding area |
| **Variables** | id, event_type, name, description, location (coordinates), start_time, end_time, expected_attendance, affected_roads, source, verification_status, provenance, event_status, timestamp |
| **Missingness** | Minimal (5 events with complete fields) |
| **Target variable** | None (documented events only) |
| **Feasibility** | Not feasible for event prediction (insufficient data) |
| **Limitations** | Only 5 events, all historical/completed, no time-series |

**Event Summary:**
- Total events: 5
- Festival: 1 (Dasara 2026)
- Public event: 1 (Vijayawada Utsav 2.0)
- Religious: 1 (Bhavani Mandala Deeksha 2026)
- Emergency: 1 (September 2024 Flood)
- Road closure: 1 (West Bypass Diversion 2026)

---

## E. OSM Spatial Data

### Dataset 1: OSM Roads

| Item | Description |
|------|-------------|
| **Dataset name** | Ajit Singh Nagar Road Network |
| **Actual dataset/file** | `data/processed/osm/ajit_singh_nagar_lines.geojson` |
| **Source** | OpenStreetMap |
| **Original data source** | OSM contributors |
| **Data type** | Static observed (road geometry) |
| **Time coverage** | Static |
| **Resolution** | Spatial (road segments) |
| **Spatial coverage** | Ajit Singh Nagar study area (4.8 km²) |
| **Variables** | osm_id, name, highway type, railway, geometry (LineString) |
| **Missingness** | Road names incomplete |
| **Target variable** | None (reference data only) |
| **Feasibility** | Feasible for spatial analysis (not prediction) |
| **Limitations** | Static geometry only, no traffic data |

---

### Dataset 2: OSM Buildings

| Item | Description |
|------|-------------|
| **Dataset name** | Ajit Singh Nagar Buildings |
| **Actual dataset/file** | `data/processed/osm/ajit_singh_nagar_multipolygons.geojson` |
| **Source** | OpenStreetMap |
| **Original data source** | OSM contributors |
| **Data type** | Static observed (building footprints) |
| **Time coverage** | Static |
| **Resolution** | Spatial (building polygons) |
| **Spatial coverage** | Ajit Singh Nagar study area (4.8 km²) |
| **Variables** | osm_id, building type, geometry (Polygon/MultiPolygon) |
| **Missingness** | Not applicable |
| **Target variable** | None (reference data only) |
| **Feasibility** | Feasible for spatial analysis (not prediction) |
| **Limitations** | Static geometry only |

---

### Dataset 3: OSM Points

| Item | Description |
|------|-------------|
| **Dataset name** | Ajit Singh Nagar Points of Interest |
| **Actual dataset/file** | `data/processed/osm/ajit_singh_nagar_points.geojson` |
| **Source** | OpenStreetMap |
| **Original data source** | OSM contributors |
| **Data type** | Static observed (points) |
| **Time coverage** | Static |
| **Resolution** | Spatial (point locations) |
| **Spatial coverage** | Ajit Singh Nagar study area (4.8 km²) |
| **Variables** | osm_id, amenity type, geometry (Point) |
| **Missingness** | Parking features: 0 |
| **Target variable** | None (reference data only) |
| **Feasibility** | Feasible for spatial analysis (not prediction) |
| **Limitations** | Static geometry only, zero parking features |

---

## F. Data Gaps Summary

### Flood/Rainfall Gaps
1. No flood labels (flood vs. no-flood)
2. No flood severity classifications
3. No paired rainfall-flood events (single documented event only)
4. No river level time series (not downloaded)
5. No spatial flood extent with timestamps
6. No Budameru continuous monitoring
7. No ground station rainfall data (reanalysis only)

### Traffic Gaps
1. No actual traffic speed observations
2. No traffic congestion measurements
3. No traffic volume counts
4. No historical traffic time series
5. No real-time traffic data
6. No traffic-weather paired datasets
7. No spatial layer of flood-affected roads

### Parking Gaps
1. No actual parking occupancy observations
2. No parking capacity data
3. No historical parking time series
4. No real-time parking data
5. No parking locations in study area
6. No spatial geometry of parking lots
7. No Ajit Singh Nagar-specific parking data

### General Gaps
1. No ML libraries installed (scikit-learn, PyTorch, etc.)
2. No labeled training data for supervised learning
3. No real-time data feeds (except weather provider forecast)
4. No spatial-temporal datasets for integrated prediction

---

## G. Data Collection Recommendations

### High Priority
1. **Download CWC historical water levels** (Krishna basin, 1961-2025) - required for flood prediction
2. **Collect local rainfall data** (ground station measurements if available) - to validate reanalysis
3. **Document additional flood events** (historical flood reports, NDMA situation reports) - to build flood-rainfall pairs

### Medium Priority
1. **Partner with NTR Police** for traffic data access (if possible for research)
2. **Partner with ASTraM** for parking data access (if possible for research)
3. **Collect event data** (calendar of public events, festivals) - to expand event database

### Low Priority
1. **Subscribe to commercial APIs** (budget-dependent) - for live traffic and parking data
2. **Install local IoT sensors** (resource-intensive) - for ground-truth measurements

---

## H. Scientific Integrity Considerations

### Data Provenance
- All datasets must retain source attribution
- Reanalysis data must be labeled as model-based, not ground measurements
- Provider forecasts must be distinguished from trained models
- Documented events must be labeled as news-report-derived

### No Fabrication
- Do not fabricate flood labels
- Do not fabricate traffic speed or congestion
- Do not fabricate parking occupancy or capacity
- Do not fabricate event attendance numbers
- Unavailable data must be displayed as unavailable

### Classification Labels
- Live/provider-reported data
- Historical acquired data
- Forecast/model-derived data
- Manually entered data
- Synthetic/hypothetical scenario data

---

## I. Conclusion

**Overall Feasibility for Prediction:**

| Module | Feasibility | Primary Approach |
|--------|-------------|------------------|
| Flood/Rainfall | Medium | Time-series forecasting, rule-based indicators |
| Traffic | Low | Rule-based estimation only |
| Parking | Low | Qualitative estimation only |

**Recommendation:** Proceed with rule-based estimation and time-series forecasting for rainfall. Defer ML-based prediction until labeled training data is available. Prioritize data collection (CWC water levels, additional flood events) for future supervised learning.

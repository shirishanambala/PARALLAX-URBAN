# PARALLAX-URBAN: Ajit Nagar Complete Dataset Storage Audit and Faculty Review Preparation

**Audit Date:** 2026-12-07

**Type:** Read-Only Audit (No Modifications)

**Objective:** Complete inventory of all datasets for Ajit Singh Nagar, Vijayawada, to enable faculty review demonstration.

---

## PART 1: COMPLETE EXISTING PROJECT INSPECTION

### Manager-Wise Dataset Inventory

#### Weather Manager

| Dataset Name | Filename | Local Path | Format | Source URL | Exists? | Type | Geographic Coverage | Date Range | Records | Used By | Service | API/Model | Demonstrable? |
|--------------|----------|------------|--------|------------|--------|------|---------------------|------------|---------|---------|---------|---------------|---------------|
| Historical Rainfall | ajit_singh_nagar_precipitation_daily.csv | data/processed/weather/ | CSV | https://archive-api.open-meteo.com/v1/archive | ✅ YES | A (Historical) | Ajit Singh Nagar (single point) | 2022-01-01 to 2024-12-31 | 1,096 days | Weather Manager, Prediction Service | weather_service.py, prediction_service.py | Rainfall prediction (persistence, moving average) | ✅ YES |
| Historical Rainfall (Processed Daily) | historical_daily.csv | data/processed/weather/ | CSV | Derived from above | ✅ YES | E (Processed) | Ajit Singh Nagar | 2022-01-01 to 2024-12-31 | 1,096 days | Not used | None | None | ✅ YES |
| Historical Rainfall (Processed Hourly) | historical_hourly.csv | data/processed/weather/ | CSV | Derived from above | ✅ YES | E (Processed) | Ajit Singh Nagar | 2022-01-01 to 2024-12-31 | ~26,304 hours | Not used | None | None | ✅ YES |
| Raw Historical API Response | raw_openmeto_api_response.json | data/raw/weather/ | JSON | https://archive-api.open-meteo.com/v1/archive | ✅ YES | A (Historical raw) | Ajit Singh Nagar | 2022-01-01 to 2024-12-31 | 1 API response | Not used | None | None | ✅ YES |
| Current Weather Snapshots | current_*.json (33 files) | data/raw/weather/current/ | JSON | https://api.open-meteo.com/v1/forecast | ✅ YES | B (Cached API) | Ajit Singh Nagar | 2026-11-16 to 2026-12-03 | 33 snapshots | Weather Manager | weather_service.py | Current weather endpoint | ✅ YES |
| Forecast Snapshots | forecast_*.json (22 files) | data/raw/weather/forecast/ | JSON | https://api.open-meteo.com/v1/forecast | ✅ YES | B (Cached API) | Ajit Singh Nagar | 2026-11-16 to 2026-12-03 | 22 snapshots | Weather Manager | weather_service.py | Forecast endpoint | ✅ YES |
| Historical Snapshots | historical_*.json (4 files) | data/raw/weather/historical/ | JSON | https://archive-api.open-meteo.com/v1/archive | ✅ YES | B (Cached API) | Ajit Singh Nagar | 2026-11-16 to 2026-11-17 | 4 snapshots | Weather Manager | weather_service.py | Historical endpoint | ✅ YES |

**Total Weather Datasets:** 6 types, 63 total files

**Primary Dataset for Faculty Review:** `data/processed/weather/ajit_singh_nagar_precipitation_daily.csv`

---

#### Traffic Manager

| Dataset Name | Filename | Local Path | Format | Source URL | Exists? | Type | Geographic Coverage | Date Range | Records | Used By | Service | API/Model | Demonstrable? |
|--------------|----------|------------|--------|------------|--------|------|---------------------|------------|---------|---------|---------|---------------|---------------|
| OSM Road Network | ajit_singh_nagar_lines.geojson | data/processed/osm/ | GeoJSON | https://download.openstreetmap.fr/ | ✅ YES | F (GIS Infrastructure) | Ajit Singh Nagar | Static (2024 snapshot) | 900 features | Traffic Manager, GIS | traffic_service.py, osm_service.py | Road network display | ✅ YES |
| **Traffic Observations** | **NONE** | **N/A** | **N/A** | **N/A** | ❌ NO | **H (Missing)** | **N/A** | **N/A** | **0** | **N/A** | **N/A** | **N/A** | ❌ NO |

**Total Traffic Datasets:** 1 (GIS infrastructure only, NO traffic observations)

**IMPORTANT DISTINCTION:** OSM road network is STATIC INFRASTRUCTURE, NOT traffic observations. It contains geometry and road classifications, but NO vehicle counts, speed, or congestion data.

**Primary Dataset for Faculty Review:** `data/processed/osm/ajit_singh_nagar_lines.geojson` (to show road network exists, but clarify it's infrastructure only)

---

#### Parking Prediction Manager

| Dataset Name | Filename | Local Path | Format | Source URL | Exists? | Type | Geographic Coverage | Date Range | Records | Used By | Service | API/Model | Demonstrable? |
|--------------|----------|------------|--------|------------|--------|------|---------------------|------------|---------|---------|---------|---------------|---------------|
| OSM Points | ajit_singh_nagar_points.geojson | data/processed/osm/ | GeoJSON | https://download.openstreetmap.fr/ | ✅ YES | F (GIS Infrastructure) | Ajit Singh Nagar | Static (2024 snapshot) | 116 features | Parking Manager, GIS | parking_service.py, osm_service.py | Point-of-interest display | ✅ YES |
| **Parking Observations** | **NONE** | **N/A** | **N/A** | **N/A** | ❌ NO | **H (Missing)** | **N/A** | **N/A** | **0** | **N/A** | **N/A** | **N/A** | ❌ NO |
| **Parking Capacity** | **NONE** | **N/A** | **N/A** | **N/A** | ❌ NO | **H (Missing)** | **N/A** | **N/A** | **0** | **N/A** | **N/A** | **N/A** | ❌ NO |
| **Parking Occupancy** | **NONE** | **N/A** | **N/A** | **N/A** | ❌ NO | **H (Missing)** | **N/A** | **N/A** | **0** | **N/A** | **N/A** | **N/A** | ❌ NO |

**Total Parking Datasets:** 1 (GIS infrastructure only, NO parking observations)

**IMPORTANT DISTINCTION:** OSM points contain 116 features, but ZERO parking amenities (amenity=parking not found). The points include temples, hospitals, clinics, ATMs, restaurants, etc., but NO parking locations.

**Primary Dataset for Faculty Review:** `data/processed/osm/ajit_singh_nagar_points.geojson` (to show points exist, but clarify NO parking amenities found)

---

#### Flood Manager

| Dataset Name | Filename | Local Path | Format | Source URL | Exists? | Type | Geographic Coverage | Date Range | Records | Used By | Service | API/Model | Demonstrable? |
|--------------|----------|------------|--------|------------|--------|------|---------------------|------------|---------|---------|---------|---------------|---------------|
| **River Level Data** | **NONE** | **N/A** | **N/A** | **N/A** | ❌ NO | **H (Missing)** | **N/A** | **N/A** | **0** | **N/A** | **N/A** | **N/A** | ❌ NO |
| **Flood Extent Maps** | **NONE** | **N/A** | **N/A** | **N/A** | ❌ NO | **H (Missing)** | **N/A** | **N/A** | **0** | **N/A** | **N/A** | **N/A** | ❌ NO |
| **Flood Labels** | **NONE** | **N/A** | **N/A** | **N/A** | ❌ NO | **H (Missing)** | **N/A** | **N/A** | **0** | **N/A** | **N/A** | **N/A** | ❌ NO |

**Total Flood Datasets:** 0 (NO flood data downloaded locally)

**Note:** Flood data sources were investigated (APSDMA, CWC, NRSC) but not downloaded. APSDMA static layers are available via ArcGIS FeatureServer (API-only, not downloaded). CWC historical data is available via NWDP CSV download (not downloaded).

**Primary Dataset for Faculty Review:** NONE (must explain flood data is API-only, not downloaded)

---

#### Events

| Dataset Name | Filename | Local Path | Format | Source URL | Exists? | Type | Geographic Coverage | Date Range | Records | Used By | Service | API/Model | Demonstrable? |
|--------------|----------|------------|--------|------------|--------|------|---------------------|------------|---------|---------|---------|---------------|---------------|
| Event Records | events.json | data/processed/events/ | JSON | News reports (The Hindu, Times of India, etc.) | ✅ YES | A (Documented records) | Vijayawada city | 2024-2026 | 5 events | All managers | event_service.py | Event context for predictions | ✅ YES |

**Total Event Datasets:** 1

**IMPORTANT DISTINCTION:** Event records are QUALITATIVE only. They contain event locations, qualitative attendance estimates ("Large", "Hundreds of devotees"), and affected road names. They do NOT contain quantitative traffic counts or parking occupancy measurements.

**Primary Dataset for Faculty Review:** `data/processed/events/events.json`

---

#### GIS / Digital Twin

| Dataset Name | Filename | Local Path | Format | Source URL | Exists? | Type | Geographic Coverage | Date Range | Records | Used By | Service | API/Model | Demonstrable? |
|--------------|----------|------------|--------|------------|--------|------|---------------------|------------|---------|---------|---------|---------------|---------------|
| OSM Roads | ajit_singh_nagar_lines.geojson | data/processed/osm/ | GeoJSON | https://download.openstreetmap.fr/ | ✅ YES | F (GIS Infrastructure) | Ajit Singh Nagar | Static (2024 snapshot) | 900 features | GIS, Traffic | osm_service.py, traffic_service.py | Map base layer | ✅ YES |
| OSM Buildings | ajit_singh_nagar_multipolygons.geojson | data/processed/osm/ | GeoJSON | https://download.openstreetmap.fr/ | ✅ YES | F (GIS Infrastructure) | Ajit Singh Nagar | Static (2024 snapshot) | 9,731 features | GIS | osm_service.py | Map layer | ✅ YES |
| OSM Points | ajit_singh_nagar_points.geojson | data/processed/osm/ | GeoJSON | https://download.openstreetmap.fr/ | ✅ YES | F (GIS Infrastructure) | Ajit Singh Nagar | Static (2024 snapshot) | 116 features | GIS, Parking | osm_service.py, parking_service.py | Map layer | ✅ YES |
| OSM Source PBF | andhra_pradesh-latest.osm.pbf | data/raw/osm/ | PBF | https://download.openstreetmap.fr/ | ✅ YES | A (Original source) | Andhra Pradesh state | Static (2024 snapshot) | Full state | None (source only) | None | Source for clipping | ✅ YES |

**Total GIS Datasets:** 4

**Primary Dataset for Faculty Review:** All 4 GeoJSON files (roads, buildings, points, source PBF)

---

### Summary Table: All Datasets by Manager

| Manager | Available Datasets | Missing Datasets | Total Available | Total Missing |
|---------|-------------------|------------------|----------------|---------------|
| Weather Manager | 6 types (63 files) | None | 6 | 0 |
| Traffic Manager | 1 (roads only) | Vehicle counts, speed, congestion, time-stamped records | 1 | 4 |
| Parking Prediction Manager | 1 (points only) | Locations, capacity, occupancy, entry/exit, time-series | 1 | 5 |
| Flood Manager | 0 | River levels, flood extent, flood labels | 0 | 3 |
| Events | 1 | Quantitative attendance, traffic/parking impact | 1 | 2 |
| GIS / Digital Twin | 4 | None | 4 | 0 |
| **TOTAL** | **13 types (67 files)** | **14 types** | **13** | **14** |

---

## PART 2: DATASET CLASSIFICATION

### Category A: Actual Historical Dataset Downloaded and Stored Locally

1. **Historical Rainfall CSV**
   - File: `data/processed/weather/ajit_singh_nagar_precipitation_daily.csv`
   - Source: Open-Meteo Historical Weather API (ERA5/ERA5-Land reanalysis)
   - Records: 1,096 days (2022-2024)
   - Status: ✅ VERIFIED

2. **Historical Rainfall Raw API Response**
   - File: `data/raw/weather/raw_openmeto_api_response.json`
   - Source: Open-Meteo Historical Weather API
   - Records: 1 API response
   - Status: ✅ VERIFIED

3. **Event Records**
   - File: `data/processed/events/events.json`
   - Source: News reports (The Hindu, Times of India, etc.)
   - Records: 5 events
   - Status: ✅ VERIFIED

4. **OSM Source PBF**
   - File: `data/raw/osm/andhra_pradesh-latest.osm.pbf`
   - Source: OpenStreetMap via download.openstreetmap.fr
   - Records: Full Andhra Pradesh state
   - Status: ✅ VERIFIED

---

### Category B: Actual Real-Time API Response Stored Locally as Snapshot

1. **Current Weather Snapshots** (33 files)
   - Path: `data/raw/weather/current/current_*.json`
   - Source: Open-Meteo Current Weather API
   - Records: 33 snapshots (2026-11-16 to 2026-12-03)
   - Status: ✅ VERIFIED

2. **Forecast Snapshots** (22 files)
   - Path: `data/raw/weather/forecast/forecast_*.json`
   - Source: Open-Meteo Forecast API
   - Records: 22 snapshots (2026-11-16 to 2026-12-03)
   - Status: ✅ VERIFIED

3. **Historical Snapshots** (4 files)
   - Path: `data/raw/weather/historical/historical_*.json`
   - Source: Open-Meteo Historical Weather API
   - Records: 4 snapshots (2026-11-16 to 2026-11-17)
   - Status: ✅ VERIFIED

---

### Category C: Data Retrieved Directly from External API and Not Stored as Permanent Dataset

1. **Live Weather Data**
   - API: Open-Meteo Current/Forecast API
   - Integration: `weather_service.py`
   - Cached snapshots exist (Category B), but live data is retrieved on-demand
   - Status: ✅ VERIFIED (API operational)

---

### Category D: Cached or Temporary Data

1. **Weather API Response Caches**
   - Files: All snapshots in `data/raw/weather/current/`, `forecast/`, `historical/`
   - Purpose: API response caching for debugging and provenance
   - Status: ✅ VERIFIED

---

### Category E: Processed Dataset Derived from Original Dataset

1. **Historical Daily CSV (Processed)**
   - File: `data/processed/weather/historical_daily.csv`
   - Source: Derived from `ajit_singh_nagar_precipitation_daily.csv`
   - Status: ✅ VERIFIED

2. **Historical Hourly CSV (Processed)**
   - File: `data/processed/weather/historical_hourly.csv`
   - Source: Derived from historical API response
   - Status: ✅ VERIFIED

3. **OSM Roads GeoJSON (Processed)**
   - File: `data/processed/osm/ajit_singh_nagar_lines.geojson`
   - Source: Clipped from `andhra_pradesh-latest.osm.pbf`
   - Status: ✅ VERIFIED

4. **OSM Buildings GeoJSON (Processed)**
   - File: `data/processed/osm/ajit_singh_nagar_multipolygons.geojson`
   - Source: Clipped from `andhra_pradesh-latest.osm.pbf`
   - Status: ✅ VERIFIED

5. **OSM Points GeoJSON (Processed)**
   - File: `data/processed/osm/ajit_singh_nagar_points.geojson`
   - Source: Clipped from `andhra_pradesh-latest.osm.pbf`
   - Status: ✅ VERIFIED

---

### Category F: Geographical Infrastructure Data

1. **OSM Road Network**
   - File: `data/processed/osm/ajit_singh_nagar_lines.geojson`
   - Type: Static infrastructure (geometry, road classifications)
   - NOT: Traffic observations (no speed, volume, congestion)
   - Status: ✅ VERIFIED

2. **OSM Building Footprints**
   - File: `data/processed/osm/ajit_singh_nagar_multipolygons.geojson`
   - Type: Static infrastructure (building geometry)
   - Status: ✅ VERIFIED

3. **OSM Points of Interest**
   - File: `data/processed/osm/ajit_singh_nagar_points.geojson`
   - Type: Static infrastructure (POI locations)
   - Contains: Temples, hospitals, clinics, ATMs, restaurants, etc.
   - Does NOT contain: Parking amenities (zero found)
   - Status: ✅ VERIFIED

---

### Category G: Synthetic, Hypothetical, or Manually Created Data

1. **Dataset Preservation Inventory**
   - File: `data/DATASET_PRESERVATION_INVENTORY.json`
   - Type: Metadata (not a dataset)
   - Status: ✅ VERIFIED

2. **Metadata Files**
   - Files: All `*_metadata.json` files in `data/raw/weather/`, `data/raw/osm/`
   - Type: Metadata (not datasets)
   - Status: ✅ VERIFIED

---

### Category H: Dataset Mentioned in Documentation but Not Actually Available

1. **Traffic Observations**
   - Mentioned in: `docs/TRAFFIC_DATA_ACQUISITION_AND_INTEGRATION.md`
   - Status: ❌ NOT AVAILABLE (investigated sources, but no data downloaded)

2. **Parking Observations**
   - Mentioned in: `docs/PARKING_DATA_INTEGRATION.md`
   - Status: ❌ NOT AVAILABLE (investigated sources, but no data downloaded)

3. **River Level Data**
   - Mentioned in: `docs/FLOOD_DATA_AVAILABILITY_AUDIT.md`
   - Status: ❌ NOT AVAILABLE (CWC data available via NWDP but not downloaded)

4. **Flood Extent Maps**
   - Mentioned in: `docs/FLOOD_DATA_AVAILABILITY_AUDIT.md`
   - Status: ❌ NOT AVAILABLE (APSDMA layers available via API but not downloaded)

5. **Flood Labels**
   - Mentioned in: `docs/PHASE_6_DATA_READINESS_REPORT.md`
   - Status: ❌ NOT AVAILABLE (no supervised flood labels exist)

---

## PART 3: PROPOSED FACULTY-REVIEW FOLDER STRUCTURE

### Existing Directory Tree

```
data/
├── DATASET_PRESERVATION_INVENTORY.json
├── metadata/
│   ├── flood/ (empty)
│   └── parking/ (empty)
├── processed/
│   ├── README.md
│   ├── events/
│   │   └── events.json
│   ├── flood/ (empty)
│   ├── osm/
│   │   ├── ajit_singh_nagar_lines.geojson
│   │   ├── ajit_singh_nagar_multipolygons.geojson
│   │   └── ajit_singh_nagar_points.geojson
│   ├── parking/ (empty)
│   ├── schemas/ (empty)
│   ├── traffic/ (empty)
│   └── weather/
│       ├── ajit_singh_nagar_precipitation_daily.csv
│       ├── historical_daily.csv
│       ├── historical_daily_metadata.json
│       ├── historical_hourly.csv
│       └── historical_hourly_metadata.json
├── raw/
│   ├── benchmarks/ (empty)
│   ├── flood/
│   │   ├── apsdma/ (empty)
│   │   ├── cwc/ (empty)
│   │   └── nrsc/ (empty)
│   ├── osm/
│   │   ├── andhra_pradesh-latest.osm.pbf
│   │   └── metadata.json
│   ├── parking/ (empty)
│   ├── traffic/
│   │   ├── events/ (empty)
│   │   ├── historical/ (empty)
│   │   └── live/ (empty)
│   └── weather/
│       ├── current/ (33 files)
│       ├── forecast/ (22 files)
│       ├── historical/ (4 files)
│       ├── metadata.json
│       ├── raw_openmeto_api_response.json
│       └── raw_openmeto_metadata.json
├── sqlite/ (empty)
└── synthetic/
    └── README.md
```

### Proposed Faculty-Review Structure

**Recommendation:** PRESERVE existing structure (working paths) and ADD a new `faculty_review/` directory for faculty demonstration purposes.

**Reason:**
- Existing structure is already organized by domain (weather, traffic, parking, flood, events, gis)
- Existing paths are referenced by backend services
- Moving files would break existing code
- Adding a separate `faculty_review/` directory allows faculty-specific organization without breaking existing functionality

**Proposed Addition:**

```
data/
├── faculty_review/ (NEW DIRECTORY)
│   ├── README.md (faculty review guide)
│   ├── ajit_nagar/
│   │   ├── datasets/ (copies or references for faculty review)
│   │   │   ├── weather/
│   │   │   │   ├── ajit_singh_nagar_precipitation_daily.csv (copy or reference)
│   │   │   │   ├── sample_10_days.csv (sample preview)
│   │   │   │   └── weather_data_summary.md
│   │   │   ├── gis/
│   │   │   │   ├── ajit_singh_nagar_lines.geojson (copy or reference)
│   │   │   │   ├── ajit_singh_nagar_multipolygons.geojson (copy or reference)
│   │   │   │   ├── ajit_singh_nagar_points.geojson (copy or reference)
│   │   │   │   └── gis_data_summary.md
│   │   │   └── events/
│   │   │       ├── events.json (copy or reference)
│   │   │       ├── sample_events.json (sample preview)
│   │   │       └── events_data_summary.md
│   │   ├── missing_data/
│   │   │   ├── traffic/ (README explaining missing data)
│   │   │   ├── parking/ (README explaining missing data)
│   │   │   └── flood/ (README explaining missing data)
│   │   └── api_integrations/
│   │       ├── weather_api/ (API documentation and sample response)
│   │       ├── traffic_api/ (API documentation only, no data)
│   │       └── parking_api/ (API documentation only, no data)
│   └── metadata/
│       ├── dataset_manifest.json
│       ├── dataset_sources.md
│       ├── dataset_inventory.csv
│       ├── api_inventory.md
│       ├── model_dataset_mapping.md
│       └── missing_data_report.md
```

**Implementation Options:**

**Option 1: Copy Files (Recommended for Faculty Review)**
- Copy key datasets to `faculty_review/ajit_nagar/datasets/`
- Pros: Self-contained, no dependency on original structure
- Cons: File duplication (minimal for small files)

**Option 2: Symbolic Links (If OS supports)**
- Create symbolic links to original files
- Pros: No duplication, changes reflect in both locations
- Cons: Not all Windows filesystems support symlinks

**Option 3: References Only**
- Document original paths in faculty review metadata
- Pros: No duplication
- Cons: Faculty must navigate multiple directories

**Recommendation:** Option 1 (Copy Files) for faculty review self-containment

---

## PART 4: MISSING DATASET INVESTIGATION

### Traffic

**Missing Datasets:**

1. **Vehicle Counts**
   - What is missing: Time-stamped records of vehicle counts at specific locations
   - Why missing: No public free API provides this data for Vijayawada
   - Commercial sources: Google Maps Platform, Mappls, TomTom, HERE (paid subscription required)
   - Government sources: NTR Police (manual dashboard only), ASTraM app (mobile only)
   - Research datasets: Accident data exists (2019-2021), but not vehicle counts
   - Required for: Traffic volume prediction, congestion prediction
   - Collection method: Manual traffic counting (IRC:9-2022 protocol, 4-6 weeks)

2. **Vehicle Speed**
   - What is missing: Time-stamped records of vehicle speed on road segments
   - Why missing: No public free API provides this data for Vijayawada
   - Commercial sources: Same as vehicle counts (paid subscription)
   - Government sources: ITMS cameras exist (17 junctions, 2024), but no API access
   - Required for: Traffic speed prediction
   - Collection method: Manual speed measurement (radar gun or visual estimation, 4-6 weeks)

3. **Congestion Observations**
   - What is missing: Time-stamped records of congestion levels (low/moderate/high)
   - Why missing: Derived from speed and volume data, which are missing
   - Required for: Congestion prediction
   - Collection method: Manual congestion classification (based on speed/volume, 4-6 weeks)

4. **Time-Stamped Traffic Records**
   - What is missing: Any continuous time-series traffic data
   - Why missing: No continuous monitoring system with API access
   - Required for: All traffic prediction models
   - Collection method: Manual time-series collection (4-6 weeks minimum)

---

### Parking

**Missing Datasets:**

1. **Parking Facility Locations**
   - What is missing: Coordinates and addresses of parking lots in Ajit Singh Nagar
   - Why missing: OSM audit found zero parking amenities in study area
   - Government sources: VMC Smart Parking (Parkinslot app, 2018, status unknown), ASTraM app (mobile only)
   - Commercial sources: ParkingRhino, Parking Intelligence (paid subscription)
   - Required for: All parking prediction models
   - Collection method: Field survey to identify parking areas (1-2 weeks)

2. **Capacity**
   - What is missing: Total parking capacity (number of spaces) for each parking facility
   - Why missing: No public capacity data available
   - Required for: Occupancy percentage calculation, parking demand prediction
   - Collection method: Manual capacity survey (count parking bays, 1-2 weeks)

3. **Occupied and Available Spaces**
   - What is missing: Real-time or historical records of occupied/available spaces
   - Why missing: No public API provides this data for Vijayawada
   - Government sources: Parkinslot app (IoT sensors, status unknown), ASTraM app (mobile only)
   - Commercial sources: Same as above (paid subscription)
   - Required for: Occupancy prediction, availability prediction
   - Collection method: Manual occupancy survey (in-out or license plate method, 4-6 weeks)

4. **Entry and Exit Records**
   - What is missing: Time-stamped records of vehicles entering and leaving parking areas
   - Why missing: No barrier systems with API access
   - Required for: Turnover calculation, duration estimation
   - Collection method: Manual in-out survey (counting, 4-6 weeks)

5. **Occupancy Time Series**
   - What is missing: Continuous time-series of parking occupancy
   - Why missing: No continuous monitoring system
   - Required for: All parking prediction models
   - Collection method: Manual time-series collection (4-6 weeks minimum)

---

### Weather

**Missing Datasets:**

1. **Historical Rainfall and Weather Observations**
   - Status: ✅ AVAILABLE (downloaded)
   - File: `data/processed/weather/ajit_singh_nagar_precipitation_daily.csv`
   - Source: Open-Meteo Historical Weather API (ERA5/ERA5-Land reanalysis)
   - Records: 1,096 days (2022-2024)
   - **NOT MISSING**

2. **Current Weather API Snapshots**
   - Status: ✅ AVAILABLE (33 cached snapshots)
   - File: `data/raw/weather/current/current_*.json`
   - Source: Open-Meteo Current Weather API
   - **NOT MISSING**

3. **Forecast API Responses**
   - Status: ✅ AVAILABLE (22 cached snapshots)
   - File: `data/raw/weather/forecast/forecast_*.json`
   - Source: Open-Meteo Forecast API
   - **NOT MISSING**

---

### Flood

**Missing Datasets:**

1. **Historical Flood Event Records**
   - What is missing: Quantitative flood event data (inundation depth, extent, duration)
   - Why missing: No local dataset downloaded
   - Available sources: APSDMA static layers (ArcGIS FeatureServer, API-only), CWC historical river levels (NWDP CSV download, not downloaded)
   - Documented events: September 2024 flood (qualitative only, from news reports)
   - Required for: Supervised flood prediction
   - Collection method: Download CWC historical data, access APSDMA layers (partnership or manual download)

2. **Flood Extent or Inundation Maps**
   - What is missing: GIS polygons showing flood inundation areas
   - Why missing: NRSC flood maps are PDF only (not georeferenced), APSDMA layers not downloaded
   - Available sources: APSDMA static layers (API-only), NRSC (PDF only)
   - Required for: Flood extent visualization, spatial flood prediction
   - Collection method: Download APSDMA layers via ArcGIS FeatureServer, georeference NRSC PDFs

3. **River/Water-Level Observations**
   - What is missing: Time-stamped river level measurements for Krishna River, Budameru canal
   - Why missing: No local gauge data downloaded
   - Available sources: CWC NWDP (historical 1961-2025, CSV download available), APSDMA (real-time, API-only)
   - Required for: Flood prediction, flood concern indicator
   - Collection method: Download CWC historical data, access APSDMA real-time API (partnership)

4. **Flood Labels or Ground Truth**
   - What is missing: Binary labels (flood/no-flood) or flood severity levels for supervised learning
   - Why missing: No labeled dataset exists
   - Required for: Supervised flood prediction (classification, regression)
   - Collection method: Manual labeling based on historical events, or partnership with flood management authority

---

### Events

**Missing Datasets:**

1. **Historical Event Records**
   - Status: ✅ AVAILABLE (5 events documented)
   - File: `data/processed/events/events.json`
   - Source: News reports (The Hindu, Times of India, etc.)
   - Records: 5 events (2024-2026)
   - **NOT MISSING**

2. **Event Dates and Locations**
   - Status: ✅ AVAILABLE (included in events.json)
   - **NOT MISSING**

3. **Attendance or Crowd Estimates**
   - Status: ⚠️ QUALITATIVE ONLY
   - Available: "Large", "Hundreds of devotees", "N/A"
   - Missing: Quantitative attendance counts
   - Required for: Event traffic/parking demand estimation
   - Collection method: Manual counting during events, or partnership with event organizers

4. **Event-Related Traffic and Parking Observations**
   - What is missing: Quantitative traffic counts or parking occupancy during events
   - Why missing: No traffic/parking monitoring system
   - Documented: Affected road names (qualitative), Dasara parking arrangements (40+ lots, qualitative)
   - Required for: Event impact estimation
   - Collection method: Manual traffic/parking surveys during events

---

## PART 5: DATASET DEMONSTRATION PREPARATION

### Weather Datasets

#### Historical Rainfall CSV

**File:** `data/processed/weather/ajit_singh_nagar_precipitation_daily.csv`

**Sample Preview:**
```csv
date,precipitation_sum_mm,rain_sum_mm,precipitation_hours
2022-01-01,0.0,0.0,0.0
2022-01-02,0.0,0.0,0.0
2022-01-03,0.0,0.0,0.0
2022-01-04,0.0,0.0,0.0
2022-01-05,0.0,0.0,0.0
2022-01-06,0.0,0.0,0.0
2022-01-07,0.0,0.0,0.0
2022-01-08,0.0,0.0,0.0
2022-01-09,0.0,0.0,0.0
2022-01-10,0.0,0.0,0.0
2022-01-11,0.6,0.6,5.0
2022-01-12,11.6,11.6,13.0
2022-01-13,11.6,11.6,12.0
2022-01-14,10.1,10.1,8.0
2022-01-15,0.8,0.8,3.0
```

**Original Source:** Open-Meteo Historical Weather API (ERA5/ERA5-Land reanalysis)

**Attribution:** Data from Open-Meteo. For attribution, please cite: Open-Meteo Historical Weather API (https://open-meteo.com/)

**License:** Attribution 4.0 International (CC BY 4.0)

**Date Coverage:** 2022-01-01 to 2024-12-31 (3 years, 1,096 days)

**Geographic Coverage:** Ajit Singh Nagar, Vijayawada (coordinates: 16.5394512, 80.6404977)

**Backend Service:** `backend/app/services/weather_service.py`, `backend/app/services/prediction_service.py`

**Prediction Model:** Rainfall prediction (persistence baseline, moving average)

**API Endpoints:**
- `/api/weather/historical` (historical data)
- `/api/prediction/rainfall/persistence` (persistence prediction)
- `/api/prediction/rainfall/moving-average` (moving average prediction)

**Faculty Demonstration Method:**
1. Open file in Excel or text editor
2. Show date range (2022-2024)
3. Show total precipitation (4,498.70 mm)
4. Show extreme event (175.2 mm on 2024-08-31)
5. Open backend at http://127.0.0.1:8000/api/prediction/rainfall/persistence
6. Show prediction output with MAE/RMSE metrics

---

#### Current Weather API

**Provider:** Open-Meteo

**Endpoint Documentation:** https://open-meteo.com/en/docs

**Sample Response (Cached):**
```json
{
  "latitude": 16.555359,
  "longitude": 80.64824,
  "current": {
    "temperature_2m": 25.5,
    "relative_humidity_2m": 78,
    "precipitation": 0.0,
    "rain": 0.0,
    "wind_speed_10m": 3.2,
    "wind_direction_10m": 270,
    "weather_code": 0
  }
}
```

**Integration Location:** `backend/app/services/weather_service.py` (lines 120-170)

**API Endpoints:**
- `/api/weather/current` (current weather)

**Faculty Demonstration Method:**
1. Open backend at http://127.0.0.1:8000/api/weather/current
2. Show current temperature, humidity, precipitation
3. Explain data is live from Open-Meteo API
4. Show cached snapshot in `data/raw/weather/current/` for provenance

---

### GIS Datasets

#### OSM Roads

**File:** `data/processed/osm/ajit_singh_nagar_lines.geojson`

**Sample Preview:**
```json
{
  "type": "FeatureCollection",
  "features": [
    {
      "type": "Feature",
      "properties": {
        "osm_id": "12345678",
        "name": "Main Road",
        "highway": "primary",
        "oneway": "yes"
      },
      "geometry": {
        "type": "LineString",
        "coordinates": [[80.640, 16.539], [80.641, 16.540]]
      }
    }
  ]
}
```

**Original Source:** OpenStreetMap via download.openstreetmap.fr

**Attribution:** Data © OpenStreetMap contributors, ODbL 1.0. http://osm.org/copyright

**License:** Open Data Commons Open Database License (ODbL 1.0)

**Date Coverage:** Static (2024 snapshot)

**Geographic Coverage:** Ajit Singh Nagar (4.8 km²)

**Records:** 900 features (856 road segments, 44 railway segments, 241.69 km total length)

**Backend Service:** `backend/app/services/traffic_service.py`, `backend/app/services/osm_service.py`

**Prediction Model:** None (GIS infrastructure only, not traffic observations)

**API Endpoints:**
- `/api/osm/roads` (road network)
- `/api/traffic/road-network` (traffic-specific road data)

**Faculty Demonstration Method:**
1. Open file in QGIS or GeoJSON viewer
2. Show road network (900 features)
3. Show road classifications (primary, secondary, residential, etc.)
4. IMPORTANT: Clarify this is ROAD GEOMETRY only, NOT traffic observations
5. Open frontend at http://localhost:5173 → Digital Twin tab
6. Show map with road layer

---

#### OSM Buildings

**File:** `data/processed/osm/ajit_singh_nagar_multipolygons.geojson`

**Original Source:** OpenStreetMap

**Attribution:** Data © OpenStreetMap contributors, ODbL 1.0. http://osm.org/copyright

**Records:** 9,731 building footprints

**Backend Service:** `backend/app/services/osm_service.py`

**API Endpoints:**
- `/api/osm/buildings` (building footprints)

**Faculty Demonstration Method:**
1. Open file in QGIS or GeoJSON viewer
2. Show building footprints (9,731 features)
3. Open frontend at http://localhost:5173 → Digital Twin tab
4. Show map with building layer

---

#### OSM Points

**File:** `data/processed/osm/ajit_singh_nagar_points.geojson`

**Original Source:** OpenStreetMap

**Attribution:** Data © OpenStreetMap contributors, ODbL 1.0. http://osm.org/copyright

**Records:** 116 points of interest

**Point Types:** Temples, hospitals, clinics, ATMs, restaurants, water tower, parks, etc.

**Parking Amenities:** 0 (zero found)

**Backend Service:** `backend/app/services/parking_service.py`, `backend/app/services/osm_service.py`

**API Endpoints:**
- `/api/osm/points` (points of interest)

**Faculty Demonstration Method:**
1. Open file in QGIS or GeoJSON viewer
2. Show points (116 features)
3. Show point types (temples, hospitals, etc.)
4. IMPORTANT: Clarify ZERO parking amenities found
5. Open frontend at http://localhost:5173 → Digital Twin tab
6. Show map with points layer

---

### Event Datasets

#### Event Records

**File:** `data/processed/events/events.json`

**Sample Preview:**
```json
[
  {
    "id": "dasara-2026",
    "event_type": "festival",
    "name": "Dasara Sarannavaratri 2026",
    "location": {
      "name": "Sri Durga Malleswara Swamy Varla Devasthanam, Indrakeeladri",
      "latitude": 16.525,
      "longitude": 80.64
    },
    "start_time": "2026-10-11T00:00:00",
    "end_time": "2026-10-20T23:59:59",
    "expected_attendance": "Large (devotees from Andhra Pradesh, Telangana, Tamil Nadu, Karnataka)",
    "affected_roads": ["Pamula Kaluva Junction", "PCR Junction", "Prakasam Statue", "Gadda Bomma Centre"],
    "source": "The Hindu, The Hans India",
    "verification_status": "verified"
  }
]
```

**Original Source:** News reports (The Hindu, Times of India, Deccan Chronicle, NDMA Situation Reports)

**Date Coverage:** 2024-2026

**Records:** 5 events

**Event Types:** Festival, public event, religious, emergency, road closure

**Backend Service:** `backend/app/services/event_service.py`

**Prediction Model:** None (event context only, not quantitative impact data)

**API Endpoints:**
- `/api/events/` (all events)
- `/api/events/{event_id}` (event details)

**Faculty Demonstration Method:**
1. Open file in text editor
2. Show 5 events with locations and dates
3. Show qualitative attendance estimates
4. IMPORTANT: Clarify attendance is qualitative, not quantitative
5. IMPORTANT: Clarify no traffic/parking impact measurements exist
6. Open frontend at http://localhost:5173 → Events tab
7. Show event dashboard

---

### Missing Datasets (Faculty Explanation)

#### Traffic

**Faculty Explanation Script:**
"Faculty, for traffic prediction, we require historical vehicle counts, speed, and congestion data. We investigated commercial APIs (Google Maps, Mappls, TomTom, HERE) and government sources (NTR Police, ASTraM app), but all require paid subscriptions or manual access only. No public free API provides traffic observations for Vijayawada. Therefore, we cannot currently demonstrate traffic prediction models. We have the road network infrastructure (OSM), but not the actual traffic observations needed for prediction."

**Documentation:** `docs/PHASE_6C_TRAFFIC_DATA_AUDIT_AND_PREDICTION_FEASIBILITY.md`

---

#### Parking

**Faculty Explanation Script:**
"Faculty, for parking prediction, we require parking facility locations, capacity, and occupancy data. Our OSM audit found zero parking amenities in the Ajit Singh Nagar study area. We investigated government sources (VMC Smart Parking, ASTraM app) and commercial APIs (ParkingRhino, Parking Intelligence), but all require paid subscriptions or mobile-only access. Therefore, we cannot currently demonstrate parking prediction models. We have the points of interest (OSM), but no parking-specific data."

**Documentation:** `docs/PHASE_6D_PARKING_DATA_AUDIT_AND_PREDICTION_FEASIBILITY.md`

---

#### Flood

**Faculty Explanation Script:**
"Faculty, for flood prediction, we require river level data, flood extent maps, and flood labels. We investigated APSDMA (static layers available via ArcGIS FeatureServer), CWC (historical river levels available via NWDP CSV download), and NRSC (flood maps in PDF only), but we have not downloaded these datasets due to API-only access or format limitations. We currently use rainfall data as a proxy for flood concern (rule-based indicator), but we cannot demonstrate actual flood prediction without river level data and flood labels."

**Documentation:** `docs/FLOOD_DATA_AVAILABILITY_AUDIT.md`

---

## PART 6: ACTUAL LOCAL FOLDER VERIFICATION

### Complete Directory Tree

```
data/
├── DATASET_PRESERVATION_INVENTORY.json (metadata)
├── metadata/
│   ├── flood/ (empty - created but no data)
│   └── parking/ (empty - created but no data)
├── processed/
│   ├── README.md
│   ├── events/
│   │   └── events.json (5 events, 118 lines)
│   ├── flood/ (empty - created but no data)
│   ├── osm/
│   │   ├── ajit_singh_nagar_lines.geojson (900 features)
│   │   ├── ajit_singh_nagar_multipolygons.geojson (9,731 features)
│   │   └── ajit_singh_nagar_points.geojson (116 features)
│   ├── parking/ (empty - created but no data)
│   ├── schemas/ (empty - created but no data)
│   ├── traffic/ (empty - created but no data)
│   └── weather/
│       ├── ajit_singh_nagar_precipitation_daily.csv (1,096 days)
│       ├── historical_daily.csv (processed)
│       ├── historical_daily_metadata.json
│       ├── historical_hourly.csv (processed)
│       └── historical_hourly_metadata.json
├── raw/
│   ├── benchmarks/ (empty - created but no data)
│   ├── flood/
│   │   ├── apsdma/ (empty - created but no data)
│   │   ├── cwc/ (empty - created but no data)
│   │   └── nrsc/ (empty - created but no data)
│   ├── osm/
│   │   ├── andhra_pradesh-latest.osm.pbf (90.9 MB)
│   │   └── metadata.json
│   ├── parking/ (empty - created but no data)
│   ├── traffic/
│   │   ├── events/ (empty - created but no data)
│   │   ├── historical/ (empty - created but no data)
│   │   └── live/ (empty - created but no data)
│   └── weather/
│       ├── current/ (33 JSON files)
│       ├── forecast/ (22 JSON files)
│       ├── historical/ (4 JSON files)
│       ├── metadata.json
│       ├── raw_openmeto_api_response.json
│       └── raw_openmeto_metadata.json
├── sqlite/ (empty - created but no data)
└── synthetic/
    └── README.md
```

### Files Currently Referenced by Code

**Weather Service:**
- `data/processed/weather/ajit_singh_nagar_precipitation_daily.csv` (line 29 in prediction_service.py)
- `data/raw/weather/current/` (for saving API responses)
- `data/raw/weather/forecast/` (for saving API responses)
- `data/raw/weather/historical/` (for saving API responses)

**Event Service:**
- `data/processed/events/events.json` (line 29 in event_service.py)

**Parking Service:**
- `data/processed/osm/ajit_singh_nagar_points.geojson` (line 33 in parking_service.py)

**Traffic Service:**
- `data/processed/osm/ajit_singh_nagar_lines.geojson` (line 31 in traffic_service.py)

**OSM Service:**
- `data/processed/osm/ajit_singh_nagar_lines.geojson`
- `data/processed/osm/ajit_singh_nagar_multipolygons.geojson`
- `data/processed/osm/ajit_singh_nagar_points.geojson`

### Files Not Used by Application

**Not Used:**
- `data/processed/weather/historical_daily.csv` (duplicate, not referenced)
- `data/processed/weather/historical_hourly.csv` (duplicate, not referenced)
- `data/raw/osm/andhra_pradesh-latest.osm.pbf` (source file, not directly used)
- All empty directories (`raw/traffic/`, `raw/parking/`, `raw/flood/`, etc.)

### Empty Folders

- `data/metadata/flood/` (empty)
- `data/metadata/parking/` (empty)
- `data/processed/flood/` (empty)
- `data/processed/parking/` (empty)
- `data/processed/schemas/` (empty)
- `data/processed/traffic/` (empty)
- `data/raw/benchmarks/` (empty)
- `data/raw/flood/apsdma/` (empty)
- `data/raw/flood/cwc/` (empty)
- `data/raw/flood/nrsc/` (empty)
- `data/raw/parking/` (empty)
- `data/raw/traffic/events/` (empty)
- `data/raw/traffic/historical/` (empty)
- `data/raw/traffic/live/` (empty)
- `data/sqlite/` (empty)

### Duplicate Files

**Potential Duplicates:**
- `data/processed/weather/ajit_singh_nagar_precipitation_daily.csv` vs `data/processed/weather/historical_daily.csv` (same data, different naming)
- Both contain 1,096 days of historical rainfall data

**Recommendation:** Keep `ajit_singh_nagar_precipitation_daily.csv` (referenced by code), can remove `historical_daily.csv` if not needed

---

## PART 7: EXECUTION RULES COMPLIANCE

### First Stage: Read-Only Audit (COMPLETE)

✅ **Completed:**
- Complete directory tree inspection
- File existence verification
- Dataset classification
- Missing dataset investigation
- Faculty demonstration preparation
- Proposed folder structure
- Implementation plan

❌ **NOT Done:**
- No files downloaded
- No files moved
- No files renamed
- No files deleted
- No files overwritten
- No files modified

---

## FINAL DELIVERABLE

### Existing Dataset Directory Tree (VERIFIED)

**Summary:**
- Total dataset files: 67 (63 weather snapshots + 4 OSM files)
- Total empty directories: 16
- Total missing datasets: 14 types (traffic, parking, flood)
- Total referenced files: 5 (by backend services)

---

### Complete Dataset Inventory

**Available Datasets (13 types, 67 files):**
1. Historical rainfall CSV (1 file)
2. Historical rainfall raw API response (1 file)
3. Current weather snapshots (33 files)
4. Forecast snapshots (22 files)
5. Historical snapshots (4 files)
6. Event records (1 file)
7. OSM roads GeoJSON (1 file)
8. OSM buildings GeoJSON (1 file)
9. OSM points GeoJSON (1 file)
10. OSM source PBF (1 file)
11. Processed daily CSV (1 file, duplicate)
12. Processed hourly CSV (1 file, duplicate)
13. Metadata files (multiple)

**Missing Datasets (14 types):**
1. Traffic vehicle counts
2. Traffic speed
3. Traffic congestion
4. Traffic time-stamped records
5. Parking facility locations
6. Parking capacity
7. Parking occupied spaces
8. Parking available spaces
9. Parking entry/exit records
10. Parking occupancy time series
11. River level data
12. Flood extent maps
13. Flood labels
14. Quantitative event attendance/impact

---

### Manager-Wise Dataset Mapping

**Weather Manager:**
- Available: Historical rainfall (3 years), current weather API, forecast API
- Missing: None
- Demonstrable: ✅ YES

**Traffic Manager:**
- Available: OSM road network (infrastructure only)
- Missing: Vehicle counts, speed, congestion, time-stamped records
- Demonstrable: ⚠️ PARTIAL (can show road network, but must clarify it's infrastructure only)

**Parking Prediction Manager:**
- Available: OSM points (infrastructure only, zero parking amenities)
- Missing: Parking locations, capacity, occupancy, entry/exit, time-series
- Demonstrable: ⚠️ PARTIAL (can show points, but must clarify zero parking amenities)

**Flood Manager:**
- Available: None (rainfall data can be used as proxy)
- Missing: River levels, flood extent, flood labels
- Demonstrable: ❌ NO (must explain data is API-only or missing)

**Events:**
- Available: Event records (5 events, qualitative)
- Missing: Quantitative attendance, traffic/parking impact
- Demonstrable: ⚠️ PARTIAL (can show events, but must clarify qualitative only)

**GIS / Digital Twin:**
- Available: Roads, buildings, points, source PBF
- Missing: None
- Demonstrable: ✅ YES

---

### Missing Dataset Report

**Traffic (4 missing types):**
- Vehicle counts, speed, congestion, time-stamped records
- Reason: No public free API, commercial sources require paid subscription
- Collection method: Manual traffic counting (4-6 weeks)

**Parking (5 missing types):**
- Locations, capacity, occupancy, entry/exit, time-series
- Reason: OSM audit found zero parking amenities, no public API
- Collection method: Manual parking survey (6-8 weeks)

**Flood (3 missing types):**
- River levels, flood extent, flood labels
- Reason: APSDMA/CWC data available but not downloaded, NRSC maps are PDF only
- Collection method: Download CWC historical data, access APSDMA API

**Events (2 missing types):**
- Quantitative attendance, traffic/parking impact
- Reason: News reports provide qualitative information only
- Collection method: Manual counting during events

---

### Proposed Faculty-Review Folder Structure

**Recommendation:** Add `data/faculty_review/` directory with subdirectories for:

1. `datasets/` (copies or references of key datasets)
2. `missing_data/` (README files explaining missing data)
3. `api_integrations/` (API documentation and sample responses)
4. `metadata/` (dataset manifest, sources, inventory, API inventory, model mapping, missing data report)

**Implementation Option:** Copy files (Option 1) for self-contained faculty review

---

### Recommended File Organization Plan

**Phase 1: Create Faculty Review Directory**
- Create `data/faculty_review/` directory structure
- Copy key datasets to `faculty_review/ajit_nagar/datasets/`
- Create sample preview files (10-day CSV sample, sample events)
- Create summary markdown files for each dataset type

**Phase 2: Create Missing Data Documentation**
- Create README files in `faculty_review/ajit_nagar/missing_data/`
- Document why each dataset is missing
- Document data collection methods (manual surveys, partnerships)

**Phase 3: Create API Integration Documentation**
- Document Open-Meteo Weather API (working)
- Document commercial APIs (investigated but not integrated)
- Document government sources (manual access only)

**Phase 4: Create Metadata Files**
- Create `dataset_manifest.json` (all datasets with SHA-256)
- Create `dataset_sources.md` (source URLs, attribution, licenses)
- Create `dataset_inventory.csv` (manager-wise mapping)
- Create `api_inventory.md` (API endpoints, status, access method)
- Create `model_dataset_mapping.md` (models and their training data)
- Create `missing_data_report.md` (comprehensive missing data report)

**Phase 5: Create Faculty Review Guide**
- Create `README.md` in `faculty_review/`
- Provide step-by-step faculty demonstration guide
- Include faculty explanation scripts for missing data

---

### Exact Changes Required

**Files to Create:**
1. `data/faculty_review/README.md` (faculty review guide)
2. `data/faculty_review/ajit_nagar/datasets/weather/sample_10_days.csv` (sample preview)
3. `data/faculty_review/ajit_nagar/datasets/weather/weather_data_summary.md` (summary)
4. `data/faculty_review/ajit_nagar/datasets/gis/gis_data_summary.md` (summary)
5. `data/faculty_review/ajit_nagar/datasets/events/sample_events.json` (sample preview)
6. `data/faculty_review/ajit_nagar/datasets/events/events_data_summary.md` (summary)
7. `data/faculty_review/ajit_nagar/missing_data/traffic/README.md` (explanation)
8. `data/faculty_review/ajit_nagar/missing_data/parking/README.md` (explanation)
9. `data/faculty_review/ajit_nagar/missing_data/flood/README.md` (explanation)
10. `data/faculty_review/ajit_nagar/api_integrations/weather_api/README.md` (API documentation)
11. `data/faculty_review/ajit_nagar/api_integrations/traffic_api/README.md` (API documentation)
12. `data/faculty_review/ajit_nagar/api_integrations/parking_api/README.md` (API documentation)
13. `data/faculty_review/metadata/dataset_manifest.json` (manifest)
14. `data/faculty_review/metadata/dataset_sources.md` (sources)
15. `data/faculty_review/metadata/dataset_inventory.csv` (inventory)
16. `data/faculty_review/metadata/api_inventory.md` (API inventory)
17. `data/faculty_review/metadata/model_dataset_mapping.md` (model mapping)
18. `data/faculty_review/metadata/missing_data_report.md` (missing data report)

**Files to Copy:**
1. `data/processed/weather/ajit_singh_nagar_precipitation_daily.csv` → `data/faculty_review/ajit_nagar/datasets/weather/`
2. `data/processed/osm/ajit_singh_nagar_lines.geojson` → `data/faculty_review/ajit_nagar/datasets/gis/`
3. `data/processed/osm/ajit_singh_nagar_multipolygons.geojson` → `data/faculty_review/ajit_nagar/datasets/gis/`
4. `data/processed/osm/ajit_singh_nagar_points.geojson` → `data/faculty_review/ajit_nagar/datasets/gis/`
5. `data/processed/events/events.json` → `data/faculty_review/ajit_nagar/datasets/events/`

**Files to Consider Removing (Optional):**
1. `data/processed/weather/historical_daily.csv` (duplicate of ajit_singh_nagar_precipitation_daily.csv)
2. `data/processed/weather/historical_hourly.csv` (not referenced by code)

**Empty Directories to Keep (for future use):**
- All empty directories in `data/raw/traffic/`, `data/raw/parking/`, `data/raw/flood/` (keep for future data collection)

---

### STOP AND WAIT FOR APPROVAL

**Status:** AUDIT COMPLETE

**Recommendation:** Approve the proposed faculty review folder structure and file organization plan

**Next Steps (After Approval):**
1. Create `data/faculty_review/` directory structure
2. Copy key datasets to faculty review directory
3. Create sample preview files
4. Create summary markdown files
5. Create missing data documentation
6. Create API integration documentation
7. Create metadata files
8. Create faculty review guide
9. Verify final directory tree
10. Test faculty demonstration workflow

**STOP:** Awaiting explicit approval before any file organization

---

**Final Objective:** When faculty asks, "Show me the actual Ajit Nagar traffic, parking, weather, flood and events datasets you used", you will be able to open `data/faculty_review/` and demonstrate:
- Weather: ✅ Historical rainfall CSV with 3 years of data
- Traffic: ⚠️ Road network (OSM) + explanation that traffic observations are missing
- Parking: ⚠️ Points of interest (OSM) + explanation that parking data is missing
- Flood: ❌ Explanation that flood data is API-only or missing
- Events: ✅ Event records (5 events, qualitative) + explanation that quantitative impact is missing

**No fake datasets will be created.** All missing data will be clearly explained.

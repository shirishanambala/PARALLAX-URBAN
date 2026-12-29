# PARALLAX-URBAN Faculty Review Package

**Study Area:** Ajit Singh Nagar, Vijayawada, Andhra Pradesh, India

**Package Created:** 2026-12-13

**Purpose:** Self-contained faculty review demonstration of PARALLAX-URBAN project datasets

---

## Package Structure

```
faculty_review/
├── README.md (this file)
├── ajit_nagar/
│   ├── datasets/ (copies of key datasets for faculty review)
│   │   ├── weather/
│   │   │   ├── ajit_singh_nagar_precipitation_daily.csv
│   │   │   ├── sample_10_days.csv
│   │   │   └── weather_data_summary.md
│   │   ├── gis/
│   │   │   ├── ajit_singh_nagar_lines.geojson
│   │   │   ├── ajit_singh_nagar_multipolygons.geojson
│   │   │   ├── ajit_singh_nagar_points.geojson
│   │   │   └── gis_data_summary.md
│   │   ├── events/
│   │   │   ├── events.json
│   │   │   ├── sample_events.json
│   │   │   └── events_data_summary.md
│   │   └── flood/
│   │       ├── krishna_flood_areas_filtered.geojson
│   │       ├── budameru_breaches_2024_filtered.geojson
│   │       ├── reservoir_flood_zones_filtered.geojson
│   │       └── flood_data_summary.md
│   ├── missing_data/ (explanations of missing data)
│   │   ├── traffic/README.md
│   │   ├── parking/README.md
│   │   └── flood/README.md
│   └── api_integrations/ (API documentation)
│       ├── weather_api/README.md
│       ├── traffic_api/README.md
│       ├── parking_api/README.md
│       └── flood_api/README.md
└── metadata/ (package metadata)
    ├── dataset_manifest.json
    ├── dataset_sources.md
    ├── dataset_inventory.csv
    ├── api_inventory.md
    ├── model_dataset_mapping.md
    └── missing_data_report.md
```

---

## Quick Start Guide for Faculty Review

### Step 1: Review Available Datasets

Open the `ajit_nagar/datasets/` folder and review the summary files:

1. **Weather Data:** `ajit_nagar/datasets/weather/weather_data_summary.md`
   - Open `ajit_singh_nagar_precipitation_daily.csv` in Excel
   - Show 3 years of data (2022-2024)
   - Show extreme event (175.2 mm on 2024-08-31)

2. **GIS Data:** `ajit_nagar/datasets/gis/gis_data_summary.md`
   - Open GeoJSON files in QGIS or GeoJSON viewer
   - Show road network (900 features, 241.69 km)
   - Show building footprints (9,731 features)
   - Show points of interest (116 features)
   - **Important:** Clarify these are infrastructure only, NOT traffic/parking observations

3. **Events Data:** `ajit_nagar/datasets/events/events_data_summary.md`
   - Open `events.json` in text editor
   - Show 5 documented events
   - **Important:** Clarify attendance is qualitative only, not quantitative

4. **Flood Data:** `ajit_nagar/datasets/flood/flood_data_summary.md`
   - Open GeoJSON files in QGIS or GeoJSON viewer
   - Show APSDMA layers (3 Krishna flood areas, 1 Budameru breach, 26 reservoir zones)
   - **Important:** Clarify these are static historical layers, NOT real-time monitoring
   - **Important:** Clarify regional coverage (0-5% intersection with Ajit Singh Nagar)

### Step 2: Review Missing Data

Open the `ajit_nagar/missing_data/` folder and review the README files:

1. **Traffic Data:** `ajit_nagar/missing_data/traffic/README.md`
   - Explain why traffic observations are missing
   - Show available commercial APIs (paid subscription)
   - Show government sources (manual access only)

2. **Parking Data:** `ajit_nagar/missing_data/parking/README.md`
   - Explain why parking observations are missing
   - Show OSM audit result (ZERO parking amenities found)
   - Show available commercial APIs (paid subscription)

3. **Flood Data:** `ajit_nagar/missing_data/flood/README.md`
   - Explain what flood data is available (APSDMA static layers)
   - Explain what flood data is missing (river levels, flood labels)
   - Show available data sources (CWC, NRSC)

### Step 3: Review API Integrations

Open the `ajit_nagar/api_integrations/` folder and review the README files:

1. **Weather API:** `ajit_nagar/api_integrations/weather_api/README.md`
   - Show Open-Meteo API endpoints
   - Show sample API responses
   - Explain data provenance (ERA5/ERA5-Land reanalysis)

2. **Traffic API:** `ajit_nagar/api_integrations/traffic_api/README.md`
   - Show available commercial APIs (paid subscription)
   - Show government sources (manual access only)
   - Explain why not integrated (no public free API)

3. **Parking API:** `ajit_nagar/api_integrations/parking_api/README.md`
   - Show available commercial APIs (paid subscription)
   - Show government sources (mobile app only, status unknown)
   - Explain why not integrated (no public free API, OSM audit found zero)

4. **Flood API:** `ajit_nagar/api_integrations/flood_api/README.md`
   - Show APSDMA FeatureServer (integrated)
   - Show CWC and NRSC sources (not integrated)
   - Explain integration status

### Step 4: Review Metadata

Open the `metadata/` folder and review the documentation:

1. **Dataset Manifest:** `metadata/dataset_manifest.json`
   - Complete dataset inventory with all metadata
   - JSON format for programmatic access

2. **Dataset Sources:** `metadata/dataset_sources.md`
   - List of all data sources with URLs and licenses
   - Attribution requirements

3. **Dataset Inventory:** `metadata/dataset_inventory.csv`
   - CSV format for spreadsheet analysis
   - All datasets with status and limitations

4. **API Inventory:** `metadata/api_inventory.md`
   - List of all APIs with integration status
   - Reason for non-integration

5. **Model to Dataset Mapping:** `metadata/model_dataset_mapping.md`
   - Which models use which datasets
   - Which models are blocked by missing data

6. **Missing Data Report:** `metadata/missing_data_report.md`
   - Comprehensive report on all missing data
   - Data acquisition recommendations

---

## Live Demonstration (Optional)

If the project backend and frontend are running:

### Backend Demo
1. Open http://127.0.0.1:8000/api/prediction/rainfall/persistence
2. Show persistence prediction output with MAE/RMSE metrics
3. Open http://127.0.0.1:8000/api/prediction/rainfall/moving-average
4. Show moving average prediction output
5. Open http://127.0.0.1:8000/flood/local/summary
6. Show APSDMA local data summary

### Frontend Demo
1. Open http://localhost:5173
2. Navigate to Weather tab
3. Show weather dashboard
4. Navigate to Events tab
5. Show event records
6. Navigate to Digital Twin tab
7. Show OSM layers (roads, buildings, points)
8. **Note:** APSDMA flood layers not yet integrated in frontend

---

## Important Distinctions to Clarify

### 1. Rainfall ≠ Flood
- Weather rainfall data is available
- This is NOT flood data
- Rainfall is a causal factor for flooding, but does not indicate flood extent, depth, or severity

### 2. Infrastructure ≠ Observations
- OSM road network is infrastructure (geometry, road classifications)
- This is NOT traffic observations (no vehicle counts, speed, congestion)
- OSM points are infrastructure (POI locations)
- This is NOT parking observations (zero parking amenities found)

### 3. Qualitative ≠ Quantitative
- Event records are qualitative (attendance estimates like "Large")
- This is NOT quantitative (no actual headcounts)

### 4. Regional Context ≠ Neighbourhood Labels
- APSDMA flood layers are regional (Krishna River basin)
- This is NOT neighbourhood-specific (0-5% intersection with Ajit Singh Nagar)
- No flood labels available for supervised learning

### 5. Provider Forecast ≠ Our Model
- Open-Meteo forecast is provider forecast (external)
- Our rainfall models are statistical baselines (internal)
- Our flood models are not implemented (no labels)

---

## Dataset Availability Summary

| Domain | Available | Missing | Status |
|--------|-----------|---------|--------|
| Weather | ✅ Historical rainfall (1,096 days) | None | ✅ FULLY OPERATIONAL |
| GIS | ✅ Roads (900), Buildings (9,731), Points (116) | None | ✅ FULLY OPERATIONAL |
| Events | ⚠️ 5 events (qualitative) | Quantitative attendance/traffic/parking | ⚠️ QUALITATIVE ONLY |
| Flood | ⚠️ APSDMA static layers (regional) | River levels, flood labels | ⚠️ REGIONAL CONTEXT ONLY |
| Traffic | ⚠️ OSM roads (infrastructure only) | Vehicle counts, speed, congestion | ❌ OBSERVATIONS MISSING |
| Parking | ⚠️ OSM points (infrastructure only) | Locations, capacity, occupancy | ❌ OBSERVATIONS MISSING |

---

## Prediction Model Status

| Model Type | Status | Reason |
|------------|--------|--------|
| Rainfall Prediction (Persistence) | ✅ OPERATIONAL | Rainfall data available |
| Rainfall Prediction (Moving Average) | ✅ OPERATIONAL | Rainfall data available |
| Flood Concern Indicator | ✅ OPERATIONAL | Rule-based on rainfall |
| Traffic Prediction | ❌ BLOCKED | No traffic observations available |
| Parking Prediction | ❌ BLOCKED | No parking observations available |
| Flood Prediction | ❌ BLOCKED | No flood labels available |

---

## Faculty Review Checklist

- [ ] Review weather data summary and CSV file
- [ ] Review GIS data summary and GeoJSON files
- [ ] Review events data summary and JSON file
- [ ] Review flood data summary and GeoJSON files
- [ ] Review missing data explanations (traffic, parking, flood)
- [ ] Review API integration documentation
- [ ] Review metadata files (manifest, sources, inventory, mapping, report)
- [ ] Understand important distinctions (rainfall vs flood, infrastructure vs observations, etc.)
- [ ] Review prediction model status (operational vs blocked)
- [ ] (Optional) Live demonstration of backend and frontend

---

## Contact and Support

For questions about this faculty review package, refer to the project documentation:

- **Main Project README:** `../../README.md`
- **Dataset Inventory:** `../../docs/PROJECT_DATASET_INVENTORY.md`
- **Area 1 Completion Report:** `../../docs/AREA_1_COMPLETION_REPORT.md`

---

## Scientific Integrity Statement

**No fabricated data was created.** All missing datasets are explicitly documented. No unsupported prediction claims were made. Rainfall prediction is clearly distinguished from flood prediction. The flood concern indicator is explicitly labeled as rule-based, not a prediction. OSM infrastructure is clearly distinguished from traffic/parking observations.

---

**Package Version:** 1.0

**Last Updated:** 2026-12-13

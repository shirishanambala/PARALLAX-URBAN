# Flood Data - Missing Data Report

## Status: PARTIALLY AVAILABLE

Flood data has THREE levels of availability:
1. ✅ APSDMA static historical layers (downloaded and validated)
2. ❌ River level data (available but not downloaded)
3. ❌ Flood extent maps (PDF only, not georeferenced)
4. ❌ Flood labels (not available)

## Available Data

### APSDMA Static Historical Layers
- **Status:** ✅ DOWNLOADED AND VALIDATED
- **Layers:**
  - Krishna flood areas (884 features, 3 intersecting Ajit Singh Nagar)
  - Budameru breaches 2024 (21 features, 1 intersecting Ajit Singh Nagar)
  - Reservoir flood zones (5,000 features, 26 intersecting Ajit Singh Nagar)
- **Source:** APSDMA ArcGIS FeatureServer
- **Data Type:** Static historical flood mapping
- **Limitations:**
  - Regional coverage (Krishna River basin), not neighbourhood-specific
  - Small intersection percentage (0-5%) indicates limited neighbourhood-level detail
  - No flood depth or severity information
  - No temporal information indicating when each flood event occurred
- **See:** `../datasets/flood/flood_data_summary.md`

## Missing Datasets

### 1. River Level Data
- **What is missing:** Historical and live water level data for Krishna River and Budameru
- **Why missing:** Not downloaded from NWDP portal
- **Available via:** CWC National Water Data Portal (manual CSV download)
- **URL:** https://nwdp.nwic.gov.in/dataset/river-water-level-telemetry-hourly-central-water-commission-cwc
- **Coverage:** Krishna basin (1961-2025)
- **Stations:**
  - Vijayawada (Krishna River) - HFL: 19.332 m
  - Prakasam Barrage - Station code not identified
- **Live Data:** Available via manual dashboard (https://aff.india-water.gov.in/table.php)
- **Note:** Live data requires manual dashboard access, no public API
- **Required for:** Flood prediction, river level forecasting
- **Collection Method:** Manual CSV download from NWDP portal

### 2. Flood Extent Maps
- **What is missing:** High-resolution georeferenced flood extent maps for Vijayawada
- **Why missing:** NRSC maps are PDF format only, not georeferenced
- **Available via:** NRSC/ISRO (PDF maps)
- **URLs:**
  - https://ndem.nrsc.gov.in/documents/Disaster_Document/2024/AP/
  - https://apsac.ap.gov.in/?page_id=7308
- **Dates:**
  - 2024-09-01 (CAS500-1)
  - 2024-09-06 (TerraSAR X)
  - 2024-09-11 (Resourcesat-2 AWiFS)
  - 2024-09-12 (Sentinel-1A SAR)
  - 2024-09-13 (Sentinel-1A SAR)
- **Format:** PDF
- **Projection:** WGS 1984 UTM Zone 43N (documented in PDF)
- **Note:** PDF format requires manual georeferencing with GIS tools
- **Required for:** Spatial flood validation, neighbourhood-level flood overlap verification
- **Collection Method:** Manual georeferencing with QGIS

### 3. Flood Labels
- **What is missing:** Supervised flood labels for machine learning
- **Why missing:** No flood labeling dataset exists
- **Available via:** Ground truth data collection or partnership with flood management authority
- **Required for:** Supervised flood prediction
- **Blocker Level:** HIGH (no supervised learning possible without labels)
- **Collection Method:** Manual labeling from ground truth data or partnership with APSDMA/CWC

### 4. Budameru Continuous Monitoring
- **What is missing:** Continuous Budameru river water level monitoring
- **Why missing:** No dedicated Budameru gauge station identified
- **Available via:** Budameru breach locations documented in APSDMA static layer
- **Note:** No continuous monitoring system with API access
- **Required for:** Budameru-specific flood prediction
- **Blocker Level:** MEDIUM

## Current Project Status

**Flood Module Status:** PARTIALLY OPERATIONAL
- ✅ APSDMA static layers downloaded and validated
- ✅ Backend endpoints added for local APSDMA data
- ✅ Weather rainfall data operational (used as proxy)
- ❌ River level data NOT downloaded
- ❌ Flood extent maps NOT georeferenced
- ❌ Flood labels NOT available
- ❌ Flood prediction NOT implemented (no labels)
- ❌ Real-time river level data NOT available (manual dashboard only)

**Backend Services:** `backend/app/services/flood_service.py`

**API Endpoints:**
- `/api/flood/overview` (all flood data sources)
- `/api/flood/rainfall` (current and forecast rainfall)
- `/api/flood/rainfall/historical` (historical rainfall)
- `/api/flood/apsdma/layer/{layer_id}` (APSDMA API query)
- `/api/flood/local/layer/{layer_name}` (local APSDMA layer - NEW)
- `/api/flood/local/summary` (local APSDMA summary - NEW)
- `/api/flood/river-levels` (river level status)
- `/api/flood/alerts` (flood alert status)
- `/api/flood/extent` (flood extent status)
- `/api/flood/history` (historical flood information)

**Frontend Display:** Flood dashboard (source information only, no real-time flood data)

## Important Distinctions

1. **Rainfall ≠ Flood:** Weather rainfall data is available, but this is NOT flood data. Rainfall is a causal factor for flooding, but does not indicate flood extent, depth, or severity.

2. **APSDMA Static ≠ Real-Time:** APSDMA layers are static historical data, NOT real-time flood monitoring. They provide regional context, not live flood status.

3. **PDF Maps ≠ Geospatial Layers:** NRSC flood maps are PDF format, not downloadable geospatial layers. They require manual georeferencing with GIS tools.

4. **Budameru ≠ Krishna River:** Budameru is a separate canal system from the Krishna River. Budameru breaches are documented in APSDMA static layer, but Budameru continuous monitoring is not available.

## Data Collection Requirements

To make flood prediction feasible, the following data would need to be collected:

### Option 1: Download CWC Historical River Level Data
- **Method:** Manual CSV download from NWDP portal
- **Timeline:** 1-2 days
- **Cost:** Free
- **Pros:** Historical time-series data (1961-2025)
- **Cons:** Manual download, station codes not yet identified

### Option 2: Georeference NRSC Flood Maps
- **Method:** Manual georeferencing with QGIS
- **Timeline:** 1-2 weeks
- **Cost:** Free (requires GIS expertise)
- **Pros:** High-resolution flood extent maps
- **Cons:** Time-consuming, accuracy depends on control points

### Option 3: Partnership with APSDMA/CWC
- **Target:** APSDMA, CWC, VMC
- **Status:** No established partnership
- **Pros:** Potential access to real-time data and official flood labels
- **Cons:** Bureaucratic process, no guaranteed access

## Conclusion

Flood prediction is NOT currently feasible without flood labels. The project has APSDMA static layers (regional context) and weather rainfall data (causal factor), but NO supervised flood labels for machine learning. To enable flood prediction, ground truth data collection or partnership with flood management authority would be required.

# Flood API Integration Documentation

## Status: PARTIALLY INTEGRATED

Flood data has TWO levels of integration:
1. ✅ APSDMA ArcGIS FeatureServer (API-only access, static historical layers)
2. ✅ APSDMA layers downloaded and validated locally
3. ❌ CWC river level data (available but not downloaded)
4. ❌ NRSC flood maps (PDF only, not georeferenced)

## APSDMA ArcGIS FeatureServer

### 1. APSDMA FeatureServer - Static Historical Layers
- **URL:** https://apsdmagis.ap.gov.in/gisserver/rest/services/Hosted/NP_Hazard/FeatureServer
- **Access:** Publicly accessible (no authentication required)
- **Data Type:** Static historical flood layers
- **Update Frequency:** Not real-time (historical data only)
- **License:** Government data (specific license not documented)
- **Attribution Required:** Yes (APSDMA)

**Available Layers:**
- Layer 0: budameru_breaches_2024 (21 features)
- Layer 2: floodforecast_points (198 features)
- Layer 18: krishna_flood_areas (884 features)
- Layer 22: reservoir_flood_zones (9,000 features)
- Other layers: budameru_breach_lines_2024, floodforecast_river_links, floodforecast_catchments, krishna_flood_village_lc

**Query Endpoint Pattern:**
```
https://apsdmagis.ap.gov.in/gisserver/rest/services/Hosted/NP_Hazard/FeatureServer/{layer_id}/query
```

**Query Parameters:**
- where: 1=1 (all features)
- outFields: * (all fields)
- geometry: bounding box (min_lon,min_lat,max_lon,max_lat)
- geometryType: esriGeometryEnvelope
- inSR: 4326 (WGS84)
- spatialRel: esriSpatialRelIntersects
- returnGeometry: true
- f: json

**Integration Status:** ✅ INTEGRATED
- Backend service: `backend/app/services/flood_service.py`
- API endpoint: `/api/flood/apsdma/layer/{layer_id}`
- Local download: ✅ 4 layers downloaded (Module 2.2.6)
- Spatial validation: ✅ Completed (Module 2.2.7)
- Local endpoints: ✅ Added (NEW - `/api/flood/local/layer/{layer_name}`, `/api/flood/local/summary`)

## CWC River Level Data

### 2. CWC National Water Data Portal
- **URL:** https://nwdp.nwic.gov.in/dataset/river-water-level-telemetry-hourly-central-water-commission-cwc
- **Access:** Manual CSV download (no API)
- **Data Type:** Historical and live water level data
- **Coverage:** Krishna basin (1961-2025)
- **Update Frequency:** Every 3 hours (live data)
- **License:** Government data (public domain)
- **Attribution Required:** Yes (CWC)

**Available Stations:**
- Vijayawada (Krishna River) - HFL: 19.332 m
- Prakasam Barrage - Station code not identified

**Live Data Access:**
- **URL:** https://aff.india-water.gov.in/table.php
- **Access:** Manual dashboard only (no API)
- **Update Frequency:** Every 3 hours
- **Note:** No public API for programmatic access

**Integration Status:** ❌ NOT INTEGRATED
- Historical data: Available via manual CSV download (not downloaded)
- Live data: Manual dashboard only (no API)
- Reason: Requires manual download and station code identification

## NRSC Flood Maps

### 3. NRSC/ISRO Flood Inundation Maps
- **URL:** https://ndem.nrsc.gov.in/documents/Disaster_Document/2024/AP/
- **Access:** PDF download (no API)
- **Data Type:** Satellite-derived flood extent maps
- **Dates:**
  - 2024-09-01 (CAS500-1)
  - 2024-09-06 (TerraSAR X)
  - 2024-09-11 (Resourcesat-2 AWiFS)
  - 2024-09-12 (Sentinel-1A SAR)
  - 2024-09-13 (Sentinel-1A SAR)
- **Format:** PDF
- **Projection:** WGS 1984 UTM Zone 43N (documented in PDF)
- **Scale:** 1:19,649 to 1:40,000
- **License:** Government data (public domain)
- **Attribution Required:** Yes (NRSC/ISRO)

**Integration Status:** ❌ NOT INTEGRATED
- Format: PDF only (not georeferenced)
- Reason: Requires manual georeferencing with GIS tools
- Note: No programmatic access, neighbourhood-level overlap not verified

## APSAC Reports

### 4. APSAC Budameru Flood Modelling Report
- **URL:** https://apsac.ap.gov.in/wp-content/uploads/2024/09/Budameru_Flood%20Modelling_NRSC.pdf
- **Access:** PDF download (no API)
- **Data Type:** Narrative report with modeling results
- **Content:** Budameru river flash flood hydrological and hydrodynamic modelling
- **Key Finding:** Ajit Singh Nagar mentioned as severely affected (flood depths up to 14.67 ft)
- **Format:** PDF report
- **Integration Status:** ❌ NOT INTEGRATED (narrative report, not geospatial data)

## Current Project Status

**Flood Module Status:** PARTIALLY OPERATIONAL
- ✅ APSDMA FeatureServer integrated (API-only access)
- ✅ APSDMA layers downloaded and validated locally
- ✅ Backend endpoints added for local APSDMA data
- ✅ Weather rainfall data operational (used as proxy)
- ❌ CWC river level data NOT downloaded
- ❌ NRSC flood maps NOT georeferenced
- ❌ Flood labels NOT available
- ❌ Flood prediction NOT implemented (no labels)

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

## Faculty Review Demonstration

**Show:**
- APSDMA FeatureServer URL and layer information
- Downloaded APSDMA layers (3 Krishna flood areas, 1 Budameru breach, 26 reservoir zones)
- Spatial validation results (0-5% intersection with Ajit Singh Nagar)
- CWC river level data availability (manual download only)
- NRSC flood maps (PDF only, not georeferenced)

**Clarify:**
- APSDMA data is static historical, NOT real-time monitoring
- APSDMA data is regional (Krishna River basin), not neighbourhood-specific
- Small intersection percentage (0-5%) indicates limited neighbourhood-level detail
- CWC river level data requires manual download
- NRSC flood maps require manual georeferencing
- No flood labels available for supervised learning

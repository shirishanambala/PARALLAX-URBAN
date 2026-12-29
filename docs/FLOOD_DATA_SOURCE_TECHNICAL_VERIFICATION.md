# Flood Data Source Technical Verification

**Module 2.2.5A: Flood Data Source Technical Verification**

---

## Verification Information

**Verification Date:** 2026-11-17

**Verification Type:** Technical source validation (read-only API inspection)

**Study Area:** Ajit Singh Nagar, Vijayawada, Andhra Pradesh, India

**Project Context:** PARALLAX-URBAN urban digital twin prototype focused on flood-risk analysis, traffic analysis, and parking prediction

---

## Existing Documentation Review

### Files Read

1. **docs/FLOOD_DATA_AVAILABILITY_AUDIT.md** - Previous audit identifying potential sources
2. **docs/WEATHER_API_INTEGRATION.md** - Weather API implementation details
3. **docs/OSM_STUDY_AREA_VALIDATION.md** - OSM study area validation
4. **docs/BOUNDARY_AND_DATA_ACCESS_REVIEW.md** - Boundary and data access review

### Existing Weather Integration Status

**Status:** Module 2.2.4 COMPLETE

**Coordinates:**
- Requested: 16.5394512°N, 80.6404977°E
- API actual: 16.555359°N, 80.64824°E
- Offset: ~1.6 km from requested location

**Available Variables:**
- Precipitation (mm)
- Rain (mm)
- Temperature (°C)
- Relative humidity (%)
- Wind speed (km/h)

**Reuse for Flood Monitoring:**
- Current precipitation can be combined with river levels
- Historical rainfall can be correlated with historical floods
- Forecast precipitation can provide early warning

---

## APSDMA ArcGIS FeatureServer Verification

### Service Metadata

**Service URL:** https://apsdmagis.ap.gov.in/gisserver/rest/services/Hosted/NP_Hazard/FeatureServer

**Service ID:** ac3c805402ca4dddb55aeef7539a5cad

**Spatial Reference:** EPSG:3857 (Web Mercator)

**Capabilities:** Create, Editing, Uploads, Query, Update, Delete

**Max Record Count:** 5,000

**Supported Query Formats:** JSON, geoJSON, PBF

**Current Version:** 10.91

**Geographic Extent (Initial):**
- XMin: 8,962,223.96
- YMin: 1,863,339.28
- XMax: 8,992,164.72
- YMax: 1,881,055.75
- Covers Andhra Pradesh region

### Layer Verification Results

#### Layer 0: budameru_breaches_2024

**Layer ID:** 0

**Layer Name:** budameru_breaches_2024

**Geometry Type:** esriGeometryPoint

**Record Count:** 21

**Fields:**
- objectid_1 (OID)
- objectid (Integer)
- name (String, 4000 chars)
- folderpath (String, 4000 chars)
- symbolid (String, 4000 chars)
- altmode (String, 4000 chars)
- base (String, 4000 chars)
- snippet (String, 4000 chars)
- popupinfo (String, 4000 chars)
- haslabel (String, 4000 chars)
- labelid (String, 4000 chars)
- district_name (String, 4000 chars)
- mandal_name (String, 4000 chars)
- data_source (String, 4000 chars)

**Geometry Extent:**
- XMin: 8,963,584.90
- YMin: 1,864,144.57
- XMax: 8,990,803.77
- YMax: 1,880,250.46

**Temporal Information:** No timestamp fields identified in schema

**Data Type Classification:** Static historical spatial layer (2024 breaches)

**Live Monitoring:** NO - This is a static record of 2024 breach locations, not live monitoring

**Observation vs Forecast:** Neither - This is a post-event documentation layer

**Timestamp Availability:** No explicit timestamp field (created_at not present in this layer)

**Most Recent Record Date:** Not determinable from schema (layer name indicates 2024)

---

#### Layer 5: budameru_breach_lines_2024

**Layer ID:** 5

**Layer Name:** budameru_breach_lines_2024

**Geometry Type:** esriGeometryPolyline

**Record Count:** Not queried (schema inspection only)

**Data Type Classification:** Static historical spatial layer (2024 breach lines)

**Live Monitoring:** NO

**Observation vs Forecast:** Neither - Post-event documentation

---

#### Layer 2: floodforecast_points

**Layer ID:** 2

**Layer Name:** floodforecast_points

**Geometry Type:** esriGeometryPoint

**Fields:**
- objectid (OID)
- gid (Integer)
- f__gid (Integer)
- f____gid (Integer)
- f______gid (Double)
- fid_ (Double)
- f________gi (Double)
- f__________ (Double)
- location_u (String)
- point_na_1 (String)
- downstream (String)
- state (String)
- basin (String)
- point_type (String)
- latitude (Double)
- longitude (Double)
- distance__ (Double)
- travel_tim (Double)
- capacity__ (Double)
- frl__m_ (Double)
- dead_stora (Double)
- dead_sto_1 (Double)
- wl__m_ (String)
- dl__m_ (String)
- hfl__m_ (String)
- hfl__year_ (String)
- point_name (String)
- obj_id (Double)

**Sample Records (3):**
1. Ravirala FFS (CANAL, 16.809346°N, 80.123641°E, Andhra Pradesh)
2. Rudravaram FFS (CANAL, 16.799213°N, 80.359076°E, Andhra Pradesh)
3. Vellaturu FFS (CANAL, 16.689702°N, 80.640577°E, Andhra Pradesh)

**Note:** Vellaturu is geographically close to Vijayawada (80.640577°E vs Vijayawada ~80.64°E)

**Query Result for basin='Krishna':** No records returned (field may be null or use different value)

**Temporal Information:** No timestamp fields identified

**Data Type Classification:** Static infrastructure metadata (forecast station locations)

**Live Monitoring:** NO - This is a station registry, not live data

**Observation vs Forecast:** Neither - This is station location metadata

**Live Data Availability:** NO - The layer contains station locations, not live forecasts

---

#### Layer 18: krishna_flood_areas

**Layer ID:** 18

**Layer Name:** krishna_flood_areas

**Geometry Type:** esriGeometryPolygon

**Record Count:** 884

**Fields:**
- objectid_12_13 (OID)
- objectid (Integer)
- objectid_12 (Double)
- objectid_1 (Double)
- dname (String)
- dmname (String)
- dvname (String)
- dhabcode (String)
- nhabcode (String)
- dcode (String)
- mcode (String)
- vcode (String)
- dmv_code (String)
- temp (String)
- shape_leng (Double)
- shape_le_1 (Double)
- source_table (String)
- created_at (Date)
- district_28_legacy (String)
- district_code_28_legacy (String)
- district_name (String)
- district_lgd (Double)
- SHAPE__Length (Virtual)
- SHAPE__Area (Virtual)

**Temporal Information:** created_at field present (Date type)

**Geometry Extent:**
- XMin: 8,828,383.53
- YMin: 1,771,131.93
- XMax: 9,032,887.07
- YMax: 1,901,517.15

**Data Type Classification:** Static historical spatial layer (Krishna flood zones)

**Live Monitoring:** NO

**Observation vs Forecast:** Neither - Static flood area delineation

**Timestamp Availability:** created_at field exists, but most recent date not queried

---

#### Layer 19: krishna_flood_village_lc

**Layer ID:** 19

**Layer Name:** krishna_flood_village_lc

**Geometry Type:** esriGeometryPolygon

**Record Count:** Not queried (sample only)

**Fields:**
- objectid_12 (OID)
- objectid (Integer)
- objectid_1 (Double)
- lucode (String)
- lu0506 (Double)
- lu1112 (Double)
- change (String)
- pilu (String)
- des0506 (String)
- des1112 (String)
- shape_leng (Double)
- shape_le_1 (Double)
- district_name (String)
- district_lgd (Double)
- st_area_geom_ (Double)
- st_perimeter_geom_ (Double)
- SHAPE__Length (Virtual)
- SHAPE__Area (Virtual)

**Sample Record (1):**
- District: Srikakulam
- LUCODE: "020104"
- LU0506: 13
- LU1112: 13
- Change: "NO"
- Description: "Agricultural Land-Crop Land-Cropped in 2 seasons"

**Temporal Information:** No timestamp fields identified

**Data Type Classification:** Static land use/flood classification layer

**Live Monitoring:** NO

**Observation vs Forecast:** Neither - Static classification

---

#### Layer 22: reservoir_flood_zones

**Layer ID:** 22

**Layer Name:** reservoir_flood_zones

**Geometry Type:** esriGeometryPolygon

**Record Count:** Not queried

**Data Type Classification:** Static reservoir flood zone delineation

**Live Monitoring:** NO

---

### APSDMA FeatureServer Summary

**Total Layers:** 23

**Flood-Related Layers:** 11 (budameru_breaches_2024, budameru_breach_lines_2024, floodforecast_points, floodforecast_river_links, floodforecast_catchments, flood_zones, krishna_flood_areas, krishna_flood_village_lc, godavari_flood_areas, godavari_flood_inundation, godavari_flood_mandals, reservoir_flood_zones)

**Live Data Layers:** NONE - All inspected layers are static metadata or historical documentation

**Static Historical Layers:**
- budameru_breaches_2024 (21 points)
- budameru_breach_lines_2024 (lines)
- krishna_flood_areas (884 polygons)
- krishna_flood_village_lc (village-level classification)

**Station Registry:**
- floodforecast_points (station locations, not live data)

**Classification:** Static historical spatial layers + station registry (NO live monitoring)

**Actual Current Observations:** NOT AVAILABLE through this service

**Model Forecasts:** NOT AVAILABLE through this service

---

## CWC Station Identification

### CWC Live Flood Forecast Portal

**URL:** https://aff.india-water.gov.in/table.php

**Last Model Run:** 2026-11-17 15:46

**Update Frequency:** Every 3 hours (per disclaimer)

**Structure:**
- CWC Stations table with station details
- Short-Range Forecast (current)
- Day-1 through Day-7 Forecast columns
- Separate table for reservoir inflow forecasts

**Station Information Displayed:**
- Site name
- River
- District
- State
- WL;DL;HFL (Water Level, Danger Level, High Flood Level)
- Date Time
- Flood condition
- Forecast water levels (7 days)

**Limitation:** The table is rendered as HTML with no visible station codes or unique identifiers in the rendered markup

**Access Method:** Manual dashboard access only (no public API visible)

**Programmatic Access:** NOT AVAILABLE (would require web scraping, not recommended)

**Classification:** Manual dashboard access only

---

### CWC National Water Data Portal (NWDP)

**URL:** https://nwdp.nwic.gov.in/dataset/river-water-level-telemetry-hourly-central-water-commission-cwc

**Available Datasets for Krishna Basin:**
1. River Water Level Telemetry Hourly CWC Krishna (1961-1990) - CSV
2. River Water Level Telemetry Hourly CWC Krishna (1991-2020) - CSV
3. River Water Level CWC Krishna (2021-2025) Telemetry Hourly - CSV

**Format:** CSV download

**Access Method:** Manual download from NWDP website

**Variables:** Date, station identifier, geographic hierarchy, water level values

**Temporal Resolution:** Hourly

**Historical Coverage:** 1961-2025 (64 years)

**Live Data:** NOT through NWDP (NWDP provides historical archives, not live data)

**Station Codes:** Not visible in dataset listing (would require downloading CSV to inspect)

**Classification:** Downloadable historical dataset (CSV)

---

### CWC Station Code Investigation

**Search Results:**
- CWC maintains 53 gauge-discharge sites in Krishna basin
- CWC maintains 9 flood forecasting stations in Krishna basin
- Academic paper references "Krishna river at Prakasam barrage, Vijayawada" with CWC data from 1965-1966 to 2019-2020
- CWC daily bulletin (2019) shows Prakasam Barrage in the station list

**Specific Station Information Found:**
From CWC daily bulletin (2019):
- Station: Prakasam Barrage
- River: Krishna
- FRL: 17.39 m (57.05 ft)
- Live Capacity at FRL: 86.94 MCM (3.07 TMC)
- Water Level at 0800 Hours: 15.58 m (51.12 ft)
- Live Storage: 1026.03 MCM (36.23 TMC)
- % of Live Storage: 30.67%
- Average Inflow (last 24 hours): 0.00 MCM (0.00 TMC)
- Average Outflow (last 24 hours): 0.00 MCM (0.00 TMC)

**Station Code Not Identified:** The exact CWC station code for Prakasam Barrage was not found in the search results. The NWDP CSV files would need to be downloaded to identify station codes.

**Classification:** Historical time series available (via NWDP CSV), Live data available (via CWC dashboard), Station codes NOT identified

---

## HydroSwift Dependency Verification

### Package Investigation

**Repository:** https://github.com/carbform/HydroSwift

**Maintenance Status:**
- Last commit: Recent (54 commits)
- Tests: Passing (badge shown)
- Documentation: Available on ReadTheDocs
- Stars: 0 (very low adoption)
- Forks: 1

**Python Compatibility:** Not explicitly stated in README (assumed Python 3.x)

**Dependencies:**
- pandas
- geopandas
- matplotlib
- requests

**Required Dependencies Status:**
- pandas: Already installed (from Module 2.2.2)
- geopandas: Already installed (from Module 2.2.2)
- matplotlib: NOT installed (would need to be added)
- requests: NOT installed (httpx is installed instead)

**Data Sources Supported:**
- India-WRIS (https://indiawris.gov.in/)
- CWC Flood Forecasting System (https://ffs.india-water.gov.in/)

**Installation:**
```bash
git clone https://github.com/carbform/HydroSwift.git
cd swift
pip install -e .          # core
pip install -e .[all]     # with plotting + geospatial extras
```

**CLI Usage:**
```bash
hyswift --cwc-basin Krishna Godavari
```

**Python API:**
```python
import hydroswift
hydroswift.cwc.download(station=["station_code"], merge=True)
```

**Output Structure:**
```
output/
  cwc/<basin>/stations/*.csv
  cwc/cwc_waterlevel*.gpkg
```

**Actual CWC Dataset Support:**
- The README mentions CWC Flood Forecasting System (ffs.india-water.gov.in)
- The NWDP (nwdp.nwic.gov.in) is a different portal
- It is unclear whether HydroSwift supports NWDP historical data

**Limitations:**
- Very low adoption (0 stars) suggests limited community validation
- Dependencies include matplotlib (not currently installed)
- Dependencies include requests (httpx is installed instead)
- Unclear whether it supports the specific Krishna basin datasets needed
- Station codes required (not yet identified)

---

## Direct HTTP/CSV Access Assessment

### Alternative to HydroSwift

**Method:** Direct HTTP download from NWDP + pandas CSV processing

**Advantages:**
- No new dependencies required (pandas already installed)
- Simpler dependency tree
- More control over data processing
- No need for station codes (can inspect CSV after download)

**Disadvantages:**
- Requires manual inspection of CSV structure
- Requires identifying relevant stations from CSV
- No built-in CWC forecast system integration

**Recommendation:** Direct HTTP/CSV access is simpler and more reliable than HydroSwift for this use case

---

## NRSC/ISRO Bhuvan Verification

### WMS Service Verification

**WMS GetCapabilities URL:** https://bhuvan-vec2.nrsc.gov.in/bhuvan/gwc/service/wms?request=GetCapabilities&service=WMS

**Service Status:** OPERATIONAL

**Supported Formats:**
- image/png
- image/jpeg
- image/gif
- image/png8
- text/html
- application/json
- application/vnd.ogc.gml/3.1.1
- text/xml
- application/vnd.ogc.gml
- text/plain
- application/vnd.ogc.se_xml

**Supported Coordinate Systems:**
- EPSG:4326 (WGS84)
- EPSG:900913 (Web Mercator)

**Layer Count:** 200+ layers listed in GetCapabilities

**Flood-Related Layers Found:**
- disaster:kl_landslides_new (Kerala landslides)
- disaster:AS_SLIM_2014_GCS (Andaman 2014 landslides)
- disaster:MH_SLIM_2014_GCS (Maharashtra 2014 landslides)

**Krishna/Vijayawada Specific Layers:** NOT FOUND in the GetCapabilities list

**September 2024 Flood Layers:** NOT FOUND in the GetCapabilities list

**Most Layers Identified:**
- Land use/land cover (SISDP, SISDP v2)
- Wasteland layers
- Watershed layers
- Administrative boundaries
- AIBP canal boundaries
- PMGSY roads
- Forest layers
- School-related layers
- Disaster layers (limited, mostly landslides)

**Limitation:** The WMS service appears to be a general Bhuvan thematic service, not the specific Disaster Management Support flood service mentioned in the Module 2.2.5 audit

**Correct NRSC Disaster Service URL:** May be different from the general Bhuvan WMS endpoint tested

**Classification:** WMS service operational, but September 2024 flood layers NOT FOUND in tested endpoint

---

## Spatial Relevance Assessment

### Ajit Singh Nagar Study Area

**Provisional Reference Point:** 16.5394512°N, 80.6404977°E

**OSM Bounding Box:**
- North: 16.5494512°N
- South: 16.5294512°N
- East: 80.6504977°E
- West: 80.6304977°E
- Area: ~4.8 km²

**APSDMA Layer Spatial Coverage:**
- budameru_breaches_2024: Extent covers Vijayawada region (includes study area coordinates)
- krishna_flood_areas: Extent covers Krishna basin (includes study area coordinates)
- krishna_flood_village_lc: Extent covers Krishna basin (includes study area coordinates)

**Neighbourhood-Level Overlap:**
- budameru_breaches_2024: 21 point features, but no specific Ajit Singh Nagar breach identified
- krishna_flood_areas: 884 polygons, but no neighbourhood-level classification visible in sample
- krishna_flood_village_lc: Village-level classification, but sample was from Srikakulam (not Krishna district)

**Conclusion:** The APSDMA layers cover the geographic region, but neighbourhood-level Ajit Singh Nagar-specific data has NOT been verified. Without querying the specific layers with spatial filters, actual overlap cannot be confirmed.

---

## Final Source Classification

### Verified Live Observation
- NONE - No verified live observation data sources found

### Verified Forecast
- NONE - No verified forecast data sources found (APSDMA floodforecast_points is a station registry, not live forecasts)

### Verified Historical Time Series
- CWC Krishna basin water levels (1961-2025) via NWDP CSV - Downloadable historical dataset
- Classification: Downloadable historical dataset (manual CSV download)

### Static Historical Spatial Layer
- APSDMA budameru_breaches_2024 (21 points) - Static 2024 breach locations
- APSDMA budameru_breach_lines_2024 (lines) - Static 2024 breach lines
- APSDMA krishna_flood_areas (884 polygons) - Static Krishna flood zones
- APSDMA krishna_flood_village_lc (polygons) - Static village-level classification
- Classification: Static historical spatial layers (ArcGIS FeatureServer)

### Manual Dashboard Access Only
- CWC Live Flood Forecast (https://aff.india-water.gov.in/table.php) - Live water levels and 7-day forecast
- APSDMA CWC Forecast (https://apsdmagis.ap.gov.in/reservoirs/cwc-forecast.html) - Live Krishna basin water levels
- APSDMA Hazard Portal (https://apsdmagis.ap.gov.in/weather-watch/portal-home.html) - Hazard monitoring dashboard
- Classification: Manual dashboard access only (no public API)

### Unavailable or Unverified
- Budameru River continuous monitoring - Not available (no dedicated gauge)
- NRSC/ISRO September 2024 flood WMS layers - Not found in tested WMS endpoint
- CWC station codes for Prakasam Barrage - Not identified (would require CSV download)
- Neighbourhood-level Ajit Singh Nagar flood overlap - Not verified (requires spatial query)
- HydroSwift for CWC data - Unclear support for NWDP datasets, low adoption

---

## Missing Data and Access Limitations

### High Priority Missing Data

1. **Live Budameru River Water Levels**
   - Status: UNAVAILABLE
   - Limitation: No dedicated Budameru gauge station identified
   - Impact: Cannot monitor main flood source for Ajit Singh Nagar

2. **Live Krishna River Water Levels (Programmatic)**
   - Status: MANUAL ACCESS ONLY
   - Limitation: CWC dashboard has no public API
   - Impact: Cannot programmatically access live data

3. **Neighbourhood-Level Flood Extent (Ajit Singh Nagar)**
   - Status: UNVERIFIED
   - Limitation: APSDMA layers cover region but neighbourhood overlap not confirmed
   - Impact: Cannot determine actual flood overlap for study area

### Medium Priority Missing Data

4. **CWC Station Codes**
   - Status: NOT IDENTIFIED
   - Limitation: Station codes not visible in NWDP dataset listing
   - Impact: Cannot use HydroSwift or other station-specific APIs

5. **NRSC September 2024 Flood WMS**
   - Status: NOT FOUND
   - Limitation: Tested WMS endpoint does not contain September 2024 flood layers
   - Impact: Cannot access satellite flood extent via WMS

### Low Priority Missing Data

6. **Official APWRIMS API**
   - Status: NOT PUBLICLY DOCUMENTED
   - Limitation: No public API identified
   - Impact: Reservoir data access limited to unofficial third-party app

---

## Recommended Implementation Approach

### Option 1: APSDMA FeatureServer Integration (Recommended)

**Rationale:**
- APSDMA FeatureServer is operational and supports OGC-compliant JSON queries
- Contains static historical spatial layers relevant to Krishna basin
- No new dependencies required (can use existing httpx)
- Provides context for flood-prone areas

**Proposed Actions:**
1. Implement backend service to query APSDMA FeatureServer
2. Query krishna_flood_areas layer with spatial filter for Ajit Singh Nagar bounding box
3. Query budameru_breaches_2024 layer with spatial filter
4. Display results on map with clear attribution
5. Document that these are static historical layers (not live data)

**Limitations:**
- No live data
- No forecasts
- Neighbourhood-level overlap requires spatial query verification

**Dependencies:** None (uses existing httpx)

---

### Option 2: CWC Historical Data Integration

**Rationale:**
- CWC NWDP provides 64 years of historical Krishna basin water level data
- Can be correlated with historical rainfall data (Module 2.2.4)
- Provides historical context for flood patterns

**Proposed Actions:**
1. Download "River Water Level CWC Krishna (2021-2025) Telemetry Hourly" CSV from NWDP
2. Inspect CSV to identify relevant stations and station codes
3. Parse CSV with pandas (already installed)
4. Identify Prakasam Barrage or Vijayawada-relevant stations
5. Implement backend service to serve historical data

**Limitations:**
- Manual download required (no API)
- Station codes not identified yet
- No live data (historical only)
- Large file size (5 years of hourly data)

**Dependencies:** None (uses existing pandas)

---

### Option 3: Hybrid Approach (Best for Prototype)

**Rationale:**
- Combine APSDMA static spatial layers with CWC historical data
- Use existing weather data (Module 2.2.4) for rainfall context
- Provides comprehensive flood context without live monitoring

**Proposed Actions:**
1. Implement APSDMA FeatureServer integration (Option 1)
2. Download and process CWC historical CSV (Option 2)
3. Combine with existing weather API data
4. Create dashboard showing:
   - Static flood-prone areas (APSDMA)
   - Historical water level patterns (CWC)
   - Current rainfall (Open-Meteo)
   - Historical rainfall (Open-Meteo)

**Limitations:**
- No live river level monitoring
- No live flood forecasts
- Historical data only for river levels

**Dependencies:** None (uses existing tools)

---

### Option 4: Proceed to Parking Prediction (Alternative)

**Rationale:**
- Flood data integration requires significant effort for limited live data
- OSM has road and building coverage but zero parking features
- Weather data can support parking demand modelling
- Flood data can return later when live APIs become available

**Proposed Actions:**
1. Generate synthetic parking data based on OSM road/building data
2. Implement parking prediction models
3. Use weather data for demand modelling
4. Return to flood data integration when live APIs improve

**Dependencies:** None (uses existing tools)

---

## Tests Performed

### APSDMA FeatureServer Tests
- ✓ Service metadata retrieved successfully
- ✓ Layer 0 (budameru_breaches_2024) inspected: 21 records, point geometry
- ✓ Layer 18 (krishna_flood_areas) inspected: 884 records, polygon geometry
- ✓ Layer 19 (krishna_flood_village_lc) inspected: sample record retrieved
- ✓ Layer 2 (floodforecast_points) inspected: 3 sample records retrieved
- ✓ Query for basin='Krishna' in floodforecast_points: No results (field may be null)
- ✓ Spatial reference verified: EPSG:3857 (Web Mercator)

### CWC Portal Tests
- ✓ CWC live forecast dashboard accessed successfully
- ✓ Last model run timestamp verified: 2026-11-17 15:46
- ✓ NWDP dataset listing accessed successfully
- ✓ Krishna basin datasets confirmed: 1961-1990, 1991-2020, 2021-2025

### HydroSwift Investigation
- ✓ GitHub repository accessed
- ✓ README documentation reviewed
- ✓ Dependencies identified (pandas, geopandas, matplotlib, requests)
- ✓ Installation instructions reviewed
- ✓ Usage examples reviewed

### NRSC WMS Tests
- ✓ WMS GetCapabilities retrieved successfully
- ✓ Service status: Operational
- ✓ 200+ layers listed
- ✓ Flood-related layers searched: Limited to landslides, no September 2024 flood layers found

### Limitation
- **No data downloads performed** (read-only verification)
- **No spatial queries executed** (metadata inspection only)
- **No API authentication tested** (all sources are public)

---

## Files Inspected

1. `docs/FLOOD_DATA_AVAILABILITY_AUDIT.md` - Previous audit
2. `docs/WEATHER_API_INTEGRATION.md` - Weather API documentation
3. `docs/OSM_STUDY_AREA_VALIDATION.md` - OSM validation
4. `docs/BOUNDARY_AND_DATA_ACCESS_REVIEW.md` - Boundary review

---

## Files Created

1. `docs/FLOOD_DATA_SOURCE_TECHNICAL_VERIFICATION.md` - This document

---

## Files Modified

None (read-only verification)

---

## Known Issues and Unresolved Limitations

1. **No Live River Level API:** CWC live data available only via manual dashboard, no public API identified
2. **Station Codes Not Identified:** CWC station codes for Prakasam Barrage not found in documentation
3. **Neighbourhood-Level Overlap Unverified:** APSDMA layers cover region but Ajit Singh Nagar-specific overlap not confirmed
4. **NRSC September 2024 WMS Not Found:** Tested WMS endpoint does not contain September 2024 flood layers
5. **HydroSwift Uncertainty:** Low adoption (0 stars), unclear support for NWDP datasets, requires matplotlib
6. **Budameru Monitoring Absent:** No dedicated Budameru water level gauge identified

---

## Conclusion

**Module 2.2.5A Status:** COMPLETE

This technical verification determined:

**APSDMA Layer Verification:**
- budameru_breaches_2024: 21 point features (static 2024 data)
- krishna_flood_areas: 884 polygon features (static flood zones)
- krishna_flood_village_lc: Village-level classification (static)
- floodforecast_points: Station registry (not live forecasts)
- **Classification:** Static historical spatial layers + station registry (NO live monitoring)

**CWC Station Identification:**
- Krishna basin historical data available via NWDP CSV (1961-2025)
- Prakasam Barrage mentioned in CWC documentation
- Live data available via CWC dashboard (manual access only)
- Station codes NOT identified (would require CSV download)
- **Classification:** Downloadable historical dataset (CSV), Manual dashboard access only (live)

**HydroSwift Recommendation:**
- NOT RECOMMENDED for this use case
- Low adoption (0 stars), requires matplotlib, unclear NWDP support
- Direct HTTP/CSV access simpler and more reliable

**NRSC Service Verification:**
- WMS service operational but September 2024 flood layers NOT FOUND
- May be using wrong endpoint (general Bhuvan vs Disaster Management Support)
- **Classification:** WMS operational but relevant layers not found

**Spatial Relevance:**
- APSDMA layers cover geographic region
- Neighbourhood-level Ajit Singh Nagar overlap NOT verified
- Requires spatial query for confirmation

**Final Classification:**
- **Verified Live Observation:** NONE
- **Verified Forecast:** NONE
- **Verified Historical Time Series:** CWC Krishna basin (CSV download)
- **Static Historical Spatial Layer:** APSDMA layers (ArcGIS FeatureServer)
- **Manual Dashboard Access Only:** CWC live forecast, APSDMA dashboards
- **Unavailable or Unverified:** Budameru monitoring, NRSC September 2024 WMS, station codes

**Recommended Implementation:** Option 3 - Hybrid approach combining APSDMA static layers, CWC historical data, and existing weather data

---

**End of Module 2.2.5A Documentation**

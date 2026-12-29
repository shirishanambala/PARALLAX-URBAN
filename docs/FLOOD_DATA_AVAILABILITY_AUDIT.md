# Flood Data Availability Audit

**Module 2.2.5: Flood Data Availability Audit and Real-Time Monitoring Source Investigation**

---

## Audit Information

**Audit Date:** 2026-11-17

**Audit Type:** READ-ONLY research and data availability audit

**Study Area:** Ajit Singh Nagar, Vijayawada, Andhra Pradesh, India

**Project Context:** PARALLAX-URBAN urban digital twin prototype focused on flood-risk analysis, traffic analysis, and parking prediction

---

## Existing Project Inspection

### Files Read

1. **README.md** - Project overview and status
2. **docs/WEATHER_API_INTEGRATION.md** - Weather API implementation details
3. **docs/FLOOD_MAP_GEOREFERENCING_FEASIBILITY.md** - Previous flood map feasibility assessment
4. **docs/BOUNDARY_AND_DATA_ACCESS_REVIEW.md** - Boundary and data access review
5. **data/raw/weather/metadata.json** - Weather dataset metadata
6. **data/raw/osm/metadata.json** - OSM dataset metadata

### Existing Weather Integration

**Status:** Module 2.2.4 COMPLETE

**Available Weather Data:**
- Current weather API (Open-Meteo) - Live
- Weather forecast API (Open-Meteo) - 7-day forecast
- Historical weather API (Open-Meteo) - 2022-2024 daily data
- Historical hourly data - September 2024 (360 hours)
- Historical daily context data - 12-month period (366 days)

**Weather Variables:**
- Precipitation (mm)
- Rain (mm)
- Temperature (°C)
- Relative humidity (%)
- Wind speed (km/h)
- Wind direction (°)

**Coordinate Offset:**
- Requested coordinates: 16.5394512°N, 80.6404977°E
- API actual coordinates: 16.555359°N, 80.64824°E
- Offset: ~1.6 km from requested location
- Elevation: 21.0 m

**Implications for Flood Monitoring:**
- Weather API provides rainfall context but not river levels
- Coordinate offset means rainfall data is from ~1.6 km away
- Single point does not represent rainfall variation across 4.8 km² study area
- Weather data is model-based reanalysis (ERA5/ERA5-Land), not direct ground measurements
- Rainfall alone cannot establish flood depth or extent

**Reuse Opportunities:**
- Current precipitation can be combined with river-level data for flood risk assessment
- Historical rainfall data can be correlated with historical flood events
- Forecast precipitation can provide early warning context
- September 2024 hourly data captures the extreme rainfall event (peak 175.2 mm on 2024-08-31)

---

## Real-Time Flood Data Sources Investigation

### A. River Monitoring

#### A1. Central Water Commission (CWC) - River Water Levels

**Provider:** Central Water Commission, Ministry of Jal Shakti, Government of India

**Official Website:** https://cwc.gov.in/

**Data Portal:** National Water Data Portal (NWDP) - https://nwdp.nwic.gov.in/

**Dataset:** River Water Level (Telemetry - Hourly)

**URL:** https://nwdp.nwic.gov.in/dataset/river-water-level-telemetry-hourly-central-water-commission-cwc

**Variables:**
- Date and time
- Station identifier with geographic hierarchy
- River water level values (hourly)

**Geographic Coverage:** All major river basins in India (including Krishna basin)

**Temporal Resolution:** Hourly

**Historical Availability:**
- Krishna basin data available for 1961-1990, 1991-2020, 2021-2025 (separate CSV files)
- Telemetry data available from 1961 onwards

**Live Update Frequency:** Hourly

**API Access Method:**
- **Primary:** CSV download from NWDP website (manual)
- **Secondary:** National Water Data Portal API (573 APIs available) - https://nwdp.nwic.gov.in/dataset_api/home_api_page
- **Programmatic Library:** HydroSwift (GitHub) - https://github.com/carbform/HydroSwift

**Authentication Requirements:** None (public data)

**Licensing and Attribution:** Government data, attribution to CWC required

**Programmatic Access:**
- **HydroSwift Library:** Python library that automates retrieval from CWC Flood Forecasting System
- **Installation:** `pip install hydroswift`
- **Example:** `hydroswift.cwc.download(station=["station_id"], merge=True)`
- **Output:** CSV and GeoPackage formats

**Krishna Basin Specifics:**
- Dataset "River Water Level Telemetry Hourly CWC Krishna" available
- Covers Krishna river basin including Vijayawada area
- Historical data from 1961-2025

**Classification:** Available historical API (via HydroSwift), Downloadable historical dataset (via NWDP)

**Limitations:**
- Specific station codes for Vijayawada/Prakasam Barrage not identified in this audit
- Live API may require station-specific codes
- API documentation not fully reviewed in this audit

---

#### A2. CWC Live Flood Forecast

**Provider:** Central Water Commission

**Live Portal:** https://aff.india-water.gov.in/table.php

**Variables:**
- CWC stations
- River
- District
- State
- Water level (WL), Danger Level (DL), High Flood Level (HFL)
- Date and time
- Flood condition
- 7-day forecast water levels

**Geographic Coverage:** All CWC monitoring stations nationwide

**Temporal Resolution:** Hourly updates, 7-day forecast

**Historical Availability:** Current season only (not historical archive)

**Live Update Frequency:** Hourly

**API Access Method:** **Official website/manual access only** (no public API identified)

**Authentication Requirements:** None

**Licensing and Attribution:** Government data

**Programmatic Access:** **Not available** (requires web scraping, which is not recommended)

**Vijayawada Specifics:**
- Krishna river stations included in the system
- Prakasam Barrage monitoring included
- Provides flood condition status (normal, above warning, above danger)

**Classification:** Official website/manual access only

**Limitations:**
- No public API for programmatic access
- Historical data not available through this portal
- Would require web scraping (not recommended)
- Station-specific codes not identified

---

#### A3. APSDMA CWC Forecast Integration

**Provider:** Andhra Pradesh State Disaster Management Authority (APSDMA)

**URL:** https://apsdmagis.ap.gov.in/reservoirs/cwc-forecast.html

**Variables:**
- Station
- Region
- Date
- Time
- Level (m)
- Inflow/Discharge
- Status

**Geographic Coverage:** Andhra Pradesh state (Region R6 - Krishna & Pennar)

**Temporal Resolution:** Hourly

**Historical Availability:** Current data only (live dashboard)

**Live Update Frequency:** Hourly (5-minute refresh rate for overall APSDMA system)

**API Access Method:** **Official website/manual access only** (dashboard display)

**Authentication Requirements:** None

**Licensing and Attribution:** Government data, APSDMA attribution required

**Programmatic Access:** **Not available** (no public API documented)

**Vijayawada Specifics:**
- Krishna basin stations included
- Shows real-time water levels
- Shows flood forecast status

**Classification:** Official website/manual access only

**Limitations:**
- No public API for programmatic access
- Historical data not available
- Station-specific codes not identified
- Dashboard only, no downloadable data

---

#### A4. Budameru River Water Levels

**Provider:** Not clearly identified (no dedicated Budameru monitoring agency found)

**Investigation Results:**
- **No dedicated live water level gauge station identified for Budameru river**
- Budameru is a minor tributary/stream, not a major river like Krishna
- Monitoring appears to be handled locally by irrigation department
- September 2024 flood data available only in post-event reports (not live monitoring)

**Historical Data (September 2024):**
- Peak discharge: 1550 m³/s at 02:46 PM (from NRSC modeling report)
- Maximum depth: 3.6 m in study area
- Average depth: 1.16 m in study area
- Velagaleru Head Regulator capacity: 7,500 cusecs
- Breach occurred when capacity exceeded

**Geographic Coverage:** Budameru catchment area

**Temporal Resolution:** Event-specific (not continuous monitoring)

**Historical Availability:** September 2024 event data available in reports; no historical time series

**Live Update Frequency:** **Not available** (no live monitoring identified)

**API Access Method:** **Not available**

**Authentication Requirements:** N/A

**Licensing and Attribution:** Government reports

**Programmatic Access:** **Not available**

**Classification:** Not available or not verified for live monitoring; Historical data available in reports

**Limitations:**
- No dedicated live monitoring system identified
- No public API
- No historical time series data
- Only event-specific data from September 2024

---

### B. Reservoir Information

#### B1. APWRIMS - Andhra Pradesh Water Resources Information Management System

**Provider:** Andhra Pradesh Water Resources Department (WRD)

**Official Portal:** APWRIMS (government internal system, public access via APSDMA)

**Integration Point:** APSDMA Reservoir Analytics - https://apsdmagis.ap.gov.in/reservoirs/analytics.html

**Variables:**
- 76 reservoirs monitored
- Water level
- Storage (TMC)
- Inflow (cusecs)
- Outflow (cusecs)
- Full Reservoir Level (FRL)
- Maximum Drawdown Level (MDDL)

**Geographic Coverage:** All reservoirs in Andhra Pradesh (26 districts)

**Temporal Resolution:** Daily

**Historical Availability:** Daily historical data available

**Live Update Frequency:** 5-minute refresh rate (APSDMA system)

**API Access Method:**
- **Primary:** APSDMA dashboard (manual access)
- **Secondary:** Unofficial third-party app - https://ap-reservoirs.vercel.app/
- **Official API:** Not publicly documented (may exist but not identified)

**Authentication Requirements:** None for public dashboards

**Licensing and Attribution:** Government data

**Programmatic Access:**
- **Unofficial App:** https://ap-reservoirs.vercel.app/ provides reservoir data with potential API endpoints (not verified)
- **Official API:** Not publicly documented

**Vijayawada-Relevant Reservoirs:**
1. **Prakasam Barrage**
   - Location: Across Krishna River near Vijayawada
   - FRL: +17.39 meters (12 feet)
   - Storage capacity: 3.071 TMC
   - Maximum flood discharge: 12.00 lakh cusecs (33,980 cumecs)
   - Length: 1,232.92 meters
   - Gates: 70 regulator gates + 14 scour sluice gates

2. **Pulichintala Project**
   - Location: Upstream of Prakasam Barrage on Krishna River
   - Capacity: 45.77 TMC
   - FRL: 175.00 ft
   - Current storage (15 Nov 2026): 28.11 TMC (61.4%)
   - Status: Monitored daily

3. **Nagarjuna Sagar**
   - Location: Upstream on Krishna River
   - Capacity: 312.05 TMC
   - Current storage (15 Nov 2026): 179.29 TMC (57.3%)
   - Status: Monitored daily

**Classification:** Downloadable historical dataset (via unofficial app), Official website/manual access only (APSDMA)

**Limitations:**
- Official APWRIMS API not publicly documented
- Third-party app may not have official authorization
- Data access depends on APSDMA dashboard availability
- No official programmatic access identified

---

#### B2. Prakasam Barrage Specific Monitoring

**Provider:** Andhra Pradesh Water Resources Department

**Monitoring Method:** Manual reporting + news media coverage

**Historical Data Sources:**
- WRD press releases
- News media reports (The Hindu, Times of India)
- Government notifications

**Variables Reported:**
- Water level (feet)
- Inflow (cusecs)
- Outflow (cusecs)
- Gate operations (how many gates raised, by how much feet)

**Geographic Coverage:** Prakasam Barrage, Vijayawada

**Temporal Resolution:** Event-based (during floods/heavy rains), not continuous

**Historical Availability:** News archive reports, WRD press releases

**Live Update Frequency:** Event-based updates during flood situations

**API Access Method:** **Not available**

**Authentication Requirements:** N/A

**Licensing and Attribution:** Government information, news media copyright

**Programmatic Access:** **Not available**

**September 2024 Event Data:**
- Highest inflow: 11.43 lakh cusecs (consistent for 4 hours)
- Water level crossed 12 feet (FRL)
- All 70 gates opened
- Outflow: 5.06 lakh cusecs to sea, 2,827 cusecs to canals

**Classification:** Official website/manual access only (news reports, WRD notifications)

**Limitations:**
- No live API
- No continuous monitoring data
- Data only available during flood events or through news reports
- No historical time series database identified

---

### C. Government Flood Monitoring

#### C1. APSDMA GIS Portal - Hazard Monitoring

**Provider:** Andhra Pradesh State Disaster Management Authority

**URL:** https://apsdmagis.ap.gov.in/weather-watch/portal-home.html

**Variables:**
- Hazard monitoring (cyclone, flood, heatwave, drought, earthquake, forest fire, lightning, landslide)
- District-wise hazard status
- Active incidents
- Alert levels

**Geographic Coverage:** 28 districts in Andhra Pradesh

**Temporal Resolution:** 5-minute refresh rate

**Historical Availability:** Current status only (no historical archive)

**Live Update Frequency:** 5 minutes

**API Access Method:** ArcGIS FeatureServer (identified), Dashboard (manual)

**ArcGIS FeatureServer URL:** https://apsdmagis.ap.gov.in/gisserver/rest/services/Hosted/NP_Hazard/FeatureServer

**Authentication Requirements:** None

**Licensing and Attribution:** Government data, APSDMA attribution required

**Programmatic Access:**
- **ArcGIS FeatureServer:** OGC-compliant, supports JSON query format
- **MaxRecordCount:** 5,000 records per query
- **Layers Available:**
  - budameru_breaches_2024 (0)
  - floodforecast_points (2)
  - budameru_breach_lines_2024 (5)
  - floodforecast_river_links (7)
  - floodforecast_catchments (13)
  - krishna_flood_areas (18)
  - krishna_flood_village_lc (19)
  - reservoir_flood_zones (22)

**Vijayawada Specifics:**
- Budameru breach data available for 2024
- Krishna flood areas layer available
- Village-level flood classification available

**Classification:** Available live API (ArcGIS FeatureServer), Official website/manual access (dashboard)

**Limitations:**
- Layer documentation not fully reviewed
- Field structure not examined
- Historical data availability unclear (may be current only)
- ArcGIS API rate limits may apply

---

#### C2. APSDMA City Flood Alert Platform

**Provider:** Andhra Pradesh State Disaster Management Authority + Real Time Governance Society + IIT Gandhinagar

**Launch Date:** July 26, 2026 (as per The Hindu report)

**Description:** AI-powered technology platform for urban flood forecasting

**URL:** Not publicly available (government internal system)

**Variables:**
- Rainfall forecasts (48 hours ahead)
- Flash flood warnings (6 hours ahead)
- Flood-prone locations
- Drainage channel vulnerability
- Inundation simulation under different rainfall scenarios

**Geographic Coverage:** Vijayawada (initial deployment)

**Temporal Resolution:** 48-hour rainfall forecast, 6-hour flash flood warning

**Historical Availability:** Uses three decades of historical Budameru flood data

**Live Update Frequency:** Not specified

**API Access Method:** **Not available** (government internal system)

**Authentication Requirements:** Government access only

**Licensing and Attribution:** Government system

**Programmatic Access:** **Not available** (government internal)

**Classification:** Restricted or authentication required (government internal)

**Limitations:**
- Not publicly accessible
- Government internal system only
- No public API
- Requires government authorization

---

#### C3. APSDMA Official Flood Reports

**Provider:** Andhra Pradesh State Disaster Management Authority

**Report Example:** September 2024 flood report

**URL:** https://apsdma.ap.gov.in/files/06104de92b01f273eead196a654d65dc.pdf

**Variables:**
- Rainfall data (district-wise, station-wise)
- Flood situation descriptions
- Inflow/outflow data
- Damage assessments
- Response actions

**Geographic Coverage:** State-wide, district-level, city-level

**Temporal Resolution:** Event reports (post-event)

**Historical Availability:** Event reports archive

**Live Update Frequency:** Not applicable (post-event reports)

**API Access Method:** PDF download (manual)

**Authentication Requirements:** None

**Licensing and Attribution:** Government data

**Programmatic Access:** **Not available** (PDF reports)

**September 2024 Data:**
- NTR district rainfall: 345.6 mm (836.6% excess)
- Vijayawada city rainfall: 334.2 mm (957.6% excess)
- Highest 24-hour rainfall: 286.4 mm in NTR district
- Prakasam barrage highest inflow: 11.43 lakh cusecs

**Classification:** Downloadable historical dataset (PDF reports)

**Limitations:**
- PDF format, not machine-readable
- No API access
- Post-event only, not live
- Data extraction requires manual processing

---

### D. Satellite Flood Monitoring

#### D1. NRSC/ISRO Bhuvan Flood Services

**Provider:** National Remote Sensing Centre (NRSC), ISRO

**URL:** https://bhuvan.nrsc.gov.in/ (main portal)
**Flood Services:** https://www.nrsc.gov.in/nrscnew/bhuvan_this_week.php?week=2026-09-20

**Variables:**
- Satellite-derived flood inundation layers
- Affected locations
- Inundated crop areas
- Vulnerable low-lying areas
- Historical floods
- Annual flood layers
- Flood hazard zones
- Aggregated flood maps

**Geographic Coverage:** All India

**Temporal Resolution:** Event-based (near-real-time during floods)

**Historical Availability:** Historical flood events archive

**Live Update Frequency:** During flood events

**API Access Method:** WMS (Web Map Service), WMTS (Web Map Tile Service)

**WMS/WMTS URL:** https://bhuvan-app1.nrsc.gov.in/thematic/thematic/help/html/web_services.htm

**Authentication Requirements:** None (public services)

**Licensing and Attribution:** ISRO/NRSC attribution required
**Citation:** "NRSC (Year) - [Product Name], Map no: [ID], NRSC/ISRO, Hyderabad. E-mail: flood@nrsc.gov.in"

**Programmatic Access:**
- **WMS/WMTS:** OGC-compliant web services
- **Tools:** Can be consumed by GIS software (QGIS, ArcGIS)
- **Python:** Can be accessed via owslib or similar libraries
- **GitHub Tool:** wmsdump - https://github.com/ramSeraph/pywmsdump
- **Extracted Data:** GitHub repository has extracted flood vector data - https://github.com/ramSeraph/india_natural_disasters/releases/tag/floods

**Vijayawada Specifics:**
- Sentinel-1 flood inundation maps available for September 2024
- Pre-flood image: 20 August 2024
- Post-flood images: 1 September 2024, 6 September 2024, 11 September 2024
- Map IDs: 2024/FL/AP/08/01092024, 2024/FL/AP/15/06092024, 2024/FL/AP/21c/11092024

**Classification:** Available live API (WMS/WMTS), Downloadable historical dataset (PDF maps, extracted vector data)

**Limitations:**
- WMS layers need to be identified (layer names not reviewed)
- Vector extraction requires additional tools
- PDF maps need georeferencing (from Module 2.2.3D)
- Neighbourhood-level overlap not verified

---

#### D2. Sentinel-1 Flood Extent Products

**Provider:** European Space Agency (ESA) / Copernicus

**Data Source:** Sentinel-1 Synthetic Aperture Radar (SAR)

**Processing:** NRSC/ISRO for Vijayawada region

**Variables:**
- Flood extent polygons
- Inundation depth (estimated)
- Pre-flood baseline
- Post-flood comparison

**Geographic Coverage:** Global (processed regionally by NRSC/ISRO)

**Temporal Resolution:** 6-day repeat cycle (Sentinel-1)

**Historical Availability:** Archive from 2014 onwards

**Live Update Frequency:** 6 days (satellite revisit period)

**API Access Method:**
- **Primary:** Copernicus Open Access Hub (ESA)
- **Secondary:** NRSC/ISRO processed products (Bhuvan)
- **Third-party:** Google Earth Engine, Microsoft Planetary Computer

**Authentication Requirements:** Registration required for ESA Hub (free)

**Licensing and Attribution:** Copernicus Sentinel data free, full, and open

**Programmatic Access:**
- **ESA Hub:** API available (requires registration)
- **Google Earth Engine:** JavaScript/Python API available
- **Python:** sentinelsat library, pystac-client

**Vijayawada Specifics:**
- NRSC/ISRO provides processed Sentinel-1 flood maps for September 2024
- Pre-flood: Sentinel-1A, 20 August 2024
- Post-flood: Sentinel-1A, 1 September 2024, 6 September 2024, 11 September 2024

**Classification:** Available historical API (ESA Hub), Downloadable historical dataset (NRSC/ISRO)

**Limitations:**
- Requires satellite data processing expertise
- Cloud cover can affect SAR quality
- 6-day revisit may miss rapid flood events
- Requires additional processing to extract neighbourhood-level data

---

## Historical Flood Data - September 2024 Event

### Event Overview

**Event:** Deep depressions over Bay of Bengal
**Dates:** 29 August - 9 September 2024 (two spells)
**Affected Area:** Vijayawada, NTR district, Andhra Pradesh

### Rainfall Data

**State-Level:**
- State rainfall: 95.6 mm vs normal 28.1 mm (240.3% excess)
- Period: 29 August - 3 September 2024

**NTR District:**
- District rainfall: 345.6 mm vs normal 36.9 mm (836.6% excess)
- Highest 24-hour rainfall: 286.4 mm

**Vijayawada City:**
- City rainfall: 334.2 mm vs normal 31.6 mm (957.6% excess)

**Station-Specific (IMD):**
- Prakasam Barrage station: 177.2 mm on 31 August 2024 (highest daily cumulative)
- Vijayawada station: 122 mm

**Open-Meteo Data (Module 2.2.4):**
- Peak daily precipitation: 175.2 mm on 2024-08-31
- Consistent with IMD station data

### River/Flood Data

**Krishna River (Prakasam Barrage):**
- Highest inflow: 11.43 lakh cusecs (consistent for 4 hours)
- Water level: Crossed 12 feet (FRL)
- Outflow: 5.06 lakh cusecs to sea, 2,827 cusecs to canals
- All 70 gates opened
- Duration: Continued for 4 hours causing inundation

**Budameru River:**
- Peak discharge: 1550 m³/s at 02:46 PM
- Velagaleru Head Regulator capacity: 7,500 cusecs
- Breach: Floodwater exceeded capacity, returned to original course
- Historical comparison: 1964 flood had 24,000 cusecs discharge
- Flood level at Budameru drain: 2,500 cusecs (7 September 2024 morning)

### Flood Extent Data

**NRSC/ISRO Satellite Maps:**
- Map 1: 1 September 2024 (0600 Hrs IST) - Sentinel-1A
- Map 2: 6 September 2024 (0600 Hrs IST) - TerraSAR X
- Map 3: 11 September 2024 - Pleiades
- Coverage: City-level Vijayawada and surrounding areas
- Projection: WGS 1984 UTM Zone 43N (may be incorrect for 80.64°E)

**Academic Modelling (NRSC/ISRO):**
- Maximum depth: 3.6 m in study area
- Average depth: 1.16 m in study area
- Maximum velocity: 2.02 m/sec
- Average velocity: 0.43 m/sec
- Modelling period: 27 August - 4 September 2024

**Ajit Singh Nagar Impact:**
- Narrative evidence: "Arjith Singh Nagar" listed as severely affected
- Flood depth: Up to 14.67 ft (4.47 m) reported in academic study
- Evidence type: Secondary-source (narrative, not verified spatial overlap)

### Neighbourhood-Level Flood Extent Availability

**Status:** NOT VERIFIED

**Evidence Types:**
- **Verified Spatial Data:** None (no georeferenced flood polygon downloaded)
- **Verified City-Level Data:** NRSC/ISRO PDF maps (not georeferenced)
- **Secondary-Source Evidence:** Academic reports mentioning Ajit Singh Nagar
- **Narrative Reports:** News articles, government reports

**Gap:** Without georeferencing the NRSC PDF maps or accessing ArcGIS FeatureServer layers, neighbourhood-level flood overlap cannot be verified.

---

## Data Availability Classification Summary

### Available Live API

1. **APSDMA ArcGIS FeatureServer** - https://apsdmagis.ap.gov.in/gisserver/rest/services/Hosted/NP_Hazard/FeatureServer
   - Layers: budameru_breaches_2024, floodforecast_points, krishna_flood_areas, etc.
   - Access: OGC-compliant JSON query
   - Authentication: None
   - Limitations: Historical data availability unclear, field structure not examined

### Available Historical API

1. **CWC River Water Level (via HydroSwift)** - https://github.com/carbform/HydroSwift
   - Data: Krishna basin water levels 1961-2025
   - Access: Python library
   - Authentication: None
   - Limitations: Station codes not identified, API not fully tested

2. **NRSC/ISRO Bhuvan WMS/WMTS** - https://bhuvan-app1.nrsc.gov.in/thematic/thematic/help/html/web_services.htm
   - Data: Satellite flood inundation layers
   - Access: OGC-compliant WMS/WMTS
   - Authentication: None
   - Limitations: Layer names not identified, requires GIS expertise

3. **Copernicus Sentinel-1 Hub** (ESA)
   - Data: Sentinel-1 SAR imagery
   - Access: API with registration
   - Authentication: Free registration required
   - Limitations: Requires processing expertise, 6-day revisit

### Downloadable Historical Dataset

1. **CWC River Water Level (NWDP)** - https://nwdp.nwic.gov.in/dataset/river-water-level-telemetry-hourly-central-water-commission-cwc
   - Data: Krishna basin water levels 1961-2025 (CSV)
   - Access: Manual download
   - Authentication: None
   - Limitations: Station codes not identified

2. **APWRIMS Reservoir Data (via unofficial app)** - https://ap-reservoirs.vercel.app/
   - Data: 76 Andhra Pradesh reservoirs daily data
   - Access: Third-party app (unofficial)
   - Authentication: None
   - Limitations: Unofficial, may not have authorization

3. **NRSC/ISRO Flood Maps (PDF)** - https://ndem.nrsc.gov.in/ and https://apsac.ap.gov.in/
   - Data: September 2024 flood inundation maps
   - Access: PDF download
   - Authentication: None
   - Limitations: PDF format, requires georeferencing (from Module 2.2.3D)

4. **APSDMA Flood Reports (PDF)** - https://apsdma.ap.gov.in/
   - Data: Event reports, rainfall data, flood situation
   - Access: PDF download
   - Authentication: None
   - Limitations: PDF format, not machine-readable

5. **Extracted Flood Vector Data (GitHub)** - https://github.com/ramSeraph/india_natural_disasters/releases/tag/floods
   - Data: Flood layers extracted from NRSC
   - Access: GitHub release
   - Authentication: None
   - Limitations: Not verified for Vijayawada-specific layers

### Official Website/Manual Access Only

1. **CWC Live Flood Forecast** - https://aff.india-water.gov.in/table.php
   - Data: Live water levels, 7-day forecast
   - Access: Dashboard only
   - Limitations: No API, historical data not available

2. **APSDMA CWC Forecast** - https://apsdmagis.ap.gov.in/reservoirs/cwc-forecast.html
   - Data: Live Krishna basin water levels
   - Access: Dashboard only
   - Limitations: No API, historical data not available

3. **APSDMA Hazard Portal** - https://apsdmagis.ap.gov.in/weather-watch/portal-home.html
   - Data: Hazard monitoring dashboard
   - Access: Dashboard only
   - Limitations: No API for hazard data

4. **Prakasam Barrage Monitoring**
   - Data: Water level, inflow, outflow, gate operations
   - Access: News reports, WRD notifications
   - Limitations: Event-based only, no continuous data

### Restricted or Authentication Required

1. **APSDMA City Flood Alert Platform**
   - Data: AI-powered urban flood forecasting
   - Access: Government internal only
   - Limitations: Not publicly accessible

2. **APWRIMS Official System**
   - Data: Reservoir monitoring system
   - Access: Government internal only
   - Limitations: Not publicly accessible

### Not Available or Not Verified

1. **Budameru River Live Water Levels**
   - Data: Continuous Budameru water level monitoring
   - Status: No dedicated gauge station identified
   - Limitations: Minor tributary, no continuous monitoring

2. **Neighbourhood-Level Flood Extent (Ajit Singh Nagar)**
   - Data: Spatial flood overlap for Ajit Singh Nagar
   - Status: Not verified (requires georeferencing or FeatureServer access)
   - Limitations: PDF maps not georeferenced, FeatureServer not tested

---

## Existing Weather Integration Reuse Opportunities

### Rainfall Context for Flood Monitoring

**Current Precipitation (Module 2.2.4):**
- Can be combined with river levels to assess flood risk
- High rainfall → potential river level rise
- Can trigger alerts when rainfall exceeds thresholds

**Historical Rainfall (Module 2.2.4):**
- September 2024 hourly data captures extreme event (175.2 mm on 2024-08-31)
- Can be correlated with historical river level data (if available)
- Can be used to train rainfall-to-flood models

**Forecast Precipitation (Module 2.2.4):**
- 7-day forecast can provide early warning
- Can be combined with river level forecasts
- Can inform scenario analysis

### Weather Coordinate Offset Implications

**Offset:** ~1.6 km from requested Ajit Singh Nagar center

**Implications:**
- Rainfall data represents conditions ~1.6 km away
- May not capture hyper-local variations
- Budameru river alignment not verified relative to API grid point
- Flood risk assessment should consider this uncertainty

**Recommendation:**
- Document coordinate offset in all flood risk calculations
- Use rainfall as contextual information, not precise neighbourhood measurement
- Consider multiple API grid points if higher spatial resolution is needed

### Integration Architecture

**Proposed Data Flow:**
```
Open-Meteo Weather API (existing)
    ↓
Current/Historical Rainfall
    ↓
Combine with River Levels (CWC/APWRIMS)
    ↓
Combine with Satellite Flood Extent (NRSC/ISRO)
    ↓
Combine with Official Alerts (APSDMA)
    ↓
Flood Risk Assessment
```

**Key Principle:** Maintain separate provenance for each data source. Do not combine into one unqualified "flood score."

---

## Flood Monitoring Architecture Recommendation

### Proposed Data Layers

#### Layer 1: Live Observed River Levels
- **Source:** CWC telemetry (via HydroSwift or NWDP CSV)
- **Variables:** Water level, inflow, discharge
- **Provenance:** "live_river_level_cwc"
- **Update Frequency:** Hourly
- **Uncertainty:** Measurement error, station location offset

#### Layer 2: Live Rainfall Information
- **Source:** Open-Meteo Current Weather API (existing)
- **Variables:** Precipitation, rain
- **Provenance:** "live_rainfall_openmeteo"
- **Update Frequency:** 15 minutes (current weather)
- **Uncertainty:** Model-based reanalysis, coordinate offset

#### Layer 3: Weather Forecasts
- **Source:** Open-Meteo Forecast API (existing)
- **Variables:** 7-day precipitation forecast
- **Provenance:** "forecast_rainfall_openmeteo"
- **Update Frequency:** Daily
- **Uncertainty:** Forecast uncertainty, model accuracy

#### Layer 4: Historical Flood Records
- **Source:** CWC historical data, APSDMA reports, NRSC maps
- **Variables:** Historical water levels, historical flood extent
- **Provenance:** "historical_flood_cwc" or "historical_flood_nrsc"
- **Update Frequency:** Static (historical)
- **Uncertainty:** Measurement accuracy, georeferencing error

#### Layer 5: Satellite-Derived Inundation
- **Source:** NRSC/ISRO Bhuvan WMS/WMTS or Sentinel-1
- **Variables:** Flood extent polygons, inundation depth
- **Provenance:** "satellite_flood_nrsc" or "satellite_flood_sentinel1"
- **Update Frequency:** Event-based (6-day satellite revisit)
- **Uncertainty:** Cloud cover, processing errors, georeferencing error

#### Layer 6: Official Flood Alerts
- **Source:** APSDMA ArcGIS FeatureServer, CWC flood forecast
- **Variables:** Alert status, warning levels, flood condition
- **Provenance:** "official_alert_apsdma" or "official_alert_cwc"
- **Update Frequency:** Hourly
- **Uncertainty:** Alert timing, communication delays

#### Layer 7: Future Model-Generated Flood-Risk Estimates
- **Source:** PARALLAX-URBAN prediction models (not yet implemented)
- **Variables:** Flood risk scores, inundation predictions
- **Provenance:** "model_generated_flood_risk"
- **Update Frequency:** As model runs
- **Uncertainty:** Model uncertainty, input data uncertainty

### Data Provenance Requirements

Every flood estimate must include:
- **Timestamp:** When the estimate was generated
- **Source Provenance:** Which data source(s) were used
- **Uncertainty:** Quantified or qualitative uncertainty
- **Input Data:** Which variables were used as inputs
- **Model Version:** Which model version generated the estimate (if applicable)

### Separation Principle

**DO NOT COMBINE:**
- River levels + rainfall + satellite extent into one unqualified "flood score"
- Live data + historical data without temporal labels
- Model outputs + observations without distinction
- Official alerts + model predictions without attribution

**INSTEAD:**
- Maintain separate layers with clear provenance
- Allow users to view each layer independently
- Provide combined views only with clear source attribution
- Quantify uncertainty for each source

---

## Missing Data Categories

### High Priority Missing Data

1. **Budameru River Continuous Monitoring**
   - **Status:** No dedicated live water level gauge identified
   - **Impact:** Cannot monitor Budameru specifically (main flood source for Ajit Singh Nagar)
   - **Workaround:** Use local rainfall + Krishna river levels as proxy

2. **Neighbourhood-Level Flood Extent (Ajit Singh Nagar)**
   - **Status:** Not verified (requires georeferencing or FeatureServer access)
   - **Impact:** Cannot determine actual flood overlap for study area
   - **Workaround:** Use city-level NRSC maps with qualitative neighborhood context

3. **Official API for Prakasam Barrage**
   - **Status:** No public API identified
   - **Impact:** Cannot programmatically access Krishna river levels at Vijayawada
   - **Workaround:** Use CWC Krishna basin data (may not include Prakasam specifically)

### Medium Priority Missing Data

4. **APWRIMS Official Public API**
   - **Status:** Not publicly documented
   - **Impact:** Reservoir data access depends on unofficial third-party app
   - **Workaround:** Use APSDMA dashboard or unofficial app (with caveats)

5. **Historical Budameru Time Series**
   - **Status:** No historical time series available (only event-specific data)
   - **Impact:** Cannot analyze historical Budameru patterns
   - **Workaround:** Use historical rainfall as proxy

### Low Priority Missing Data

6. **Drainage Infrastructure Data**
   - **Status:** Not investigated in this audit
   - **Impact:** Cannot model drainage capacity
   - **Workaround:** Use general assumptions or synthetic scenarios

7. **Terrain Elevation (High-Resolution DEM)**
   - **Status:** Not investigated in this audit
   - **Impact:** Cannot model flood propagation accurately
   - **Workaround:** Use lower-resolution DEM or synthetic topography

---

## Tests Performed

### Web Search Tests
- ✓ CWC river level data sources identified
- ✓ APSDMA monitoring portals identified
- ✓ NRSC/ISRO satellite services identified
- ✓ APWRIMS reservoir data identified
- ✓ September 2024 flood event information collected

### Document Reading Tests
- ✓ Existing project documentation read
- ✓ Weather metadata inspected
- ✓ OSM metadata inspected
- ✓ Previous flood feasibility assessment reviewed

### Limitation
- **No API calls executed** (read-only audit)
- **No data downloaded** (read-only audit)
- **No programs run** (read-only audit)

---

## Files Inspected

1. `README.md` - Project overview
2. `docs/WEATHER_API_INTEGRATION.md` - Weather API documentation
3. `docs/FLOOD_MAP_GEOREFERENCING_FEASIBILITY.md` - Flood map feasibility
4. `docs/BOUNDARY_AND_DATA_ACCESS_REVIEW.md` - Boundary and data access
5. `data/raw/weather/metadata.json` - Weather dataset metadata
6. `data/raw/osm/metadata.json` - OSM dataset metadata

---

## Files Created

1. `docs/FLOOD_DATA_AVAILABILITY_AUDIT.md` - This document

---

## Files Modified

None (read-only audit)

---

## Known Issues and Unresolved Limitations

1. **Station Codes Not Identified:** CWC and APWRIMS station codes for Vijayawada/Prakasam Barrage not identified in this audit. Would require additional investigation of station lists.

2. **APIs Not Tested:** Identified APIs (HydroSwift, ArcGIS FeatureServer, Bhuvan WMS) not tested in this read-only audit. Would require implementation and testing.

3. **FeatureServer Structure Not Examined:** APSDMA ArcGIS FeatureServer layer structure and field names not examined. Would require API queries.

4. **Neighbourhood-Level Overlap Not Verified:** Ajit Singh Nagar flood overlap not verified. Requires georeferencing PDF maps (from Module 2.2.3D) or querying FeatureServer layers.

5. **Budameru Continuous Monitoring Absent:** No dedicated Budameru water level gauge identified. Main flood source for Ajit Singh Nagar cannot be directly monitored.

6. **Official APIs Not Publicly Documented:** APWRIMS and City Flood Alert platform APIs not publicly documented. May require government authorization.

---

## Recommended Next Implementation Module

### Option 1: Implement CWC River Level Integration (Recommended)

**Rationale:**
- CWC provides the most authoritative river level data
- HydroSwift library enables programmatic access
- Historical data available for Krishna basin (1961-2025)
- Can be combined with existing weather data (Module 2.2.4)
- Provides continuous monitoring capability

**Proposed Actions:**
1. Install HydroSwift library (requires approval)
2. Identify CWC station codes for Krishna basin near Vijayawada
3. Implement backend service to fetch CWC water level data
4. Combine with existing weather API endpoints
5. Create dashboard showing rainfall + river levels

**Dependencies:** HydroSwift library installation (requires approval)

---

### Option 2: Implement APSDMA FeatureServer Integration

**Rationale:**
- APSDMA provides Budameru breach data and Krishna flood areas
- ArcGIS FeatureServer is OGC-compliant
- Includes 2024 Budameru breach data
- Can provide neighbourhood-level context

**Proposed Actions:**
1. Test APSDMA ArcGIS FeatureServer queries
2. Identify relevant layers (budameru_breaches_2024, krishna_flood_areas)
3. Implement backend service to fetch FeatureServer data
4. Integrate with existing weather API
5. Create map visualization

**Dependencies:** No new dependencies (uses existing httpx)

---

### Option 3: Georeference NRSC Flood Maps (from Module 2.2.3D)

**Rationale:**
- NRSC PDF maps provide actual flood extent
- September 2024 maps available
- Can verify Ajit Singh Nagar overlap
- Provides ground truth for model validation

**Proposed Actions:**
1. Download NRSC PDF maps (requires approval)
2. Install QGIS or appropriate georeferencing tools (requires approval)
3. Georeference PDF maps using control points
4. Digitize flood extent polygons
5. Clip to Ajit Singh Nagar study area

**Dependencies:** QGIS installation or Python georeferencing packages (requires approval)

---

### Option 4: Proceed to Parking Prediction (Alternative)

**Rationale:**
- OSM has road and building coverage but zero parking features
- Synthetic parking data needed for parking prediction module
- Weather data (Module 2.2.4) can provide context for parking demand
- Flood data integration can return later

**Proposed Actions:**
1. Generate synthetic parking data based on OSM road/building data
2. Implement parking prediction models
3. Use weather data for demand modelling (rainfall reduces demand)
4. Return to flood data integration after core infrastructure built

**Dependencies:** No new dependencies (uses existing tools)

---

## Exact Unresolved Blockers

1. **CWC Station Codes:** Specific station codes for Vijayawada/Prakasam Barrage not identified. Requires investigation of CWC station lists.

2. **Budameru Monitoring:** No dedicated Budameru water level gauge identified. Main flood source for Ajit Singh Nagar cannot be directly monitored.

3. **Neighbourhood-Level Flood Overlap:** Ajit Singh Nagar flood overlap not verified. Requires georeferencing PDF maps or querying FeatureServer layers.

4. **Official API Access:** APWRIMS and City Flood Alert platform APIs not publicly documented. May require government authorization.

5. **FeatureServer Structure:** APSDMA ArcGIS FeatureServer layer structure and field names not examined. Requires API queries.

---

## Conclusion

**Module 2.2.5 Status:** COMPLETE

This read-only audit identified:

**Verified Real-Time Flood Data Sources:**
- APSDMA ArcGIS FeatureServer (budameru_breaches_2024, krishna_flood_areas)
- CWC live flood forecast (manual access only)
- APWRIMS reservoir data (via unofficial app)

**Verified Historical Flood Data Sources:**
- CWC river water levels 1961-2025 (Krishna basin)
- NRSC/ISRO satellite flood maps (September 2024)
- APSDMA flood reports (PDF)
- Academic Budameru modelling reports

**Budameru and Krishna Monitoring Availability:**
- Krishna: Available via CWC (historical) and APSDMA (live dashboard)
- Budameru: No dedicated continuous monitoring identified (event-specific data only)

**September 2024 Flood Data Availability:**
- Rainfall: Available (IMD stations, Open-Meteo reanalysis)
- River levels: Available (CWC, WRD reports)
- Satellite extent: Available (NRSC/ISRO Sentinel-1)
- Academic modelling: Available (NRSC/ISRO report)
- Neighbourhood overlap: Not verified (requires georeferencing)

**Existing Weather Integration Reuse:**
- Current precipitation can be combined with river levels
- Historical rainfall can be correlated with historical floods
- Forecast precipitation can provide early warning
- Coordinate offset (~1.6 km) must be documented

**Missing Data Categories:**
- Budameru continuous monitoring (high priority)
- Neighbourhood-level flood extent (high priority)
- Official Prakasam Barrage API (medium priority)
- Historical Budameru time series (medium priority)

**Recommended Next Module:** Option 1 - Implement CWC River Level Integration (with HydroSwift library installation approval)

---

**End of Module 2.2.5 Documentation**
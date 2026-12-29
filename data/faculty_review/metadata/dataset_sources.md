# Dataset Sources - Ajit Singh Nagar Faculty Review

## Weather Data Sources

### 1. Open-Meteo Historical Weather API
- **Provider:** Open-Meteo
- **URL:** https://archive-api.open-meteo.com/v1/archive
- **Data Source:** ERA5/ERA5-Land reanalysis (ECMWF)
- **Grid Resolution:** ~11 km
- **License:** CC BY 4.0
- **Attribution Required:** Yes
- **Attribution Text:** Data from Open-Meteo. For attribution, please cite: Open-Meteo Historical Weather API (https://open-meteo.com/)
- **Data Type:** Reanalysis (not ground measurements)
- **Coordinate:** 16.5394512°N, 80.6404977°E
- **API Snapped Coordinate:** 16.555359°N, 80.64824°E
- **Date Range:** 2022-01-01 to 2024-12-31
- **Records:** 1,096 days
- **Integration Status:** ✅ INTEGRATED

### 2. Open-Meteo Current/Forecast API
- **Provider:** Open-Meteo
- **URL:** https://api.open-meteo.com/v1/forecast
- **Data Source:** GFS/ECMWF models
- **License:** Free for non-commercial use
- **Attribution Required:** Yes
- **Data Type:** Provider forecast (not our model)
- **Update Frequency:** Every 6 hours
- **Integration Status:** ✅ INTEGRATED

## GIS Data Sources

### 1. OpenStreetMap (OSM)
- **Provider:** OpenStreetMap
- **URL:** https://download.openstreetmap.fr/extracts/asia/india/andhra_pradesh-latest.osm.pbf
- **Mirror:** https://download.openstreetmap.fr/
- **Primary Source:** https://www.openstreetmap.org/
- **License:** Open Data Commons Open Database License (ODbL 1.0)
- **License URL:** https://opendatacommons.org/licenses/odbl/1.0/
- **Attribution Required:** Yes
- **Attribution Text:** Data © OpenStreetMap contributors, ODbL 1.0. http://osm.org/copyright
- **Data Type:** Volunteered geographic information (community-mapped)
- **Download Date:** 2026-10-16
- **File Size:** 90.9 MB
- **Coverage:** Andhra Pradesh state
- **Study Area Clipping:** Ajit Singh Nagar bounding box (4.8 km²)
- **Integration Status:** ✅ INTEGRATED

## Event Data Sources

### 1. News Reports
- **Providers:**
  - The Hindu
  - Times of India
  - Deccan Chronicle
  - The Hans India
  - Hindu BusinessLine
  - NDMA Situation Reports
- **Data Type:** Qualitative event records
- **Compilation Method:** Manual extraction from news reports
- **Date Range:** 2024-2026
- **Records:** 5 events
- **Verification Status:** Most events verified with news report sources
- **Integration Status:** ✅ INTEGRATED

## Flood Data Sources

### 1. APSDMA ArcGIS FeatureServer
- **Provider:** Andhra Pradesh State Disaster Management Authority (APSDMA)
- **URL:** https://apsdmagis.ap.gov.in/gisserver/rest/services/Hosted/NP_Hazard/FeatureServer
- **Layers Downloaded:**
  - Layer 0: budameru_breaches_2024 (21 features)
  - Layer 2: floodforecast_points (198 features)
  - Layer 18: krishna_flood_areas (884 features)
  - Layer 22: reservoir_flood_zones (5,000 features, API limit)
- **License:** Government data (specific license not documented)
- **Attribution Required:** Yes
- **Attribution Text:** Andhra Pradesh State Disaster Management Authority (APSDMA)
- **Data Type:** Static historical flood layers
- **Download Date:** 2026-12-13
- **Spatial Validation:** Completed (filtered to Ajit Singh Nagar boundary)
- **Integration Status:** ✅ INTEGRATED (API + local download)

### 2. CWC National Water Data Portal (NOT DOWNLOADED)
- **Provider:** Central Water Commission (CWC)
- **URL:** https://nwdp.nwic.gov.in/dataset/river-water-level-telemetry-hourly-central-water-commission-cwc
- **Data Type:** Historical and live water level data
- **Coverage:** Krishna basin (1961-2025)
- **License:** Government data (public domain)
- **Attribution Required:** Yes
- **Attribution Text:** Central Water Commission (CWC)
- **Access Method:** Manual CSV download (no API)
- **Integration Status:** ❌ NOT INTEGRATED (not downloaded)

### 3. NRSC/ISRO Flood Maps (NOT DOWNLOADED)
- **Provider:** NRSC/ISRO
- **URL:** https://ndem.nrsc.gov.in/documents/Disaster_Document/2024/AP/
- **Data Type:** Satellite-derived flood extent maps
- **Dates:** 2024-09-01, 2024-09-06, 2024-09-11, 2024-09-12, 2024-09-13
- **Format:** PDF
- **Projection:** WGS 1984 UTM Zone 43N
- **License:** Government data (public domain)
- **Attribution Required:** Yes
- **Attribution Text:** NRSC (2024) - Flood Inundated areas in Part of Andhra Pradesh State
- **Access Method:** PDF download (not georeferenced)
- **Integration Status:** ❌ NOT INTEGRATED (PDF only, not georeferenced)

### 4. APSAC Budameru Flood Modelling Report (NOT DOWNLOADED)
- **Provider:** APSAC (Andhra Pradesh State Spatial Data Infrastructure)
- **URL:** https://apsac.ap.gov.in/wp-content/uploads/2024/09/Budameru_Flood%20Modelling_NRSC.pdf
- **Data Type:** Narrative report with modeling results
- **Content:** Budameru river flash flood hydrological and hydrodynamic modelling
- **Key Finding:** Ajit Singh Nagar mentioned as severely affected (flood depths up to 14.67 ft)
- **Format:** PDF report
- **Integration Status:** ❌ NOT INTEGRATED (narrative report, not geospatial data)

## Traffic Data Sources (NOT INTEGRATED)

### Commercial APIs (Paid Subscription Required)
- **Google Maps Platform:** https://mapsplatform.google.com/
- **Mappls (MapmyIndia):** https://about.mappls.com/traffic/
- **TomTom Traffic API:** https://www.tomtom.com/products/traffic-apis/
- **HERE Traffic API:** https://developer.here.com/products/traffic

### Government Sources (Manual Access Only)
- **NTR Police:** Internal dashboard (no public API)
- **ASTraM App:** Mobile app only (no API)

**Integration Status:** ❌ NOT INTEGRATED (no public free API)

## Parking Data Sources (NOT INTEGRATED)

### Commercial APIs (Paid Subscription Required)
- **ParkingRhino:** https://www.parkingrhino.com/
- **Parking Intelligence:** https://www.parkingintelligence.com/

### Government Sources (Manual/Mobile Access Only)
- **VMC Smart Parking (Parkinslot):** Mobile app (2018, status unknown)
- **ASTraM App:** Mobile app only (no API)

### OSM Audit Result
- **Parking Amenities Found:** 0 (zero) in Ajit Singh Nagar study area

**Integration Status:** ❌ NOT INTEGRATED (no public free API, OSM audit found zero)

## Summary Table

| Dataset | Provider | URL | License | Integration Status |
|---------|----------|-----|---------|-------------------|
| Weather (Historical) | Open-Meteo | https://archive-api.open-meteo.com/v1/archive | CC BY 4.0 | ✅ INTEGRATED |
| Weather (Current/Forecast) | Open-Meteo | https://api.open-meteo.com/v1/forecast | Free non-commercial | ✅ INTEGRATED |
| GIS (OSM) | OpenStreetMap | https://download.openstreetmap.fr/ | ODbL 1.0 | ✅ INTEGRATED |
| Events | News Reports | Multiple | Varies | ✅ INTEGRATED |
| Flood (APSDMA) | APSDMA | https://apsdmagis.ap.gov.in/ | Government | ✅ INTEGRATED |
| Flood (CWC) | CWC | https://nwdp.nwic.gov.in/ | Government | ❌ NOT INTEGRATED |
| Flood (NRSC) | NRSC/ISRO | https://ndem.nrsc.gov.in/ | Government | ❌ NOT INTEGRATED |
| Traffic | Commercial APIs | Multiple | Paid | ❌ NOT INTEGRATED |
| Parking | Commercial APIs | Multiple | Paid | ❌ NOT INTEGRATED |

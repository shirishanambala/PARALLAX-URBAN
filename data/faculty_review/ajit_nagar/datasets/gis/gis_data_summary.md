# GIS Data Summary - Ajit Singh Nagar

## Dataset Overview

This directory contains OpenStreetMap (OSM) geographical infrastructure data for Ajit Singh Nagar, Vijayawada, Andhra Pradesh, India.

## Datasets

### 1. OSM Road Network

**File:** `ajit_singh_nagar_lines.geojson`

**Format:** GeoJSON

**Original Source:** OpenStreetMap via download.openstreetmap.fr

**Source URL:** https://download.openstreetmap.fr/extracts/asia/india/andhra_pradesh-latest.osm.pbf

**Attribution:** Data © OpenStreetMap contributors, ODbL 1.0. http://osm.org/copyright

**License:** Open Data Commons Open Database License (ODbL 1.0)

**Feature Count:** 900 features

**Feature Breakdown:**
- Road segments: 856
- Railway segments: 44
- Total length: 241.69 km

**Road Classifications:**
- Residential: 782 (86.9%)
- Tertiary: 34 (3.8%)
- Primary: 24 (2.7%)
- Service: 14 (1.6%)
- Track: 2 (0.2%)

**CRS:** EPSG:4326 (WGS84)

**Geographic Coverage:** Ajit Singh Nagar (4.8 km²)

**Clipping Method:** Bounding box filter (80.6304977°E to 80.6504977°E, 16.5294512°N to 16.5494512°N)

**Data Type:** Static infrastructure (geometry and road classifications)

**IMPORTANT:** This is ROAD INFRASTRUCTURE, NOT traffic observations. It contains geometry and road classifications, but NO vehicle counts, speed, or congestion data.

### 2. OSM Building Footprints

**File:** `ajit_singh_nagar_multipolygons.geojson`

**Format:** GeoJSON

**Original Source:** OpenStreetMap via download.openstreetmap.fr

**Source URL:** https://download.openstreetmap.fr/extracts/asia/india/andhra_pradesh-latest.osm.pbf

**Attribution:** Data © OpenStreetMap contributors, ODbL 1.0. http://osm.org/copyright

**License:** Open Data Commons Open Database License (ODbL 1.0)

**Feature Count:** 9,731 building footprints

**Building Types:**
- Generic buildings: 9,362 (96.3%)
- Houses: 223 (2.3%)
- Apartments: 88 (0.9%)
- Residential: 3 (0.03%)
- Retail: 2 (0.02%)
- Schools: 2 (0.02%)
- Others: 51 (0.52%)

**CRS:** EPSG:4326 (WGS84)

**Geographic Coverage:** Ajit Singh Nagar (4.8 km²)

**Building Density:** ~2,027 buildings per km²

**Data Type:** Static infrastructure (building geometry)

### 3. OSM Points of Interest

**File:** `ajit_singh_nagar_points.geojson`

**Format:** GeoJSON

**Original Source:** OpenStreetMap via download.openstreetmap.fr

**Source URL:** https://download.openstreetmap.fr/extracts/asia/india/andhra_pradesh-latest.osm.pbf

**Attribution:** Data © OpenStreetMap contributors, ODbL 1.0. http://osm.org/copyright

**License:** Open Data Commons Open Database License (ODbL 1.0)

**Feature Count:** 116 points

**Point Types:**
- Temples
- Mosques
- Hospitals
- Clinics
- ATMs
- Restaurants
- Bakeries
- Hotels
- Water tower
- Parks
- Schools

**Parking Amenities Found:** 0 (zero)

**IMPORTANT:** OSM points contain points of interest, but ZERO parking amenities. This is infrastructure data, NOT parking location or occupancy data.

**CRS:** EPSG 4326 (WGS84)

**Geographic Coverage:** Ajit Singh Nagar (4.8 km²)

**Data Type:** Static infrastructure (POI locations)

## Data Quality

**Data Source:** Community-mapped (volunteered geographic information)

**Verification Status:** Not ground-verified by government authorities

**Data Quality:** Varies by contributor and region. The data appears well-mapped for a residential neighbourhood in India.

**Limitations:**
- Volunteered data, not government-verified
- Data quality varies by contributor
- No temporal snapshot date for the downloaded extract
- No parking amenities mapped in study area

## Usage in Project

**Backend Service:** `backend/app/services/osm_service.py`, `backend/app/services/traffic_service.py`, `backend/app/services/parking_service.py`

**API Endpoints:**
- `/api/osm/roads` (road network)
- `/api/osm/buildings` (building footprints)
- `/api/osm/points` (points of interest)
- `/api/traffic/road-network` (traffic-specific road data)

**Frontend Display:** Digital Twin map (Leaflet)

## Demonstration for Faculty Review

**Open Files:** QGIS or GeoJSON viewer

**Show:**
- Road network (900 features, 241.69 km)
- Building footprints (9,731 features)
- Points of interest (116 features)
- Geographic coverage (4.8 km²)

**Clarify:**
- Road network is infrastructure only, NOT traffic observations
- Zero parking amenities found in study area
- Data is community-mapped, not government-verified

**Map Demo:** Open frontend at http://localhost:5173 → Digital Twin tab

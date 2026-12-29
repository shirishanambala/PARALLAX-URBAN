# Flood Data Summary - Ajit Singh Nagar

## Dataset Overview

This directory contains APSDMA (Andhra Pradesh State Disaster Management Authority) flood-related data for Ajit Singh Nagar, Vijayawada, Andhra Pradesh, India.

**IMPORTANT:** These are STATIC HISTORICAL flood layers, NOT real-time flood monitoring. They provide regional context (Krishna River basin level), not neighbourhood-specific detail.

## Datasets

### 1. Krishna Flood Areas (Filtered)

**File:** `krishna_flood_areas_filtered.geojson`

**Format:** GeoJSON

**Original Source:** APSDMA ArcGIS FeatureServer

**Source URL:** https://apsdmagis.ap.gov.in/gisserver/rest/services/Hosted/NP_Hazard/FeatureServer/18

**Attribution:** Andhra Pradesh State Disaster Management Authority (APSDMA)

**License:** Government data (specific license not documented)

**Feature Count:** 3 features (filtered from 884 original)

**Original Feature Count:** 884

**Intersection Percentage:** 0.34% (3 of 884 features intersect Ajit Singh Nagar boundary)

**Geometry Type:** Polygon

**CRS:** EPSG:4326 (WGS84)

**Geographic Coverage:** Krishna River basin (districts: NTR, Guntur, Palnadu)

**Date of Download:** 2026-12-13

**Spatial Validation:** Filtered to Ajit Singh Nagar boundary (4.8 km²)

**Data Type:** Static flood extent mapping (historical)

**Limitations:**
- No flood depth or severity information in attributes
- No temporal information indicating when each flood event occurred
- Created_at timestamp is same for all features (2026-02-01), suggesting bulk upload
- Regional coverage (Krishna River basin), not neighbourhood-specific
- Small intersection percentage indicates limited neighbourhood-level coverage

### 2. Budameru Breaches 2024 (Filtered)

**File:** `budameru_breaches_2024_filtered.geojson`

**Format:** GeoJSON

**Original Source:** APSDMA ArcGIS FeatureServer

**Source URL:** https://apsdmagis.ap.gov.in/gisserver/rest/services/Hosted/NP_Hazard/FeatureServer/0

**Attribution:** Andhra Pradesh State Disaster Management Authority (APSDMA)

**License:** Government data (specific license not documented)

**Feature Count:** 1 feature (filtered from 21 original)

**Original Feature Count:** 21

**Intersection Percentage:** 4.76% (1 of 21 features intersects Ajit Singh Nagar boundary)

**Geometry Type:** Point

**CRS:** EPSG:4326 (WGS84)

**Geographic Coverage:** Budameru canal breach locations (relevant to Vijayawada)

**Date of Download:** 2026-12-13

**Spatial Validation:** Filtered to Ajit Singh Nagar boundary (4.8 km²)

**Data Type:** Static breach locations (historical)

**Limitations:**
- Static point locations only (no breach extent)
- No breach depth or severity information
- No temporal information

### 3. Reservoir Flood Zones (Filtered)

**File:** `reservoir_flood_zones_filtered.geojson`

**Format:** GeoJSON

**Original Source:** APSDMA ArcGIS FeatureServer

**Source URL:** https://apsdmagis.ap.gov.in/gisserver/rest/services/Hosted/NP_Hazard/FeatureServer/22

**Attribution:** Andhra Pradesh State Disaster Management Authority (APSDMA)

**License:** Government data (specific license not documented)

**Feature Count:** 26 features (filtered from 5,000 original, API limit)

**Original Feature Count:** 5,000 (API download limit)

**Intersection Percentage:** 0.52% (26 of 5,000 features intersect Ajit Singh Nagar boundary)

**Geometry Type:** Polygon

**CRS:** EPSG:4326 (WGS84)

**Geographic Coverage:** Regional reservoir flood inundation zones

**Date of Download:** 2026-12-13

**Spatial Validation:** Filtered to Ajit Singh Nagar boundary (4.8 km²)

**Data Type:** Static inundation zones (historical)

**Limitations:**
- Static inundation zones only (no depth or temporal data)
- Large dataset (API limit restricted download to 5,000 of 9,000 features)
- Regional coverage not neighbourhood-specific
- No temporal information

## Data Quality

**Verification Status:** Downloaded and spatially validated

**Coordinate Reference System:** EPSG:4326 (WGS84) - Verified

**Spatial Validation:** Performed using Ajit Singh Nagar bounding box (80.6304977°E to 80.6504977°E, 16.5294512°N to 16.5494512°N)

**Geometry Errors:** None detected

**Invalid Geometry Count:** 0

## Usage in Project

**Backend Service:** `backend/app/services/flood_service.py` (new methods added)

**API Endpoints (NEW):**
- `/api/flood/local/layer/{layer_name}` (get specific APSDMA layer)
- `/api/flood/local/summary` (get summary of all APSDMA layers)

**Frontend Display:** NOT YET INTEGRATED (requires frontend development)

## Demonstration for Faculty Review

**Open Files:** QGIS or GeoJSON viewer

**Show:**
- 3 Krishna flood area polygons intersecting boundary
- 1 Budameru breach point intersecting boundary
- 26 reservoir flood zone polygons intersecting boundary
- Geographic coverage (regional, not neighbourhood-specific)

**Clarify:**
- These are STATIC HISTORICAL layers, NOT real-time monitoring
- Regional coverage (Krishna River basin), not neighbourhood-specific
- Small intersection percentage (0-5%) indicates limited neighbourhood-level detail
- No flood depth or severity information
- No temporal information indicating when each flood event occurred

**Important Note:** For neighbourhood-level flood analysis, additional data sources (ground truth flood labels, river level data, or higher-resolution flood maps) would be required.

## Spatial Validation Summary

| Dataset | Original Features | Filtered Features | Intersection % |
|---------|-------------------|-------------------|----------------|
| krishna_flood_areas | 884 | 3 | 0.34% |
| budameru_breaches_2024 | 21 | 1 | 4.76% |
| reservoir_flood_zones | 5,000 (API limit) | 26 | 0.52% |

**Interpretation:** APSDMA data is regional (Krishna River basin level), not neighbourhood-specific. The limited intersection indicates that APSDMA data provides city/regional context for flood analysis, but limited neighbourhood-level detail.

# PARALLAX-URBAN: Master Project Report

**Project:** AI-Driven Counterfactual Digital Twin for Urban Decision Intelligence  
**Study Area:** Ajit Singh Nagar, Vijayawada, Andhra Pradesh, India  
**Report Date:** 2026-12-03  
**Phase Status:** Phase 6B Complete - Phase 6C Paused  

---

## Table of Contents

1. [Project Identity and Research Objective](#1-project-identity-and-research-objective)
2. [Complete Technology Stack](#2-complete-technology-stack)
3. [Complete Data Foundation](#3-complete-data-foundation)
4. [Complete Module-by-Module Documentation](#4-complete-module-by-module-documentation)
5. [Complete API Inventory](#5-complete-api-inventory)
6. [Frontend Application and User Experience](#6-frontend-application-and-user-experience)
7. [How All Modules Work Together](#7-how-all-modules-work-together)
8. [Tools and Technologies Used](#8-tools-and-technologies-used)
9. [Testing and Data Preservation](#9-testing-and-data-preservation)
10. [Current Limitations and Data Gaps](#10-current-limitations-and-data-gaps)
11. [Remaining Project Roadmap](#11-remaining-project-roadmap)

---

## 1. Project Identity and Research Objective

### Project Name
**PARALLAX-URBAN: AI-Driven Counterfactual Digital Twin for Urban Decision Intelligence**

### Study Area
**Ajit Singh Nagar, Vijayawada, Andhra Pradesh, India**

**Coordinates:**
- Latitude: 16.5394512°N
- Longitude: 80.6404977°E
- Approximate area: 4.8 km²
- Bounding box:
  - min_lon: 80.6304977
  - min_lat: 16.5294512
  - max_lon: 80.6504977
  - max_lat: 16.5494512

### Research Objective

**Central Research Question:**
> "How does one urban event affect multiple interconnected urban systems, and what would happen under alternative decisions or scenarios?"

**Core Goal:**
Develop an integrated, AI-driven urban digital twin that combines multiple interconnected urban systems:
- Weather and rainfall monitoring
- Flood monitoring and information
- Traffic and road networks
- Smart parking analysis
- Events and incidents
- Integrated GIS digital twin
- Prediction modules
- Counterfactual scenario simulation (future)
- Multi-risk analysis and decision support (future)

The system must ultimately demonstrate how an event such as heavy rainfall, flooding, a festival, road closure, or public gathering can affect roads, traffic, parking, and other urban systems. It should eventually compare alternative decisions and help urban planners understand possible outcomes.

### Module Contributions to Research Objective

| Module | Contribution to Research Objective |
|--------|-------------------------------------|
| **Weather** | Provides rainfall data that influences flood, traffic, and parking systems |
| **Flood** | Documents flood events, flood-traffic relationships, and historical patterns |
| **Traffic** | Analyzes road network and documents traffic disruptions from events |
| **Parking** | Investigates parking demand and event-related parking arrangements |
| **Events** | Documents actual and scheduled events that drive urban system changes |
| **Digital Twin GIS** | Provides spatial context for all urban systems |
| **Prediction** | Provides rainfall forecasts and concern indicators for scenario inputs |
| **Scenario Engine** (future) | Will compare baseline vs. alternative decisions |
| **Multi-Risk Analysis** (future) | Will assess combined risks across systems |

---

## 2. Complete Technology Stack

### Frontend Technologies

**Core Framework:**
- **React** 19.2.8 - UI component library
- **TypeScript** 6.0.2 - Type-safe JavaScript
- **Vite** 8.3.0 - Build tool and dev server

**Mapping and GIS:**
- **Leaflet** 1.9.4 - Open-source mapping library
- **React-Leaflet** 5.0.0 - React wrapper for Leaflet
- **OpenStreetMap** - Tile provider for base map

**Development Tools:**
- **@types/leaflet** 1.9.23 - TypeScript definitions for Leaflet
- **@types/react** 19.2.18 - TypeScript definitions for React
- **@types/react-dom** 19.2.7 - TypeScript definitions for React DOM
- **@vitejs/plugin-react** 6.1.1 - Vite plugin for React
- **oxlint** 1.81.0 - Fast JavaScript linter

**Frontend Architecture:**
- **Component-based architecture** with reusable components
- **API client pattern** with dedicated API layer
- **Custom hooks** for data fetching (useApi, useOsmData)
- **Type definitions** for API responses
- **Responsive layout** with sidebar navigation
- **Tab-based dashboards** for module organization

**File Structure:**
```
frontend/src/
├── api/           # API client and endpoints
├── components/    # Reusable UI components (Layout, Icon, MapView)
├── hooks/         # Custom React hooks
├── lib/           # Utility libraries (geo.ts)
├── pages/         # Page components (Weather, Flood, Traffic, etc.)
├── types/         # TypeScript type definitions
├── config.ts      # Application configuration
├── main.tsx       # Application entry point
└── index.css      # Global styles
```

### Backend Technologies

**Core Framework:**
- **Python** 3.13.3 - Programming language
- **FastAPI** 0.115.0+ - Web framework for API
- **Uvicorn** 0.32.0+ - ASGI server

**Data Validation:**
- **Pydantic** 2.9.0+ - Data validation and settings
- **Pydantic Settings** 2.6.0+ - Configuration management

**Database ORM (Future Use):**
- **SQLAlchemy** 2.0.35+ - Database ORM (not currently connected)
- **Alembic** 1.13.0+ - Database migrations (not currently used)

**HTTP Client:**
- **httpx** 0.27.0+ - Async HTTP client for external APIs

**Data Processing:**
- **pandas** 2.2.3+ - Data manipulation and analysis
- **numpy** 2.3.0+ - Numerical computing
- **geopandas** 1.2.0+ - Geospatial data processing
- **shapely** 2.0.6+ - Geometric operations
- **pyogrio** 0.13.0+ - Fast GeoJSON I/O
- **pyproj** 3.7.0+ - Coordinate transformations

**Backend Architecture:**
- **Service layer pattern** - Business logic in services
- **Router pattern** - API endpoints in routes
- **File-based data storage** - CSV, JSON, GeoJSON
- **Provenance tracking** - Metadata for all data sources
- **CORS middleware** - Cross-origin resource sharing
- **GZip middleware** - Response compression for large GeoJSON

**File Structure:**
```
backend/
├── app/
│   ├── api/          # API-related code (placeholder)
│   ├── core/         # Core configuration (placeholder)
│   ├── models/       # Database models (placeholder)
│   ├── routes/       # FastAPI route handlers
│   ├── schemas/      # Pydantic schemas (placeholder)
│   ├── services/     # Business logic services
│   └── utils/        # Utility functions (placeholder)
├── main.py           # Application entry point
├── requirements.txt  # Python dependencies
└── .venv/            # Virtual environment
```

### Geospatial and Data Processing Libraries

**Geopandas** 1.2.0+
- **Purpose:** Process spatial data (GeoJSON)
- **Usage:** Load and analyze OSM road, building, and point GeoJSON files
- **Modules using:** Traffic service, OSM service

**Shapely** 2.0.6+
- **Purpose:** Geometric operations (point, line, polygon manipulation)
- **Usage:** Distance calculations, geometric analysis
- **Modules using:** Traffic service (OSM length calculation)

**pyogrio** 0.13.0+
- **Purpose:** Fast GeoJSON I/O
- **Usage:** Efficient reading of large GeoJSON files
- **Modules using:** Indirectly through geopandas

**pyproj** 3.7.0+
- **Purpose:** Coordinate transformations and projections
- **Usage:** CRS handling, coordinate reference system operations
- **Modules using:** Indirectly through geopandas

**pandas** 2.2.3+
- **Purpose:** Data manipulation and analysis
- **Usage:** Load CSV files, time-series processing, prediction service
- **Modules using:** Weather service, prediction service

**numpy** 2.3.0+
- **Purpose:** Numerical computing
- **Usage:** Array operations, statistical calculations (MAE, RMSE)
- **Modules using:** Prediction service

### Mapping and GIS Technologies

**Leaflet** 1.9.4
- **Purpose:** Open-source JavaScript mapping library
- **Usage:** Display interactive map in Digital Twin module
- **Features:** Tile layers, GeoJSON rendering, zoom/pan, feature selection
- **Module using:** Digital Twin

**React-Leaflet** 5.0.0
- **Purpose:** React wrapper for Leaflet
- **Usage:** Integrate Leaflet into React components
- **Features:** MapContainer, TileLayer, GeoJSON, LayersControl
- **Module using:** Digital Twin, MapView component

**OpenStreetMap**
- **Purpose:** Open map data and tile provider
- **Usage:** Base map tiles, road network data, building footprints, points of interest
- **Modules using:** All modules (as data source), Digital Twin (as map display)

**GeoJSON**
- **Purpose:** Geospatial data interchange format
- **Usage:** Store and transmit OSM data (roads, buildings, points)
- **Coordinate System:** CRS84 (WGS84, EPSG:4326)
- **Modules using:** OSM service, Digital Twin

**Coordinate Handling:**
- **CRS84 / WGS84 (EPSG:4326)** - Latitude/longitude coordinates
- **Map Center:** 16.5394512°N, 80.6404977°E (Ajit Singh Nagar)
- **Zoom Level:** 14 (neighborhood scale)

### External Data Sources

**Implemented Integrations:**

**Open-Meteo** (Implemented)
- **Purpose:** Weather data provider
- **APIs Used:**
  - Current weather: `https://api.open-meteo.com/v1/forecast`
  - Forecast: `https://api.open-meteo.com/v1/forecast`
  - Historical: `https://archive-api.open-meteo.com/v1/archive`
- **Data Type:** ERA5/ERA5-Land reanalysis (model-based, not ground measurements)
- **Variables:** Temperature, precipitation, rain, humidity, wind speed, weather code
- **Update Frequency:** Current (real-time), Forecast (7-day), Historical (daily/historical)
- **Module using:** Weather service, prediction service

**OpenStreetMap** (Implemented)
- **Purpose:** Open map data
- **Data Used:** Road network, building footprints, points of interest
- **Data Type:** Static infrastructure (not real-time)
- **Format:** OSM PBF (raw), GeoJSON (processed)
- **Study Area:** Ajit Singh Nagar clipping from Andhra Pradesh
- **Modules using:** OSM service, Traffic service, Digital Twin

**Investigated Only (Not Integrated):**

**APSDMA (Andhra Pradesh State Disaster Management Authority)**
- **Purpose:** Flood data provider
- **Data:** Static historical flood layers (FeatureServer)
- **Status:** API endpoint identified, data not downloaded
- **Limitation:** No flood labels, no temporal component, not georeferenced
- **Module referencing:** Flood service

**CWC (Central Water Commission)**
- **Purpose:** River level data provider
- **Data:** Historical water levels (1961-2025)
- **Status:** Manual download only, no API, not downloaded
- **Limitation:** No API access, requires manual CSV download
- **Module referencing:** Flood service

**NTR Police Commissionerate**
- **Purpose:** Traffic information provider
- **Data:** Traffic updates, road closures, diversions
- **Status:** Manual dashboard only, no API
- **Limitation:** No programmatic access
- **Module referencing:** Traffic service

**ASTraM Citizen App**
- **Purpose:** Parking and traffic app
- **Data:** Live traffic, parking information
- **Status:** Mobile app only, no API
- **Limitation:** No public API access
- **Module referencing:** Parking service, Traffic service

**Commercial Providers (Investigated Only):**
- Google Maps Platform - Paid subscription required
- Mappls (MapmyIndia) - Paid subscription required
- TomTom Traffic API - Paid subscription required
- HERE Traffic API - Paid subscription required
- ParkingRhino - Paid subscription required
- Parking Intelligence API - Paid subscription required

### Database and Infrastructure

**Current Status: No Database Implemented**

**Verification:**
- **PostgreSQL:** Not installed
- **PostGIS:** Not installed
- **SQLite:** Not installed
- **Docker:** Not used
- **Database Connection:** None

**Current Data Storage Approach:**
- **File-based storage** (CSV, JSON, GeoJSON)
- **Directory structure:**
  - `data/raw/` - Original API responses and raw data
  - `data/processed/` - Cleaned and processed datasets
  - `data/synthetic/` - Placeholder for synthetic data (empty)
- **Metadata tracking:** JSON metadata files for provenance
- **Checksum inventory:** `data/DATASET_PRESERVATION_INVENTORY.json`

**Future Database Plan:**
- PostgreSQL with PostGIS for spatial data
- SQLAlchemy ORM for database access
- Alembic for migrations
- **Status:** Infrastructure planned but not implemented

---

## 3. Complete Data Foundation

### Data Directory Structure

```
data/
├── raw/
│   ├── osm/
│   │   ├── andhra_pradesh-latest.osm.pbf
│   │   └── metadata.json
│   └── weather/
│       ├── current/
│       │   ├── current_*.json (multiple API responses)
│       │   └── current_metadata_*.json
│       ├── forecast/
│       │   ├── forecast_*.json (multiple API responses)
│       │   └── forecast_metadata_*.json
│       └── metadata.json
├── processed/
│   ├── README.md
│   ├── events/
│   │   └── events.json
│   ├── osm/
│   │   ├── ajit_singh_nagar_lines.geojson
│   │   ├── ajit_singh_nagar_multipolygons.geojson
│   │   └── ajit_singh_nagar_points.geojson
│   └── weather/
│       ├── ajit_singh_nagar_precipitation_daily.csv
│       ├── historical_daily.csv
│       ├── historical_daily_metadata.json
│       ├── historical_hourly.csv
│       └── historical_hourly_metadata.json
├── synthetic/
│   └── README.md (empty)
├── DATASET_PRESERVATION_INVENTORY.json
└── [No metadata directory - metadata stored with datasets]
```

### Dataset Inventory

#### Weather Datasets

**Dataset 1: Historical Daily Rainfall**
- **File:** `data/processed/weather/ajit_singh_nagar_precipitation_daily.csv`
- **Type:** CSV
- **Source:** Open-Meteo Historical Weather API (ERA5/ERA5-Land reanalysis)
- **Date Range:** 2022-01-01 to 2024-12-31
- **Records:** 1,096 days
- **Resolution:** Daily
- **Geographic Coverage:** Single coordinate (16.5394512°N, 80.6404977°E)
- **Variables:**
  - date (YYYY-MM-DD)
  - precipitation_sum_mm (total daily precipitation)
  - rain_sum_mm (total daily rainfall)
  - precipitation_hours (hours with precipitation)
- **Coordinate System:** WGS84 (EPSG:4326)
- **Provenance:** Historical acquired (reanalysis)
- **Data Type:** Historical observed (model-based reanalysis)
- **Module Using:** Prediction service, Weather service
- **Prediction Suitability:** High (time-series forecasting possible)
- **Limitations:** Reanalysis data (~11 km grid), coordinate offset, single point

**Dataset 2: Historical Daily Weather**
- **File:** `data/processed/weather/historical_daily.csv`
- **Type:** CSV
- **Source:** Open-Meteo Historical Weather API
- **Date Range:** Recent (367 days)
- **Records:** 367 days
- **Resolution:** Daily
- **Variables:** date, precipitation_sum_mm, temperature_2m_max_c, temperature_2m_min_c, temperature_2m_mean_c
- **Provenance:** Historical acquired
- **Module Using:** Weather service
- **Limitations:** Reanalysis data, limited historical range

**Dataset 3: Historical Hourly Weather**
- **File:** `data/processed/weather/historical_hourly.csv`
- **Type:** CSV
- **Source:** Open-Meteo Historical Weather API
- **Date Range:** Limited (ends 2024-09-15)
- **Records:** Limited
- **Resolution:** Hourly
- **Variables:** datetime, precipitation_mm, rain_mm, temperature_2m_c
- **Provenance:** Historical acquired
- **Module Using:** Weather service
- **Limitations:** Reanalysis data, limited coverage

**Raw Weather API Responses:**
- **Current Weather:** `data/raw/weather/current/current_*.json` (multiple snapshots)
- **Forecast:** `data/raw/weather/forecast/forecast_*.json` (multiple snapshots)
- **Metadata:** `data/raw/weather/metadata.json`, individual metadata files
- **Provenance:** Live acquired (provider forecast)
- **Update Frequency:** API calls on demand
- **Module Using:** Weather service

#### OSM Datasets

**Dataset 4: OSM Raw Data**
- **File:** `data/raw/osm/andhra_pradesh-latest.osm.pbf`
- **Type:** OSM PBF (Protocolbuffer Binary Format)
- **Source:** OpenStreetMap
- **Geographic Coverage:** Andhra Pradesh state
- **Date:** Latest download (date in metadata)
- **Provenance:** Static acquired
- **Module Using:** Processing to generate clipped datasets

**Dataset 5: OSM Road Network**
- **File:** `data/processed/osm/ajit_singh_nagar_lines.geojson`
- **Type:** GeoJSON (FeatureCollection)
- **Source:** Clipped from Andhra Pradesh OSM PBF
- **Geographic Coverage:** Ajit Singh Nagar study area (4.8 km²)
- **Features:** 900
- **Geometry Type:** LineString
- **Coordinate System:** CRS84 (WGS84, EPSG:4326)
- **Variables:** osm_id, name (partial), highway type, railway, z_order, geometry
- **Road Segments:** 856
- **Railway Segments:** 44
- **Total Length:** ~241.69 km
- **Named Roads:** 41
- **Highway Types:** tertiary, residential, service, track, primary, secondary, etc.
- **Provenance:** Static acquired
- **Data Type:** Static infrastructure (not observed traffic)
- **Module Using:** OSM service, Traffic service, Digital Twin
- **Prediction Suitability:** Not suitable for traffic prediction (no temporal data)
- **Limitations:** Static geometry only, no traffic speed, no congestion, no volume

**Dataset 6: OSM Buildings**
- **File:** `data/processed/osm/ajit_singh_nagar_multipolygons.geojson`
- **Type:** GeoJSON (FeatureCollection)
- **Source:** Clipped from Andhra Pradesh OSM PBF
- **Geographic Coverage:** Ajit Singh Nagar study area
- **Features:** 9,731
- **Geometry Type:** Polygon/MultiPolygon
- **Coordinate System:** CRS84 (WGS84, EPSG:4326)
- **Variables:** osm_id, building type, geometry
- **Provenance:** Static acquired
- **Data Type:** Static infrastructure
- **Module Using:** OSM service, Digital Twin
- **Limitations:** Static geometry only, no building attributes

**Dataset 7: OSM Points**
- **File:** `data/processed/osm/ajit_singh_nagar_points.geojson`
- **Type:** GeoJSON (FeatureCollection)
- **Source:** Clipped from Andhra Pradesh OSM PBF
- **Geographic Coverage:** Ajit Singh Nagar study area
- **Features:** 116
- **Geometry Type:** Point
- **Coordinate System:** CRS84 (WGS84, EPSG:4326)
- **Variables:** osm_id, amenity type, geometry
- **Parking Features:** 0
- **Provenance:** Static acquired
- **Data Type:** Static infrastructure
- **Module Using:** OSM service, Digital Twin
- **Limitations:** Zero parking features in study area

#### Event Dataset

**Dataset 8: Events**
- **File:** `data/processed/events/events.json`
- **Type:** JSON
- **Source:** News reports (The Hindu, The Hans India, Deccan Chronicle, Times of India)
- **Records:** 5
- **Date Range:** 2024-2026
- **Resolution:** Event-level
- **Variables per Event:**
  - id (unique identifier)
  - event_type (festival, public_event, religious, emergency, road_closure)
  - name
  - description
  - location (coordinates: latitude, longitude)
  - start_time (ISO-8601)
  - end_time (ISO-8601)
  - expected_attendance
  - affected_roads
  - source (news publication name)
  - verification_status (verified)
  - provenance
  - event_status (active, completed, upcoming)
  - timestamp
- **Provenance:** Historical documented (news reports)
- **Data Type:** Historical documented
- **Module Using:** Event service, Digital Twin (planned layer)
- **Events:**
  1. Dasara 2026 (festival) - completed
  2. Vijayawada Utsav 2.0 (public_event) - completed
  3. Bhavani Mandala Deeksha 2026 (religious) - completed
  4. September 2024 Flood (emergency) - completed
  5. West Bypass Diversion 2026 (road_closure) - completed
- **Limitations:** All events completed, no source URLs in individual events, attendance estimates qualitative

#### Flood Datasets

**No Local Flood Data Downloaded**

**APSDMA FeatureServer (Investigated Only)**
- **Source:** https://apsdmagis.ap.gov.in/gisserver/rest/services/Hosted/NP_Hazard/FeatureServer
- **Data Type:** Static historical layers
- **Examples:**
  - budameru_breaches_2024 (21 points)
  - krishna_flood_areas (884 polygons)
  - krishna_flood_village_lc
- **Status:** API endpoint identified, data not downloaded
- **Limitations:** No temporal component, not georeferenced, no flood labels

**CWC Historical Water Levels (Investigated Only)**
- **Source:** https://aff.india-water.gov.in/table.php
- **Data Type:** Historical CSV (manual download)
- **Date Range:** 1961-2025 (Krishna basin)
- **Status:** Not downloaded, manual access only
- **Limitations:** No API, requires manual download

#### Traffic Datasets

**No Traffic Observation Data**

**Static OSM Road Network:** Available (Dataset 5)
- **Actual Traffic Observations:** None
- **Vehicle Counts:** None
- **Traffic Speed:** None
- **Congestion Data:** None
- **Historical Traffic Time Series:** None

**Documented Flood-Traffic Event (September 2024):**
- **Source:** News reports (The Hindu, Times of India, Hindu BusinessLine, NDMA)
- **Date Range:** 2024-08-31 to 2024-09-03
- **Rainfall:** 334.2 mm (Vijayawada city)
- **River Level:** 19.512 m (above danger level 19.332 m)
- **Affected Routes:**
  - National Highway 65 (Vijayawada-Hyderabad) - 30-hour closure
  - National Highway (Vijayawada-Khammam) - Suspended
  - National Highway (Eluru-Vijayawada) - Suspended
- **Provenance:** Historical documented
- **Data Type:** Historical documented (single event)
- **Limitations:** Single event only, no quantitative traffic metrics

#### Parking Datasets

**No Parking Observation Data**

**OSM Parking Audit:** Zero parking features in study area

**Event Parking Arrangements (Documented):**
- **Source:** News reports (The Hindu, The Hans India)
- **Event:** Dasara 2026
- **Data:** 40+ designated parking lots, access methods, monitoring (ANPR cameras)
- **Status:** Documented from reports, no actual capacity/occupancy data
- **Limitations:** Temporary arrangements only, no capacity numbers, no occupancy observations, no spatial geometry

### Data Quality Summary

| Dataset | Completeness | Accuracy | Temporal Coverage | Spatial Coverage | Limitations |
|---------|--------------|----------|-------------------|------------------|-------------|
| Historical Rainfall | High | Medium (reanalysis) | 3 years (2022-2024) | Single point | Reanalysis, grid resolution |
| Current Weather | High | Medium (reanalysis) | Real-time | Single point | Reanalysis, coordinate offset |
| OSM Roads | High | High (static) | Static | Study area | No traffic data |
| OSM Buildings | High | High (static) | Static | Study area | No building attributes |
| OSM Points | High | High (static) | Static | Study area | Zero parking features |
| Events | Medium | Medium (news reports) | 2024-2026 | Vijayawada city | Qualitative attendance |
| Flood Data | None | N/A | N/A | N/A | Not downloaded |
| Traffic Data | None | N/A | N/A | N/A | No observations |
| Parking Data | None | N/A | N/A | N/A | No observations |

---

*Continued in next section due to length constraints...*

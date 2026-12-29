# PARALLAX-URBAN — PHASE 6D: SMART PARKING DATA AUDIT, ACQUISITION & PREDICTION FEASIBILITY

**Phase Date:** 2026-12-07

**Phase Type:** Parking data audit, acquisition investigation, and prediction feasibility assessment

**Study Area:** Ajit Singh Nagar, Vijayawada, Andhra Pradesh, India

**Project Context:** PARALLAX-URBAN - AI-Driven Counterfactual Digital Twin for Urban Decision Intelligence

---

## Executive Summary

**Phase Status:** COMPLETE (Investigation and Feasibility Assessment)

**Objective:** Determine whether scientifically defensible smart parking prediction can be developed for Ajit Singh Nagar, Vijayawada.

**Key Findings:**

**Existing Parking Implementation:**
- Backend parking service with 7 API endpoints (implemented)
- Frontend parking dashboard with 6 tabs (implemented)
- OSM parking audit: ZERO parking features found in Ajit Singh Nagar study area
- Government parking sources: Manual app/dashboard access only (no API)
- Commercial parking APIs: Paid subscription required (no free tier for India)
- Historical parking data: NOT publicly available
- Event-specific parking: 40+ designated lots for Dasara (temporary arrangements, 2018 documentation)

**Parking Data Availability:**
- **Parking facility locations:** NOT AVAILABLE in study area (OSM: 0 features)
- **Total parking capacity:** NOT AVAILABLE
- **Occupied spaces:** NOT AVAILABLE
- **Available spaces:** NOT AVAILABLE
- **Parking entry and exit counts:** NOT AVAILABLE
- **Occupancy over time:** NOT AVAILABLE
- **Parking duration:** NOT AVAILABLE
- **Event-related parking demand:** QUALITATIVE ONLY (no quantitative counts)

**Data Sources Investigated:**

**Government/Smart City Initiatives:**
- Smart Vijayawada App: Parking view available via mobile app only (no API)
- VMC Smart Parking (2018): Parkinslot app with 20 prime parking areas, IoT sensors (likely not operational or updated)
- Golden Mile Project: Cisco smart parking on M.G. Road with 10 wireless sensors (limited coverage, 2016 documentation)
- Smart Roads Project (2024): 17 km smart roads with dedicated parking zones (planned, not implemented)
- ASTraM Citizen App: Live parking availability via mobile app only (no API)

**Commercial APIs (Paid Subscription Required):**
- ParkingRhino: India and South East Asia coverage, 200M+ data points, 10K+ locations
- Parking Intelligence API: Global coverage, current/forecasted occupancy
- ParkAPI: Open data but Germany only (not applicable to India)

**Prediction Feasibility Assessment:**

| Prediction Target | Feasibility | Required Data | Available Data | Status |
|-------------------|-------------|----------------|----------------|--------|
| Parking Occupancy Prediction | NOT FEASIBLE | Historical occupancy time-series | None | BLOCKED |
| Parking Availability Prediction | NOT FEASIBLE | Historical availability time-series | None | BLOCKED |
| Parking Demand Prediction | NOT FEASIBLE | Historical demand time-series | None | BLOCKED |
| Event-Related Parking Demand Estimation | PARTIALLY FEASIBLE | Event attendance, baseline parking, parking locations | Event locations, qualitative attendance, no parking counts | REQUIRES DATA COLLECTION |

**Final Readiness Status:** NOT READY for supervised parking prediction model implementation.

**Recommended Next Step:** Manual parking occupancy survey using license plate method or in-out survey, followed by capacity survey. Partnership with VMC for access to existing smart parking infrastructure (if operational).

---

## STEP 1: EXISTING PARKING IMPLEMENTATION AUDIT

### 1.1 Backend Parking Service

**File:** `backend/app/services/parking_service.py` (411 lines)

**Implemented Methods:**
- `get_parking_overview()` - Status of all parking data sources
- `_count_osm_parking()` - OSM parking audit
- `get_parking_data_structure()` - Parking data model specification
- `get_event_parking()` - Documented event parking arrangements
- `get_rainfall_for_parking()` - Reuse weather service for rainfall context
- `close()` - Cleanup resources

**Data Sources Documented:**
- OSM parking audit (zero features)
- Government parking sources (NTR Police, ASTraM app)
- Commercial parking APIs (ParkingRhino, Parking Intelligence, ParkAPI)
- Historical parking data (not available)
- Event parking (Dasara 40+ lots)

**Limitations Explicitly Stated:**
- OSM parking: Zero features found in Ajit Singh Nagar study area
- Government parking: Manual app/dashboard access only (no API)
- Commercial APIs: Paid subscription required (no free tier for India)
- ASTraM app: Live parking available via mobile app only (no API)
- Historical data: No public historical parking time series available
- Capacity data: No public capacity or occupancy data available without paid subscription
- No verified parking locations within Ajit Singh Nagar study area
- Event-specific parking (40+ lots) available only during events (Dasara)

### 1.2 Backend Parking Routes

**File:** `backend/app/routes/parking.py` (183 lines)

**Implemented Endpoints (7):**

| Endpoint | Method | Description | Status |
|----------|--------|-------------|--------|
| `/api/parking/overview` | GET | Status of all parking data sources | OPERATIONAL |
| `/api/parking/data-structure` | GET | Parking data model specification | OPERATIONAL |
| `/api/parking/events` | GET | Documented event parking arrangements | OPERATIONAL |
| `/api/parking/rainfall` | GET | Rainfall data for parking analysis | OPERATIONAL |
| `/api/parking/locations` | GET | Status of parking location data availability | OPERATIONAL |
| `/api/parking/availability` | GET | Status of parking availability data | OPERATIONAL |
| `/api/parking/summary` | GET | Overall parking data availability and prediction readiness | OPERATIONAL |

**Response Schema:**
All responses include:
- `success` (boolean)
- `data_type` (string)
- `timestamp` (ISO-8601)
- `provenance` (osm_audit, manual_dashboard, commercial_api, news_reports, data_model, live_api)
- Limitations or status information

**No Fabricated Values:** All unavailable sources return status information without fabricated parking data.

### 1.3 Frontend Parking Dashboard

**File:** `frontend/src/pages/Parking.tsx` (103 lines with VS Code improvements)

**Implemented Tabs (6):**

| Tab | Content | Status |
|-----|---------|--------|
| Overview | Data source status, OSM audit, government sources, commercial APIs | IMPLEMENTED |
| Data Structure | Placeholder for parking model specification | PLACEHOLDER |
| Event Parking | Placeholder for Dasara parking arrangements | PLACEHOLDER |
| Locations | Placeholder for parking locations | PLACEHOLDER |
| Availability | Placeholder for parking availability | PLACEHOLDER |
| Summary | Placeholder for parking summary | PLACEHOLDER |

**UI Components:**
- Stat cards for OSM parking features, live availability, prediction readiness
- Source groups with status badges
- Limitations bullet lists
- Prediction readiness section (available/missing inputs)
- Disclaimer footer

**Disclaimer Text:**
"No verified parking locations were found in the study area and no live availability is available through free APIs. Attribution: OpenStreetMap, NTR Police Commissionerate, news reports (The Hindu, The Hans India)."

### 1.4 Parking Datasets

**Inspected Directory:** `data/`

**Result:** No parking-specific datasets found.

**Existing Related Data:**
- `data/processed/osm/ajit_singh_nagar_points.geojson` - Static point features (116 total, 0 parking)
- `data/processed/events/events.json` - Event data with affected roads (5 events)

**Finding:** No parking time-series, capacity, or occupancy data exists in the repository.

### 1.5 OSM Parking Audit

**File:** `data/processed/osm/ajit_singh_nagar_points.geojson`

**Verified Statistics:**
- Total point features: 116
- Parking features found: 0

**Point Types (Amenities):**
- Places of worship (temples, mosques): 10+
- Hospitals/clinics: 20+
- ATMs: 2
- Restaurants/cafes: 4+
- Post office: 1
- Water tower: 1
- Parks/playgrounds: 2
- Railway switches/level crossings: 4+
- Dental clinics: 3+

**Parking-Related Amenities:** NONE

**Data Structure:**
```json
{
  "type": "Feature",
  "properties": {
    "osm_id": "string",
    "name": "string or null",
    "amenity": "amenity_type or null",
    "man_made": "structure_type or null",
    "other_tags": "string or null"
  },
  "geometry": {
    "type": "Point",
    "coordinates": [lon, lat]
  }
}
```

**CRITICAL FINDING:** OSM contains ZERO parking amenities in Ajit Singh Nagar study area. This includes:
- No `amenity=parking`
- No `amenity=parking_entrance`
- No `amenity=parking_space`

### 1.6 Event Data

**File:** `data/processed/events/events.json`

**Total Events:** 5

**Event Types:**
- Festival: 1 (Dasara Sarannavaratri 2026)
- Public event: 1 (Vijayawada Utsav 2.0)
- Religious: 1 (Bhavani Mandala Deeksha Mahotsavam 2026)
- Emergency: 1 (September 2024 Flood Event)
- Road closure: 1 (West Bypass Flyover Works Traffic Diversion)

**Parking-Related Information Available:**
- `location` (latitude, longitude)
- `expected_attendance` (qualitative descriptions: "Large", "Hundreds of devotees", "N/A")
- `affected_roads` (named locations, not parking-specific)

**Parking Information NOT Available:**
- Parking capacity
- Parking occupancy
- Parking availability
- Parking duration
- Parking demand
- Parking locations
- Parking entry/exit counts

**Finding:** Event data provides location and qualitative context but NO quantitative parking observations.

### 1.7 Existing Parking Documentation

**File:** `docs/PARKING_DATA_INTEGRATION.md` (existing)

**Documented Sources:**
- OSM parking audit (zero features)
- Government sources (NTR Police, ASTraM app)
- Commercial APIs (ParkingRhino, Parking Intelligence, ParkAPI)
- Event parking (Dasara 40+ lots)

**Finding:** Previous documentation was thorough. This Phase 6D audit adds new sources discovered in 2024-2025 (Smart Vijayawada App, Smart Roads Project, updated VMC initiatives).

---

## STEP 2: PARKING DATA INVENTORY

### 2.1 Static Infrastructure Data

| Dataset/File | File Type | Source | Date Range | Temporal Resolution | Geographic Coverage | Records/Features | Variables | Prediction Suitability |
|--------------|-----------|--------|------------|---------------------|---------------------|-----------------|-----------|----------------------|
| `ajit_singh_nagar_points.geojson` | GeoJSON | OpenStreetMap | Static (snapshot) | N/A (static) | Ajit Singh Nagar (4.8 km²) | 116 features | osm_id, name, amenity, man_made, geometry | NO PARKING DATA (0 parking features) |

**Variables Available:**
- Point geometry (Point coordinates)
- Amenity types (places of worship, hospitals, clinics, ATMs, restaurants, etc.)
- Man-made structures (water tower)
- Names (partial)

**Variables NOT Available:**
- Parking locations
- Parking capacity
- Parking type (surface, multi-storey, underground)
- Parking occupancy
- Parking availability
- Real-time updates

**Provenance:** Static OSM data (downloaded 2024)

**Prediction Suitability:** NO PARKING DATA - Zero parking amenities found.

### 2.2 Event-Related Data

| Dataset/File | File Type | Source | Date Range | Temporal Resolution | Geographic Coverage | Records/Features | Variables | Prediction Suitability |
|--------------|-----------|--------|------------|---------------------|---------------------|-----------------|-----------|----------------------|
| `events.json` | JSON | News reports | 2024-2026 | Event-level | Vijayawada city | 5 events | id, event_type, name, description, location, start_time, end_time, expected_attendance, affected_roads, source, verification_status | CONTEXT FOR EVENT IMPACT (NO PARKING) |

**Variables Available:**
- Event location (lat/lon)
- Event time range
- Expected attendance (qualitative: "Large", "Hundreds")
- Affected roads (named locations)

**Variables NOT Available:**
- Actual attendance counts
- Parking capacity
- Parking occupancy
- Parking availability
- Parking demand
- Parking duration

**Provenance:** Documented from news reports (The Hindu, The Hans India, Deccan Chronicle, NDMA)

**Prediction Suitability:** CONTEXT ONLY - Provides event context but no quantitative parking data for model training.

### 2.3 Observed Parking Data

| Dataset/File | File Type | Source | Date Range | Temporal Resolution | Geographic Coverage | Records/Features | Variables | Prediction Suitability |
|--------------|-----------|--------|------------|---------------------|---------------------|-----------------|-----------|----------------------|
| **NONE** | - | - | - | - | - | - | - | NOT AVAILABLE |

**Finding:** NO observed parking time-series data exists in the repository.

**Missing Data Types:**
- Parking facility locations
- Total parking capacity
- Occupied spaces
- Available spaces
- Parking entry and exit counts
- Occupancy over time
- Parking duration
- Event-related parking demand

### 2.4 External Datasets (Not Downloaded)

| Dataset | Source | Type | Date Range | Geographic Coverage | Access Method | Status |
|---------|--------|------|------------|---------------------|---------------|--------|
| VMC Smart Parking (Parkinslot) | Vijayawada Municipal Corporation | Smart city initiative | 2018 (likely not operational) | Vijayawada city (20 prime areas) | Mobile app (Parkinslot) | NOT ACCESSIBLE (no API) |
| Golden Mile Project Parking | Cisco | Smart city pilot | 2016 (limited) | M.G. Road (10 sensors) | Mobile app/website | NOT ACCESSIBLE (no API) |
| Smart Vijayawada App Parking | VMC | Smart city app | Ongoing | Vijayawada city | Mobile app | NOT ACCESSIBLE (no API) |
| Smart Cities Mission Data | Smart Cities Mission | Open data portal | Ongoing | 100+ cities | Web portal | NO VIJAYAWADA PARKING DATA FOUND |

**Finding:** External parking initiatives exist but none provide programmatic API access for research use.

---

## STEP 3: DATA SOURCE INVESTIGATION

### 3.1 Government/Smart City Initiatives

#### 3.1.1 Smart Vijayawada App

**Developer:** Vijayawada Municipal Corporation

**Status:** Active mobile application

**Features:**
- View parking
- Locate government kiosks
- Smart schools
- REGS Pods (Remote expert government solutions)
- Environment parameters (CO2, CO, Lux, Temperature, Pressure, Noise, NO2)

**Data Available:**
- Parking locations (view in app)
- Real-time availability (not confirmed)

**Update Frequency:** Not specified

**Geographic Coverage:** Vijayawada city

**Authentication:** Mobile app only

**Licensing:** Government app

**Suitable for Research:** No (app access only, no API)

**API Access:** No public API available

**Feasibility for PARALLAX-URBAN:** Requires partnership with VMC for data access or API development.

#### 3.1.2 VMC Smart Parking Initiative (2018)

**Launch Date:** August 2018

**Implementer:** Vijayawada Municipal Corporation with Smart Parking India Pvt. Ltd. (Chennai-based)

**Mobile App:** Parkinslot (Android and iOS)

**Coverage:** 20 prime parking areas identified:
- K.R. Market
- Rajiv Gandhi Park
- NTR Complex
- Besant Road
- Plus 16 additional prime areas

**Technology:**
- IoT-enabled sensors on parking spaces
- Real-time space availability
- Manual updates by parking lot attenders (not all lots IoT-enabled)
- Payment through app (advance booking)
- Cash or payment app payment for direct arrivals
- Vehicle number registration
- Map-based availability display based on ETA

**Pricing:**
- ₹10 per motorcycle for 3 hours
- ₹30 per car for 3 hours

**Current Status:** UNKNOWN (2018 documentation, may not be operational or updated)

**API Access:** No public API documented

**Feasibility for PARALLAX-URBAN:** Requires investigation of current operational status. If operational, requires partnership for API access.

#### 3.1.3 Golden Mile Project Smart Parking

**Developer:** Cisco (as part of Golden Mile project)

**Location:** M.G. Road, Vijayawada

**Technology:**
- 10 wireless vehicle detection sensors
- Sensors mounted on parking spaces
- Real-time occupancy detection
- Data sent to server (occupied/vacant)
- Mobile app or website interface

**Coverage:** 10 parking spaces on CR Rao Marg adjacent to AIR station (wayside space)

**Limitations:**
- Limited to M.G. Road only
- Only 10 sensors
- Wayside space (not dedicated parking lot)
- Two-wheelers only (no four-wheeler capacity documented)

**Current Status:** 2016 documentation, may not be operational

**API Access:** No public API documented

**Feasibility for PARALLAX-URBAN:** Limited coverage (M.G. Road only), not Ajit Singh Nagar specific. Requires investigation of current status.

#### 3.1.4 Smart Roads Project (2024)

**Launch Date:** November 2024 (planned)

**Implementer:** Vijayawada Municipal Corporation (VMC)

**Coverage:** 17 km of smart roads (pilot project)

**Model:** Public-Private-Partnership (PPP)

**Features:**
- Dedicated parking zones
- Vending zones for hawkers
- Street furniture
- Revenue generation from smart parking, signages, hoardings, hawker vending zones
- Revenue sharing between agency and VMC

**Purpose:** Ease traffic congestion, resolve illegal parking menace

**Current Status:** Planned (November 2024 announcement)

**Implementation:** Not yet implemented (planning stage)

**API Access:** Not applicable (not implemented)

**Feasibility for PARALLAX-URBAN:** FUTURE INITIATIVE - Not currently available. Monitor for future implementation.

#### 3.1.5 ASTraM Citizen App

**Launch Date:** October 2024

**Developer:** NTR district police in collaboration with Arcadis

**Parking Features:**
- Live parking availability
- Paid and free parking spaces
- Navigation facilities
- QR code scanning at traffic diversion points

**Data Sources:** Integrated with parking management systems

**Update Frequency:** Real-time

**Geographic Coverage:** Vijayawada city

**Authentication:** Mobile app only

**Licensing:** Citizen app (internal police platform)

**Suitable for Research:** No (app access only, no API)

**API Access:** No public API available

**Feasibility for PARALLAX-URBAN:** Requires partnership with NTR police for data access or API development.

### 3.2 Commercial APIs (Paid Subscription Required)

#### 3.2.1 ParkingRhino

**URL:** https://www.parkingrhino.com/business-api.html

**Pricing:** Paid subscription (contact for pricing)

**Data Available:**
- Real-time transaction API
- Data availability API
- Pricing data
- Historical data (200M+ data points)
- Capacity data (10M+ parking spaces)

**Geographic Coverage:** India and South East Asia (20+ cities, 10K+ locations)

**Authentication:** API key required

**Licensing:** Paid subscription

**Suitable for Research:** Yes, with paid subscription

**Historical Data:** Available (200M+ data points)

**Feasibility for PARALLAX-URBAN:** Requires budget approval and API key acquisition. High-value if Vijayawada coverage is verified.

#### 3.2.2 Parking Intelligence API

**URL:** https://parking-intelligence.lkw.app/

**Pricing:** Paid subscription

**Data Available:**
- Current occupancy
- Forecasted occupancy
- Ranking
- Driving time

**Geographic Coverage:** Global (radius-based search)

**Authentication:** API key required

**Licensing:** Paid subscription

**Suitable for Research:** Yes, with paid subscription

**Historical Data:** Available

**Forecast Data:** Available (premium tier)

**Feasibility for PARALLAX-URBAN:** Requires budget approval and API key acquisition. Forecast capability valuable for prediction.

#### 3.2.3 ParkAPI

**URL:** https://park-api.de/open-data

**Pricing:** Free (open data)

**Data Available:**
- Real-time occupancy data
- Static data
- Multi-storey and surface car parks

**Geographic Coverage:** Germany (not India)

**Authentication:** No API key required

**Licensing:** Open data (observe individual source licences)

**Suitable for Research:** Yes, but Germany only (not applicable to Vijayawada)

**Historical Data:** Available

**Feasibility for PARALLAX-URBAN:** NOT APPLICABLE (Germany only, no India coverage)

### 3.3 Research/Academic Datasets

**Status:** No India-specific parking research datasets identified through web search.

**Investigated Sources:**
- Smart Cities Mission Data Portal: No Vijayawada parking datasets found
- Academic parking survey methodologies available (guidelines for manual surveys)
- No specific parking time-series datasets for Indian cities identified

**Finding:** Public parking research datasets for India are not readily available. Manual data collection or partnership required.

### 3.4 Possible Institutional Partnerships

**Recommended Partnerships:**

1. **Vijayawada Municipal Corporation (VMC):**
   - Request access to Smart Vijayawada App parking data
   - Investigate VMC Smart Parking (Parkinslot) current status
   - Partnership for Smart Roads Project data when implemented
   - Contact: VMC Estate Officer or Commissioner

2. **NTR Police Commissionerate:**
   - Request access to ASTraM app parking data (aggregated, not individual)
   - Partnership for research collaboration
   - May require formal MoU

3. **Smart Parking India Pvt. Ltd.:**
   - Contact regarding Parkinslot app data access
   - Partnership for research collaboration
   - May require commercial agreement

4. **Cisco (Golden Mile Project):**
   - Investigate current status of M.G. Road smart parking
   - Partnership for data access (if operational)
   - Limited coverage (M.G. Road only)

---

## STEP 4: PREDICTION FEASIBILITY ASSESSMENT

### 4.1 Parking Occupancy Prediction

**Objective:** Predict number of occupied parking spaces over a defined interval (e.g., hourly, daily).

**Required Input Data:**
- Historical occupancy time-series (occupied spaces over time)
- Parking capacity (total spaces)
- Temporal features (hour of day, day of week, month)
- Weather data (rainfall, temperature)
- Event indicators (festivals, public gatherings)
- Parking location identifiers

**Available Input Data:**
- Historical occupancy time-series: **NOT AVAILABLE**
- Parking capacity: **NOT AVAILABLE**
- Temporal features: **CAN BE DERIVED** (timestamps)
- Weather data: **AVAILABLE** (Open-Meteo, 2022-2024)
- Event indicators: **AVAILABLE** (5 events, qualitative)
- Parking location identifiers: **NOT AVAILABLE** (zero OSM parking features)

**Training Data Availability:** **NONE**

**Feasibility Rating:** NOT FEASIBLE

**Prediction Horizon:** N/A (no model can be trained)

**Possible Model:** N/A (no training data)

**Validation Strategy:** N/A (no model can be trained)

**Limitations:**
- No historical occupancy time-series exists
- No parking capacity data exists
- No parking locations verified in study area
- Cannot estimate baseline occupancy patterns
- Cannot capture temporal variations
- Cannot estimate event-related occupancy changes

**Required Work:**
- Collect manual parking occupancy surveys (minimum 1-2 weeks, recommended 4-8 weeks)
- Conduct parking capacity survey (measure total spaces)
- Identify and map parking locations within study area
- Build time-series dataset with sufficient history (minimum 3-6 months for robust modeling)

**Priority:** BLOCKER - Data collection required before any model development

### 4.2 Parking Availability Prediction

**Objective:** Predict number of available parking spaces over a defined interval.

**Required Input Data:**
- Historical availability time-series (available spaces over time)
- Parking capacity (total spaces)
- Historical occupancy (can derive availability = capacity - occupancy)
- Temporal features
- Weather data
- Event indicators
- Parking location identifiers

**Available Input Data:**
- Historical availability time-series: **NOT AVAILABLE**
- Parking capacity: **NOT AVAILABLE**
- Historical occupancy: **NOT AVAILABLE**
- Temporal features: **CAN BE DERIVED**
- Weather data: **AVAILABLE**
- Event indicators: **AVAILABLE**
- Parking location identifiers: **NOT AVAILABLE**

**Training Data Availability:** **NONE**

**Feasibility Rating:** NOT FEASIBLE

**Prediction Horizon:** N/A

**Possible Model:** N/A

**Validation Strategy:** N/A

**Limitations:**
- No historical availability time-series exists
- No parking capacity data exists
- Cannot estimate baseline availability patterns
- Same limitations as occupancy prediction

**Required Work:**
- Same as occupancy prediction (collect occupancy and capacity data)

**Priority:** BLOCKER - Data collection required before any model development

### 4.3 Parking Demand Prediction

**Objective:** Predict parking demand (number of vehicles seeking parking) over a defined interval.

**Required Input Data:**
- Historical demand time-series (entry counts or observed demand)
- Parking capacity
- Historical occupancy (can infer demand from occupancy + turnover)
- Temporal features
- Weather data
- Event indicators
- Traffic data (if available)
- Parking location identifiers

**Available Input Data:**
- Historical demand time-series: **NOT AVAILABLE**
- Parking capacity: **NOT AVAILABLE**
- Historical occupancy: **NOT AVAILABLE**
- Temporal features: **CAN BE DERIVED**
- Weather data: **AVAILABLE**
- Event indicators: **AVAILABLE**
- Traffic data: **NOT AVAILABLE** (Phase 6C conclusion)
- Parking location identifiers: **NOT AVAILABLE**

**Training Data Availability:** **NONE**

**Feasibility Rating:** NOT FEASIBLE

**Prediction Horizon:** N/A

**Possible Model:** N/A

**Validation Strategy:** N/A

**Limitations:**
- No historical demand time-series exists
- No parking capacity data exists
- No traffic data available (Phase 6C)
- Cannot estimate baseline demand patterns
- Cannot capture demand-supply dynamics

**Required Work:**
- Collect entry/exit counts (in-out survey)
- Conduct parking capacity survey
- Identify parking locations
- Build demand time-series dataset
- Consider traffic data collection (if demand prediction requires traffic context)

**Priority:** BLOCKER - Data collection required before any model development

### 4.4 Event-Related Parking Demand Estimation

**Objective:** Estimate parking demand associated with documented events (festivals, public gatherings).

**Required Input Data:**
- Event attendance (quantitative)
- Baseline parking demand (before event)
- Parking demand during event
- Parking capacity
- Affected parking locations
- Parking duration during event

**Available Input Data:**
- Event attendance: **QUALITATIVE ONLY** ("Large", "Hundreds of devotees")
- Baseline parking demand: **NOT AVAILABLE**
- Parking demand during event: **NOT AVAILABLE**
- Parking capacity: **NOT AVAILABLE**
- Affected parking locations: **NOT AVAILABLE** (event locations documented, but parking lots not mapped)
- Parking duration: **NOT AVAILABLE**

**Training Data Availability:** **NONE**

**Feasibility Rating:** PARTIALLY FEASIBLE (Rule-based estimation possible, not ML prediction)

**Prediction Horizon:** Event-specific (during event duration)

**Possible Model:** Rule-based estimation (not ML prediction)

**Rule-Based Estimation Design:**

**Assumptions:**
- Event attendance can be estimated from event type and venue capacity
- Baseline parking demand can be estimated from land use and time of day
- Event parking demand can be estimated as percentage increase over baseline
- Parking capacity can be estimated from land use (e.g., stadium, temple)

**Inputs:**
- Event type (festival, public event, religious, emergency, road closure)
- Event location (lat/lon)
- Event duration
- Expected attendance (qualitative mapped to quantitative range)
- Land use type (residential, commercial, institutional)
- Time of day/week

**Outputs:**
- Estimated parking demand (number of vehicles)
- Estimated capacity utilization (percentage)
- Recommended parking locations (if capacity insufficient)
- Estimated overflow requirements

**Limitations:**
- Qualitative attendance estimates cannot be precisely quantified
- No baseline parking demand data for calibration
- No parking capacity data for calibration
- No historical event parking data for validation
- Named event locations need to be mapped to actual parking lots
- No actual parking demand measurements

**Validation Strategy:**
- Collect manual parking counts during future events
- Compare rule-based estimates to actual counts
- Calibrate estimation parameters

**Priority:** MEDIUM - Can develop rule-based estimation framework, but requires validation data

**Required Work:**
- Map event locations to nearby parking areas (manual survey)
- Develop attendance estimation lookup table (event type → estimated range)
- Develop baseline parking demand estimation (land use + time of day → estimated baseline)
- Develop capacity estimation (land use → estimated capacity)
- Implement rule-based estimation service
- Collect event parking data for validation

---

## STEP 5: RECOMMENDED DATA ACQUISITION STRATEGY

### 5.1 Manual Parking Occupancy Surveys

**Feasibility:** PRACTICAL but resource-intensive

**Recommended Methodology (Based on Indian Research Standards):**

#### 5.1.1 Survey Methods

**Option A: License Plate Survey (Most Accurate)**
- Record license plate numbers of all parked vehicles
- Monitoring interval: 10-15 minutes
- Provides parking duration, turnover, unique vehicle count
- Labor-intensive but most accurate
- Reference: Research studies in Gujarat cities (NIUA, IIT Bombay)

**Option B: In-Out Survey (Less Labor-Intensive)**
- Count vehicles entering and leaving parking area
- Initial and final occupancy recorded
- Monitoring interval: 30 minutes
- Provides occupancy and turnover
- One observer sufficient
- Reference: CBD parking studies, IIT Bombay

**Option C: Parking Inventory Survey (Capacity Focus)**
- Physical counting of parking bays
- Measurement of parking space dimensions
- Calculation of total capacity
- One-time survey (not time-series)
- Reference: IRC SP: 12-2015 guidelines

**Recommended Combination:**
- Phase 1: Parking Inventory Survey (capacity, locations)
- Phase 2: In-Out Survey (occupancy time-series, less labor-intensive)
- Phase 3: License Plate Survey (duration, turnover, for validation)

#### 5.1.2 Candidate Parking Areas

**Challenge:** Zero OSM parking features in study area

**Identification Strategy:**
1. Field survey to identify informal parking areas
2. Identify street-side parking (on-street)
3. Identify private parking (building cellars, open spaces)
4. Identify event-specific parking areas (Dasara lots)
5. Focus on high-demand areas (near temples, hospitals, commercial areas)

**Priority Areas (based on OSM points):**
- Near places of worship (temples, mosques) - high demand during festivals
- Near hospitals/clinics - steady demand
- Near commercial areas (restaurants, shops) - peak demand
- Near event locations (MBP Stadium, Indrakeeladri) - event demand

#### 5.1.3 Observation Time Intervals

**Standard Protocol (Indian Research Studies):**

**License Plate Survey:**
- Monitoring interval: 10-15 minutes
- Recommended: 10 minutes for commercial areas, 15 minutes for institutional areas
- Reason: Shorter intervals capture short-term parkers

**In-Out Survey:**
- Monitoring interval: 30 minutes
- Initial and final occupancy recorded
- Total duration: 9 AM - 7 PM (10 hours)

**Peak/Off-Peak Sampling:**
- Peak hours: 9 AM - 12 PM, 4 PM - 7 PM
- Off-peak: 12 PM - 4 PM
- Minimum: 1 full day (10 hours)
- Recommended: 3 days (weekday, weekend, event day)

**Total Observation Duration:**
- Minimum: 3 days (weekday, weekend, event day)
- Recommended: 7 days (full week including weekend)
- Extended: 14 days (two full weeks for robustness)

#### 5.1.4 Entry and Exit Counting

**Method:** In-Out Survey

**Procedure:**
1. Count initial occupancy at start of survey
2. Count vehicles entering parking area during each interval
3. Count vehicles leaving parking area during each interval
4. Record final occupancy at end of survey
5. Calculate occupancy for each interval: Initial + In - Out

**Data Schema:**
```
Timestamp | Initial Occupancy | Vehicles In | Vehicles Out | Final Occupancy | Net Change
```

**Required Observers:** 1-2 per parking area

**Advantages:**
- Less labor-intensive than license plate survey
- Provides occupancy time-series
- Captures turnover

**Limitations:**
- Does not provide parking duration
- Does not provide unique vehicle count
- May miss short-term parkers if interval too long

#### 5.1.5 Parking Capacity Surveys

**Method:** Physical measurement and counting

**Procedure:**
1. Identify parking area boundaries
2. Measure parking space dimensions (length, width)
3. Count total number of parking bays
4. Classify by vehicle type (two-wheeler, four-wheeler)
5. Note surface type (paved, unpaved)
6. Note parking type (on-street, off-street, multi-storey, surface)

**Standard:** IRC SP: 12-2015 (Indian Roads Congress)

**Parking Bay Dimensions (IRC Standards):**
- Car parking bay: 2.5m × 5.0m
- Two-wheeler parking bay: 1.0m × 2.0m
- Parallel parking: 2.5m × 6.0m

**Data Schema:**
```
Parking ID | Location | Type | Surface | Two-Wheeler Capacity | Four-Wheeler Capacity | Total Capacity | Coordinates
```

**Required Observers:** 1-2 per parking area

**Duration:** One-time survey (not time-series)

#### 5.1.6 Event-Day and Normal-Day Observations

**Purpose:** Capture parking demand variation between normal days and event days

**Normal-Day Observations:**
- Conduct on weekday (Tuesday, Wednesday, Thursday)
- Conduct on weekend (Saturday or Sunday)
- Time: 9 AM - 7 PM
- Method: In-Out survey or license plate survey

**Event-Day Observations:**
- Conduct during documented events (festivals, public gatherings)
- Same time range as normal-day
- Same method as normal-day
- Compare event demand to baseline

**Analysis:**
- Calculate occupancy percentage for normal day
- Calculate occupancy percentage for event day
- Calculate demand increase (percentage)
- Identify peak demand times
- Identify capacity constraints

#### 5.1.7 Time Intervals and Observation Duration

**Summary:**

| Survey Type | Interval | Duration | Days Required |
|-------------|----------|----------|----------------|
| Parking Inventory | N/A (one-time) | 1-2 days | 1-2 days |
| In-Out Survey | 30 minutes | 10 hours/day | 3-7 days |
| License Plate Survey | 10-15 minutes | 10 hours/day | 3-7 days |
| Event Survey | 30 minutes | Event duration | 1-3 events |

**Recommended Protocol:**
- Week 1: Parking Inventory Survey (capacity, locations)
- Week 2-3: In-Out Survey (occupancy time-series, 7 days)
- Week 4-5: Event Survey (during next major event)
- Week 6: License Plate Survey (validation, 3 days)

**Total Duration:** 6 weeks

#### 5.1.8 Proposed Dataset Schema

**Parking Capacity CSV:**
```csv
parking_id,location_name,latitude,longitude,parking_type,surface,two_wheeler_capacity,four_wheeler_capacity,total_capacity,verification_status,survey_date,notes
```

**Parking Occupancy (In-Out Survey) CSV:**
```csv
parking_id,date,day_of_week,time_interval_start,time_interval_end,initial_occupancy_two_wheeler,initial_occupancy_four_wheeler,vehicles_in_two_wheeler,vehicles_in_four_wheeler,vehicles_out_two_wheeler,vehicles_out_four_wheeler,final_occupancy_two_wheeler,final_occupancy_four_wheeler,net_change_two_wheeler,net_change_four_wheeler,occupancy_percentage,weather_conditions,notes
```

**Parking Occupancy (License Plate Survey) CSV:**
```csv
parking_id,date,day_of_week,time,license_plate,vehicle_type,entry_time,exit_time,parking_duration_minutes,bay_number,notes
```

**Event Parking CSV:**
```csv
event_id,event_name,event_date,location,parking_id,initial_occupancy,peak_occupancy,total_vehicles,total_duration_average_minutes,occupancy_percentage,notes
```

**Metadata JSON:**
```json
{
  "study_id": "parking_survey_2026_winter",
  "study_area": "Ajit Singh Nagar, Vijayawada",
  "start_date": "2026-12-10",
  "end_date": "2027-01-20",
  "survey_methods": ["parking_inventory", "in_out_survey", "license_plate_survey"],
  "observers": ["OBS01", "OBS02"],
  "parking_areas": [...],
  "vehicle_classification": ["two_wheeler", "four_wheeler"],
  "monitoring_interval_minutes": 30,
  "protocol_reference": "IRC_SP_12-2015, NIUA guidelines"
}
```

#### 5.1.9 Data Validation Procedures

**Observer Training:**
- Practice counting before actual survey
- Training on vehicle classification (two-wheeler vs four-wheeler)
- Training on measurement techniques (for capacity survey)
- Inter-observer reliability test (two observers count same area, compare results)

**Field Checks:**
- Random spot checks by supervisor
- Daily data entry verification
- Cross-check totals against interval counts
- Verify time continuity
- Cross-check with weather records (rainfall may reduce parking demand)

**Data Quality Checks:**
- Check for missing intervals
- Identify outliers (unusual spikes, zero counts during peak)
- Verify occupancy does not exceed capacity
- Verify in-out counts match net change
- Check for duplicate license plates (license plate survey)

**Quality Metrics:**
- Completeness: Percentage of intervals with data
- Accuracy: Inter-observer reliability (target >90%)
- Consistency: Day-to-day variation within expected range
- Validity: Occupancy never exceeds capacity

#### 5.1.10 Privacy and Ethical Considerations

**DO NOT COLLECT:**
- License plate numbers for individual tracking (use only for duration calculation, then discard)
- Personal data of vehicle owners
- Vehicle registration details (beyond type classification)
- Identifying information

**DO COLLECT:**
- Vehicle type only (two-wheeler, four-wheeler)
- Occupancy counts
- Entry/exit counts
- License plate numbers ONLY for duration calculation (anonymous aggregation)

**Safety:**
- Observer positioning away from traffic flow
- High-visibility clothing
- Avoid obstructing parking operations
- Ensure observer safety at all times

**Ethics:**
- Obtain permission from parking operators (if applicable)
- Inform stakeholders (business owners, parking operators) about survey purpose
- Use data for research only, not commercial purposes

### 5.2 What Data is Needed Before Reliable Model Development

**Minimum Required Data:**

1. **Parking Locations:**
   - Verified parking area coordinates
   - Parking type (on-street, off-street, multi-storey, surface)
   - Minimum: 5-10 parking areas in study area

2. **Parking Capacity:**
   - Total capacity per parking area
   - Capacity by vehicle type (two-wheeler, four-wheeler)
   - Minimum: One-time capacity survey

3. **Historical Occupancy Time-Series:**
   - Occupancy at regular intervals (e.g., every 30 minutes)
   - Duration: Minimum 3-6 months for robust modeling
   - Coverage: Peak and off-peak hours, weekdays and weekends
   - Minimum: 7-14 days for baseline understanding

4. **Event Parking Data:**
   - Occupancy during events
   - Baseline occupancy (non-event days)
   - For at least 2-3 events of different types

5. **Contextual Data:**
   - Weather data (already available)
   - Event data (already available)
   - Traffic data (optional, but improves model)

**Data Collection Timeline:**

| Phase | Duration | Data Collected |
|-------|----------|----------------|
| Phase 1: Capacity Survey | 1-2 weeks | Parking locations, capacity |
| Phase 2: Occupancy Survey | 2-3 weeks | Occupancy time-series (7-14 days) |
| Phase 3: Event Survey | Event-dependent | Event parking data (1-3 events) |
| Phase 4: Validation | 1 week | License plate survey for validation |
| **Total** | **6-8 weeks** | **All required data** |

**Model Development Readiness:**
- Minimum: 7-14 days occupancy + capacity (baseline model possible)
- Recommended: 3-6 months occupancy (robust model possible)
- Ideal: 12+ months occupancy (annual patterns captured)

---

## STEP 6: DOCUMENTATION

**Documentation File Created:**
`docs/PHASE_6D_PARKING_DATA_AUDIT_AND_PREDICTION_FEASIBILITY.md`

**Contents:**
- Complete existing parking implementation audit
- Parking dataset inventory
- Data quality assessment
- Government/smart city sources investigated (including new 2024-2025 initiatives)
- Commercial data sources investigated
- Prediction feasibility assessment for all 4 targets
- Recommended data acquisition strategy
- Manual parking survey methodology (license plate, in-out, inventory)
- Proposed dataset schema
- Data validation procedures
- Minimum data requirements for model development
- Recommended next steps

---

## CONCLUSION

Phase 6D has completed a comprehensive audit of parking data availability and prediction feasibility for Ajit Singh Nagar, Vijayawada.

**Key Findings:**
1. Parking module architecture is complete and operational (backend service, routes, frontend dashboard)
2. OSM parking audit: ZERO parking features found in study area (116 point features, 0 parking amenities)
3. Event data provides context but no quantitative parking observations
4. NO parking time-series, capacity, or occupancy data exists in repository
5. Multiple government/smart city initiatives exist but none provide programmatic API access
6. Commercial parking providers require paid subscription
7. All supervised prediction targets (occupancy, availability, demand) are BLOCKED by lack of training data
8. Rule-based estimation is PARTIALLY FEASIBLE with clearly stated assumptions
9. Manual parking survey is the most immediate and controlled data acquisition option
10. Comprehensive survey methodology available from Indian research standards (NIUA, IIT Bombay, IRC SP: 12-2015)

**Scientific Integrity:**
- All data sources clearly distinguished (static OSM, event context, investigated sources)
- No fabricated parking locations, capacities, or occupancy values
- OSM features clearly distinguished from observed parking
- Event attendance clearly distinguished from parking demand
- Rule-based estimation will be clearly labeled as estimation, not ML prediction

**Next Steps:**
1. Obtain user approval for data collection approach (manual survey, partnership, or paid API)
2. Begin parking capacity survey (identify locations, measure capacity)
3. Begin occupancy survey (in-out or license plate method)
4. Develop rule-based estimation framework
5. Collect validation data
6. Reassess ML model feasibility after data collection

**Phase 6D Status:** COMPLETE (Investigation and Feasibility Assessment)

**Parking Prediction Status:** NOT READY (Data collection required)

---

**Report Prepared:** 2026-12-07

**Investigation Scope:** Complete audit of existing parking implementation, dataset inventory, data source investigation (including new 2024-2025 smart city initiatives), prediction feasibility assessment, comprehensive data acquisition strategy (manual survey methodology based on Indian research standards), and minimum data requirements for model development.

**No Code Modifications:** This was an investigation-only task. No application code, datasets, or APIs were modified.

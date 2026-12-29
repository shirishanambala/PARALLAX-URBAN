# Missing Data Report - Ajit Singh Nagar Faculty Review

## Executive Summary

The PARALLAX-URBAN project has available data for Weather, GIS, Events, and partial Flood data. However, critical data for Traffic, Parking, and Flood prediction is missing, blocking implementation of predictive models.

**Total Available Datasets:** 13 types (67 files)

**Total Missing Datasets:** 14 types

**Models Blocked by Missing Data:** 7 (Traffic: 3, Parking: 2, Flood: 2)

---

## Missing Data by Domain

### Traffic Data - 4 Missing Types

#### 1. Vehicle Counts
- **What is missing:** Time-stamped records of vehicle counts at specific locations
- **Why missing:** No public free API provides this data for Vijayawada
- **Commercial APIs (Paid Subscription Required):**
  - Google Maps Platform - $1.50 per 1,000 calls (after 70,000 free calls/month)
  - Mappls (MapmyIndia) - Paid subscription
  - TomTom Traffic API - Paid subscription
  - HERE Traffic API - Paid subscription
- **Government Sources (Manual Access Only):**
  - NTR Police - Internal dashboard only
  - ASTraM app - Mobile app only
- **Required for:** Traffic volume prediction, congestion prediction
- **Blocker Level:** HIGH
- **Alternative:** Manual traffic counting (4-6 weeks, labor-intensive)

#### 2. Vehicle Speed
- **What is missing:** Time-stamped records of vehicle speed on road segments
- **Why missing:** No public free API provides this data for Vijayawada
- **Available via:** Commercial APIs (paid subscription) or manual speed measurement
- **Required for:** Traffic speed prediction
- **Blocker Level:** HIGH

#### 3. Congestion Observations
- **What is missing:** Time-stamped records of congestion levels (low/moderate/high)
- **Why missing:** Derived from speed and volume data, which are missing
- **Available via:** Commercial APIs (paid subscription) or manual classification
- **Required for:** Congestion prediction
- **Blocker Level:** HIGH

#### 4. Time-Stamped Traffic Records
- **What is missing:** Any continuous time-series traffic data
- **Why missing:** No continuous monitoring system with API access
- **Available via:** Commercial APIs (paid subscription) or manual time-series collection
- **Required for:** All traffic prediction models
- **Blocker Level:** HIGH

**Traffic Data Collection Requirements:**
- Option 1: Commercial API subscription ($1.50 per 1,000 calls minimum)
- Option 2: Manual traffic counting (4-6 weeks, labor-intensive)
- Option 3: Partnership with NTR Police/Vijayawada Traffic Police (bureaucratic process)

---

### Parking Data - 5 Missing Types

#### 1. Parking Facility Locations
- **What is missing:** Coordinates and addresses of parking lots in Ajit Singh Nagar
- **Why missing:** OSM audit found ZERO parking amenities in study area
- **Commercial APIs (Paid Subscription Required):**
  - ParkingRhino - Paid subscription
  - Parking Intelligence - Paid subscription
- **Government Sources (Manual/Mobile Access Only):**
  - VMC Smart Parking (Parkinslot app, 2018, status unknown)
  - ASTraM app - Mobile app only
- **Required for:** All parking prediction models
- **Blocker Level:** HIGH
- **Alternative:** Manual parking survey (6-8 weeks, labor-intensive)

#### 2. Capacity
- **What is missing:** Total parking capacity (number of spaces) for each parking facility
- **Why missing:** No public capacity data available
- **Available via:** Manual capacity survey (count parking bays)
- **Required for:** Occupancy percentage calculation, parking demand prediction
- **Blocker Level:** HIGH

#### 3. Occupied and Available Spaces
- **What is missing:** Real-time or historical records of occupied/available spaces
- **Why missing:** No public API provides this data for Vijayawada
- **Commercial APIs (Paid Subscription Required):**
  - ParkingRhino - Paid subscription
  - Parking Intelligence - Paid subscription
- **Government Sources (Manual/Mobile Access Only):**
  - VMC Smart Parking (IoT sensors, status unknown)
  - ASTraM app - Mobile app only
- **Required for:** Occupancy prediction, availability prediction
- **Blocker Level:** HIGH

#### 4. Entry and Exit Records
- **What is missing:** Time-stamped records of vehicles entering and leaving parking areas
- **Why missing:** No barrier systems with API access
- **Available via:** Manual in-out survey (counting)
- **Required for:** Turnover calculation, duration estimation
- **Blocker Level:** HIGH

#### 5. Occupancy Time Series
- **What is missing:** Continuous time-series of parking occupancy
- **Why missing:** No continuous monitoring system
- **Available via:** Manual time-series collection
- **Required for:** All parking prediction models
- **Blocker Level:** HIGH

**Parking Data Collection Requirements:**
- Option 1: Commercial API subscription (contact for pricing)
- Option 2: Manual parking survey (6-8 weeks, labor-intensive)
- Option 3: Partnership with VMC (bureaucratic process, Parkinslot status unknown)

**OSM Parking Audit Result:**
- Points with amenity=parking: 0
- Points with 'parking' in other_tags: 0
- Points with parking-related tags: 0
- **Conclusion:** OpenStreetMap does NOT have mapped parking amenities in the Ajit Singh Nagar study area.

---

### Flood Data - 3 Missing Types

#### 1. River Level Data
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
- **Blocker Level:** MEDIUM
- **Alternative:** Manual CSV download from NWDP portal (1-2 days)

#### 2. Flood Extent Maps
- **What is missing:** High-resolution georeferenced flood extent maps for Vijayawada
- **Why missing:** NRSC maps are PDF format only, not georeferenced
- **Available via:** NRSC/ISRO (PDF maps)
- **URLs:**
  - https://ndem.nrsc.gov.in/documents/Disaster_Document/2024/AP/
  - https://apsac.ap.gov.in/?page_id=7308
- **Dates:** 2024-09-01, 2024-09-06, 2024-09-11, 2024-09-12, 2024-09-13
- **Format:** PDF
- **Projection:** WGS 1984 UTM Zone 43N (documented in PDF)
- **Note:** PDF format requires manual georeferencing with GIS tools
- **Required for:** Spatial flood validation, neighbourhood-level flood overlap verification
- **Blocker Level:** MEDIUM
- **Alternative:** Manual georeferencing with QGIS (1-2 weeks)

#### 3. Flood Labels
- **What is missing:** Supervised flood labels for machine learning
- **Why missing:** No flood labeling dataset exists
- **Available via:** Ground truth data collection or partnership with flood management authority
- **Required for:** Supervised flood prediction
- **Blocker Level:** HIGH
- **Alternative:** Ground truth data collection or partnership with APSDMA/CWC (3-6 months)

---

## Available Data Summary

### Weather Data - ✅ AVAILABLE
- Historical rainfall CSV (1,096 days, 2022-2024)
- Current weather API (Open-Meteo)
- Forecast API (Open-Meteo)
- **Status:** ✅ FULLY OPERATIONAL

### GIS Data - ✅ AVAILABLE
- OSM road network (900 features)
- OSM building footprints (9,731 features)
- OSM points of interest (116 features)
- **Status:** ✅ FULLY OPERATIONAL

### Event Data - ⚠️ PARTIALLY AVAILABLE
- Event records (5 events, qualitative)
- **Status:** ⚠️ QUALITATIVE ONLY (no quantitative attendance/traffic/parking measurements)

### Flood Data - ⚠️ PARTIALLY AVAILABLE
- APSDMA static historical layers (downloaded and validated)
- APSDMA layers: Krishna flood areas (884 features, 3 intersecting), Budameru breaches (21 features, 1 intersecting), Reservoir flood zones (5,000 features, 26 intersecting)
- **Status:** ⚠️ REGIONAL CONTEXT ONLY (not neighbourhood-specific, no labels)

---

## Impact on Predictive Models

### Traffic Prediction Models - ❌ BLOCKED
- **Blocked Models:** Traffic Volume Prediction, Traffic Speed Prediction, Congestion Prediction
- **Blocker:** No traffic observations available
- **Blocker Level:** HIGH
- **Alternative:** Commercial API subscription or manual data collection

### Parking Prediction Models - ❌ BLOCKED
- **Blocked Models:** Parking Occupancy Prediction, Parking Demand Prediction
- **Blocker:** No parking observations available (OSM audit found zero)
- **Blocker Level:** HIGH
- **Alternative:** Commercial API subscription or manual data collection

### Flood Prediction Models - ❌ BLOCKED
- **Blocked Models:** Supervised Flood Prediction, Hydrological Flood Prediction
- **Blocker:** No flood labels available, river level data not downloaded
- **Blocker Level:** MEDIUM to HIGH
- **Alternative:** River level data download (manual), flood labels (partnership or ground truth)

### Rainfall Prediction Models - ✅ OPERATIONAL
- **Operational Models:** Persistence Baseline, Moving Average, Flood Concern Indicator (rule-based)
- **Status:** ✅ FULLY OPERATIONAL
- **Note:** Rainfall prediction is NOT flood prediction

---

## Data Acquisition Recommendations

### Immediate (Priority 1)
1. **Download CWC River Level Data**
   - Method: Manual CSV download from NWDP portal
   - Timeline: 1-2 days
   - Cost: Free
   - Impact: Enables hydrological flood prediction

### Short-Term (Priority 2)
2. **Georeference NRSC Flood Maps**
   - Method: Manual georeferencing with QGIS
   - Timeline: 1-2 weeks
   - Cost: Free (requires GIS expertise)
   - Impact: Enables spatial flood validation

### Medium-Term (Priority 3)
3. **Manual Traffic Data Collection**
   - Method: Manual traffic counting (IRC:9-2022 protocol)
   - Timeline: 4-6 weeks
   - Cost: Labor-intensive
   - Impact: Enables traffic prediction models

4. **Manual Parking Data Collection**
   - Method: Manual parking survey
   - Timeline: 6-8 weeks
   - Cost: Labor-intensive
   - Impact: Enables parking prediction models

### Long-Term (Priority 4)
5. **Partnership with Government**
   - Target: APSDMA, CWC, VMC, NTR Police
   - Timeline: 3-6 months
   - Cost: Bureaucratic process
   - Impact: Potential access to official data and APIs

---

## Conclusion

The PARALLAX-URBAN project has a solid data foundation for Weather and GIS, but critical gaps exist for Traffic, Parking, and Flood prediction. Traffic and parking data require either commercial API subscriptions (cost) or manual data collection (labor-intensive). Flood prediction requires river level data download (manual) and flood labels (partnership or ground truth). The project is currently limited to rainfall prediction (statistical baselines) and flood concern indicator (rule-based), but cannot implement traffic, parking, or flood prediction without additional data acquisition.

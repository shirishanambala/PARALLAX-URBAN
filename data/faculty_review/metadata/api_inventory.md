# API Inventory - Ajit Singh Nagar Faculty Review

## API Integration Status Summary

| Domain | API Provider | Status | Reason |
|-------|-------------|--------|--------|
| Weather | Open-Meteo | ✅ INTEGRATED | Free public API |
| Traffic | Google Maps/Mappls/TomTom/HERE | ❌ NOT INTEGRATED | Paid subscription required |
| Parking | ParkingRhino/Parking Intelligence | ❌ NOT INTEGRATED | Paid subscription required |
| Flood | APSDMA ArcGIS FeatureServer | ✅ INTEGRATED | Free public API (static layers) |
| Flood | CWC NWDP Portal | ❌ NOT INTEGRATED | Manual download only, no API |
| Flood | NRSC/ISRO | ❌ NOT INTEGRATED | PDF download only, not georeferenced |

## Weather APIs

### Open-Meteo Current Weather API
- **Provider:** Open-Meteo
- **URL:** https://api.open-meteo.com/v1/forecast
- **Status:** ✅ INTEGRATED
- **Authentication:** None required
- **License:** Free for non-commercial use
- **Attribution Required:** Yes
- **Rate Limits:** None documented
- **Update Frequency:** Every 15 minutes
- **Backend Service:** `backend/app/services/weather_service.py`
- **API Endpoint:** `/api/weather/current`

### Open-Meteo Forecast API
- **Provider:** Open-Meteo
- **URL:** https://api.open-meteo.com/v1/forecast
- **Status:** ✅ INTEGRATED
- **Authentication:** None required
- **License:** Free for non-commercial use
- **Attribution Required:** Yes
- **Rate Limits:** None documented
- **Update Frequency:** Every 6 hours
- **Backend Service:** `backend/app/services/weather_service.py`
- **API Endpoint:** `/api/weather/forecast`

### Open-Meteo Historical Weather API
- **Provider:** Open-Meteo
- **URL:** https://archive-api.open-meteo.com/v1/archive
- **Status:** ✅ INTEGRATED
- **Authentication:** None required
- **License:** CC BY 4.0
- **Attribution Required:** Yes
- **Rate Limits:** None documented
- **Coverage:** Historical data from 1940 to present
- **Backend Service:** `backend/app/services/weather_service.py`
- **API Endpoint:** `/api/weather/historical`

## Traffic APIs (NOT INTEGRATED)

### Google Maps Platform - Traffic API
- **Provider:** Google
- **URL:** https://mapsplatform.google.com/
- **Status:** ❌ NOT INTEGRATED
- **Reason:** Paid subscription required
- **Pricing (India):** 70,000 free calls/month, then $1.50 per 1,000 calls (Essentials)
- **Authentication:** API key required
- **License:** Paid subscription
- **Features:** Real-time traffic, historical traffic data (Traffic Stats API)
- **Coverage:** Global (including Vijayawada)
- **Documentation:** https://developers.google.com/maps/documentation/traffic

### Mappls (MapmyIndia) - Traffic API
- **Provider:** Mappls
- **URL:** https://about.mappls.com/traffic/
- **Status:** ❌ NOT INTEGRATED
- **Reason:** Paid subscription required
- **Pricing:** Paid subscription (contact for pricing)
- **Authentication:** API key required
- **License:** Paid subscription
- **Features:** Real-time traffic, traffic incidents
- **Coverage:** India-specific (extensive coverage)
- **Documentation:** https://www.mapmyindia.com/api/

### TomTom Traffic API
- **Provider:** TomTom
- **URL:** https://www.tomtom.com/products/traffic-apis/
- **Status:** ❌ NOT INTEGRATED
- **Reason:** Paid subscription required
- **Pricing:** Paid subscription
- **Authentication:** API key required
- **License:** Paid subscription
- **Features:** Real-time traffic, traffic incidents, Traffic Stats API
- **Coverage:** Global (3.5 billion km)
- **Documentation:** https://developer.tomtom.com/

### HERE Traffic API
- **Provider:** HERE
- **URL:** https://developer.here.com/products/traffic
- **Status:** ❌ NOT INTEGRATED
- **Reason:** Paid subscription required
- **Pricing:** Paid subscription
- **Authentication:** API key required
- **License:** Paid subscription
- **Features:** Real-time traffic, traffic incidents, traffic flow
- **Coverage:** Global
- **Documentation:** https://developer.here.com/documentation/traffic/

### NTR Police Traffic Dashboard
- **Provider:** NTR Police
- **URL:** Not publicly documented (internal use)
- **Status:** ❌ NOT INTEGRATED
- **Reason:** Manual dashboard only, no API
- **Access:** Internal system
- **Coverage:** NTR district (including Vijayawada)

### ASTraM App
- **Provider:** APSAC
- **URL:** Mobile app (Android/iOS)
- **Status:** ❌ NOT INTEGRATED
- **Reason:** Mobile app only, no API
- **Access:** Mobile app login
- **Coverage:** Andhra Pradesh state

## Parking APIs (NOT INTEGRATED)

### ParkingRhino
- **Provider:** ParkingRhino
- **URL:** https://www.parkingrhino.com/
- **Status:** ❌ NOT INTEGRATED
- **Reason:** Paid subscription required
- **Pricing:** Paid subscription (contact for pricing)
- **Authentication:** API key required
- **License:** Paid subscription
- **Features:** Real-time parking availability, historical data
- **Coverage:** India-specific (limited coverage)
- **Documentation:** Not publicly documented (contact sales)

### Parking Intelligence
- **Provider:** Parking Intelligence
- **URL:** https://www.parkingintelligence.com/
- **Status:** ❌ NOT INTEGRATED
- **Reason:** Paid subscription required
- **Pricing:** Paid subscription (contact for pricing)
- **Authentication:** API key required
- **License:** Paid subscription
- **Features:** Real-time parking availability, parking analytics
- **Coverage:** India-specific (limited coverage)
- **Documentation:** Not publicly documented (contact sales)

### VMC Smart Parking (Parkinslot)
- **Provider:** VMC (Vijayawada Municipal Corporation)
- **URL:** Parkinslot mobile app (Android/iOS)
- **Status:** ❌ NOT INTEGRATED
- **Reason:** Mobile app only, no API, status unknown (2018)
- **Access:** Mobile app login
- **Technology:** IoT sensors in parking bays
- **Coverage:** Vijayawada city (limited locations)

### ASTraM App
- **Provider:** APSAC
- **URL:** Mobile app (Android/iOS)
- **Status:** ❌ NOT INTEGRATED
- **Reason:** Mobile app only, no API
- **Access:** Mobile app login
- **Coverage:** Andhra Pradesh state

## Flood APIs

### APSDMA ArcGIS FeatureServer
- **Provider:** APSDMA
- **URL:** https://apsdmagis.ap.gov.in/gisserver/rest/services/Hosted/NP_Hazard/FeatureServer
- **Status:** ✅ INTEGRATED
- **Authentication:** None required
- **License:** Government data (specific license not documented)
- **Attribution Required:** Yes
- **Data Type:** Static historical flood layers
- **Update Frequency:** Not real-time (historical data only)
- **Layers Available:**
  - Layer 0: budameru_breaches_2024 (21 features)
  - Layer 2: floodforecast_points (198 features)
  - Layer 18: krishna_flood_areas (884 features)
  - Layer 22: reservoir_flood_zones (9,000 features)
- **Backend Service:** `backend/app/services/flood_service.py`
- **API Endpoints:**
  - `/api/flood/apsdma/layer/{layer_id}` (API query)
  - `/api/flood/local/layer/{layer_name}` (local data - NEW)
  - `/api/flood/local/summary` (local summary - NEW)

### CWC National Water Data Portal
- **Provider:** CWC
- **URL:** https://nwdp.nwic.gov.in/dataset/river-water-level-telemetry-hourly-central-water-commission-cwc
- **Status:** ❌ NOT INTEGRATED
- **Reason:** Manual CSV download only, no API
- **Access:** Manual download from NWDP portal
- **Coverage:** Krishna basin (1961-2025)
- **License:** Government data (public domain)
- **Live Data:** Available via manual dashboard (https://aff.india-water.gov.in/table.php)

### NRSC/ISRO Flood Maps
- **Provider:** NRSC/ISRO
- **URL:** https://ndem.nrsc.gov.in/documents/Disaster_Document/2024/AP/
- **Status:** ❌ NOT INTEGRATED
- **Reason:** PDF download only, not georeferenced
- **Access:** PDF download
- **Format:** PDF
- **Projection:** WGS 1984 UTM Zone 43N
- **Dates:** 2024-09-01, 2024-09-06, 2024-09-11, 2024-09-12, 2024-09-13

## Summary

**Total APIs Documented:** 12

**Integrated APIs:** 3 (Weather: 3, Flood: 1)

**Not Integrated APIs:** 9 (Traffic: 6, Parking: 4, Flood: 2)

**Primary Blocker:** Paid subscription requirement for commercial APIs (Google Maps, Mappls, TomTom, HERE, ParkingRhino, Parking Intelligence)

**Secondary Blocker:** Manual access only for government sources (NTR Police, ASTraM, VMC Smart Parking, CWC)

**API Limitation:** NRSC flood maps are PDF only, not georeferenced

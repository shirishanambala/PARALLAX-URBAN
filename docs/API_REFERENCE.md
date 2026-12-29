# PARALLAX-URBAN: API Reference

**Backend:** FastAPI  
**Base URL:** http://127.0.0.1:8000  
**Documentation Date:** 2026-12-03  

---

## Overview

This document provides a complete reference for all implemented backend API endpoints.

## API Inventory

| Module | Endpoints | Status |
|--------|-----------|--------|
| Weather | 3 | Implemented |
| Flood | 8 | Implemented |
| Traffic | 5 | Implemented |
| Parking | 7 | Implemented |
| Events | 6 | Implemented |
| OSM | 4 | Implemented |
| Prediction | 7 | Implemented |
| **Total** | **40** | **All Implemented** |

---

## Weather Endpoints

### 1. Get Current Weather

**Endpoint:** `GET /api/weather/current`

**Purpose:** Fetch current weather conditions for Ajit Singh Nagar

**Request:** None

**Response Structure:**
```json
{
  "success": true,
  "source": "Open-Meteo API",
  "coordinates": {
    "latitude": 16.5394512,
    "longitude": 80.6404977,
    "place_name": "Ajit Singh Nagar, Vijayawada, Andhra Pradesh, India"
  },
  "timezone": "Asia/Kolkata",
  "retrieved_at": "ISO-8601 timestamp",
  "data": {
    "latitude": 16.555359,
    "longitude": 80.64824,
    "generationtime_ms": 1.258,
    "utc_offset_seconds": 19800,
    "timezone": "Asia/Kolkata",
    "timezone_abbreviation": "GMT+5:30",
    "elevation": 21.0,
    "current_units": { ... },
    "current": {
      "time": "2026-12-01T12:15",
      "interval": 900,
      "temperature_2m": 31.1,
      "relative_humidity_2m": 46,
      "precipitation": 0.0,
      "rain": 0.0,
      "wind_speed_10m": 11.2,
      "wind_direction_10m": 55,
      "weather_code": 3
    },
    "_api_endpoint": "https://api.open-meteo.com/v1/forecast"
  },
  "metadata": {
    "raw_file": "path/to/current_*.json",
    "provenance": "live_api",
    "attribution": "Data from Open-Meteo (https://open-meteo.com/)"
  }
}
```

**Variables:**
- temperature_2m: Temperature in °C
- relative_humidity_2m: Humidity in %
- precipitation: Total precipitation in mm
- rain: Rainfall in mm
- wind_speed_10m: Wind speed in km/h
- wind_direction_10m: Wind direction in degrees
- weather_code: WMO weather code

**Test Status:** PASS

---

### 2. Get Weather Forecast

**Endpoint:** `GET /api/weather/forecast`

**Purpose:** Fetch 7-day weather forecast

**Request:** None

**Response Structure:**
```json
{
  "success": true,
  "source": "Open-Meteo API",
  "coordinates": { ... },
  "timezone": "Asia/Kolkata",
  "retrieved_at": "ISO-8601 timestamp",
  "data": {
    "latitude": 16.555359,
    "longitude": 80.64824,
    "generationtime_ms": 1.258,
    "utc_offset_seconds": 19800,
    "timezone": "Asia/Kolkata",
    "timezone_abbreviation": "GMT+5:30",
    "elevation": 21.0,
    "forecast_units": { ... },
    "daily": {
      "time": ["array of dates"],
      "temperature_2m_max": [array],
      "temperature_2m_min": [array],
      "precipitation_sum": [array],
      "rain_sum": [array]
    }
  },
  "metadata": { ... }
}
```

**Variables:**
- temperature_2m_max: Daily maximum temperature in °C
- temperature_2m_min: Daily minimum temperature in °C
- precipitation_sum: Daily precipitation sum in mm
- rain_sum: Daily rainfall sum in mm

**Test Status:** PASS

---

### 3. Get Historical Weather

**Endpoint:** `GET /api/weather/historical`

**Purpose:** Fetch historical weather data

**Query Parameters:**
- `start_date` (optional): Start date (YYYY-MM-DD)
- `end_date` (optional): End date (YYYY-MM-DD)

**Request Example:**
```
GET /api/weather/historical?start_date=2024-01-01&end_date=2024-12-31
```

**Response Structure:**
```json
{
  "success": true,
  "source": "Open-Meteo Historical API",
  "coordinates": { ... },
  "requested_range": {
    "start_date": "2024-01-01",
    "end_date": "2024-12-31"
  },
  "data": {
    "daily": {
      "time": ["array of dates"],
      "precipitation_sum": [array],
      "rain_sum": [array],
      "temperature_2m_max": [array],
      "temperature_2m_min": [array],
      "temperature_2m_mean": [array]
    }
  },
  "metadata": { ... }
}
```

**Test Status:** PASS

---

## Flood Endpoints

### 4. Get Flood Overview

**Endpoint:** `GET /api/flood/overview`

**Purpose:** Get overview of flood data sources and availability

**Request:** None

**Response Structure:**
```json
{
  "success": true,
  "timestamp": "ISO-8601 timestamp",
  "study_area": {
    "name": "Ajit Singh Nagar, Vijayawada, Andhra Pradesh, India",
    "bounding_box": { ... },
    "area_km2": 4.8
  },
  "data_sources": {
    "apsdma_layers": {
      "status": "available_remote",
      "url": "https://apsdmagis.ap.gov.in/gisserver/rest/services/Hosted/NP_Hazard/FeatureServer",
      "examples": [
        "budameru_breaches_2024 (21 points)",
        "krishna_flood_areas (884 polygons)",
        "krishna_flood_village_lc"
      ]
    },
    "cwc_data": {
      "status": "manual_access",
      "url": "https://aff.india-water.gov.in/table.php",
      "note": "Manual download required, no API"
    },
    "rainfall_data": {
      "status": "available",
      "source": "Open-Meteo Historical API",
      "warning": "Model-based reanalysis, not direct ground measurements"
    }
  },
  "limitations": [ ... ]
}
```

**Test Status:** PASS

---

### 5. Get Current Rainfall

**Endpoint:** `GET /api/flood/rainfall`

**Purpose:** Get current rainfall data (reuses weather service)

**Request:** None

**Response Structure:**
```json
{
  "success": true,
  "source": "Open-Meteo API",
  "data": {
    "current_precipitation_mm": 0.0,
    "current_rain_mm": 0.0,
    "timestamp": "ISO-8601 timestamp"
  },
  "warning": "Rainfall alone does not establish flood conditions. Requires local observations."
}
```

**Test Status:** PASS

---

### 6. Get Historical Rainfall

**Endpoint:** `GET /api/flood/rainfall/historical`

**Purpose:** Get historical rainfall data

**Query Parameters:**
- `start_date` (optional): Start date (YYYY-MM-DD)
- `end_date` (optional): End date (YYYY-MM-DD)

**Response Structure:**
```json
{
  "success": true,
  "source": "Open-Meteo Historical API",
  "data": {
    "file": "data/processed/weather/ajit_singh_nagar_precipitation_daily.csv",
    "date_range": "2022-01-01 to 2024-12-31",
    "total_days": 1096,
    "variables": ["date", "precipitation_sum_mm", "rain_sum_mm", "precipitation_hours"]
  }
}
```

**Test Status:** PASS

---

### 7. Get River Levels

**Endpoint:** `GET /api/flood/river-levels`

**Purpose:** Get river level information (documented source only)

**Request:** None

**Response Structure:**
```json
{
  "success": true,
  "data_source": "CWC Flood Forecast Dashboard",
  "url": "https://aff.india-water.gov.in/table.php",
  "status": "manual_access",
  "note": "Manual dashboard access only, no API",
  "stations": {
    "krishna_basin": "Available via manual dashboard",
    "study_area": "No dedicated gauge in Ajit Singh Nagar"
  }
}
```

**Test Status:** PASS

---

### 8. Get Flood Alerts

**Endpoint:** `GET /api/flood/alerts`

**Purpose:** Get flood alert information (documented source only)

**Request:** None

**Response Structure:**
```json
{
  "success": true,
  "status": "no_live_feed",
  "note": "No live flood alert feed available for Vijayawada",
  "sources": [
    "CWC Flood Forecast Dashboard (manual)",
    "APSDMA (manual)"
  ],
  "historical_events": {
    "september_2024": "Documented in flood traffic events"
  }
}
```

**Test Status:** PASS

---

### 9. Get Flood Extent

**Endpoint:** `GET /api/flood/extent`

**Purpose:** Get flood extent information (documented source only)

**Request:** None

**Response Structure:**
```json
{
  "success": true,
  "status": "no_spatial_data",
  "note": "No spatial flood extent data available for Ajit Singh Nagar",
  "apsdma_layers": {
    "krishna_flood_areas": "884 polygons (not georeferenced)",
    "budameru_breaches_2024": "21 points (not georeferenced)"
  },
  "limitation": "Georeferencing required for map visualization"
}
```

**Test Status:** PASS

---

### 10. Get Flood History

**Endpoint:** `GET /api/flood/history`

**Purpose:** Get historical flood events

**Request:** None

**Response Structure:**
```json
{
  "success": true,
  "historical_events": [
    {
      "date": "2024-08-31 to 2024-09-03",
      "event": "September 2024 Flood",
      "rainfall": "334.2 mm (Vijayawada city)",
      "river_level": "19.512 m (above danger level 19.332 m)",
      "affected_roads": ["NH-65 (Vijayawada-Hyderabad)"],
      "sources": ["The Hindu", "Times of India", "NDMA"]
    }
  ]
}
```

**Test Status:** PASS

---

### 11. Get APSDMA Layer

**Endpoint:** `GET /api/flood/apsdma/layer/{layer_id}`

**Purpose:** Get specific APSDMA flood layer (documented source only)

**Path Parameters:**
- `layer_id`: Layer identifier

**Request Example:**
```
GET /api/flood/apsdma/layer/krishna_flood_areas
```

**Response Structure:**
```json
{
  "success": true,
  "layer_id": "krishna_flood_areas",
  "source": "APSDMA FeatureServer",
  "url": "https://apsdmagis.ap.gov.in/gisserver/rest/services/Hosted/NP_Hazard/FeatureServer",
  "note": "Data available via remote API, not downloaded locally",
  "limitations": ["No temporal component", "Not georeferenced"]
}
```

**Test Status:** PASS

---

## Traffic Endpoints

### 12. Get Traffic Overview

**Endpoint:** `GET /api/traffic/overview`

**Purpose:** Get overview of traffic data sources and availability

**Request:** None

**Response Structure:**
```json
{
  "success": true,
  "timestamp": "ISO-8601 timestamp",
  "study_area": { ... },
  "data_sources": {
    "live_traffic_apis": {
      "status": "paid_only",
      "sources": [
        {
          "provider": "Google Maps Platform",
          "pricing": "70,000 free calls/month, then $1.50 per 1,000 calls",
          "geographic_coverage": "Global (including Vijayawada)"
        },
        {
          "provider": "Mappls (MapmyIndia)",
          "pricing": "Paid subscription (contact for pricing)",
          "geographic_coverage": "India-specific"
        }
      ]
    },
    "government_traffic_sources": {
      "status": "manual_dashboard_only",
      "sources": [
        {
          "provider": "NTR Police Commissionerate",
          "url": "https://ntr-police-traffic-updates.pages.dev",
          "api_access": "No public API available"
        }
      ]
    },
    "osm_road_network": {
      "status": "available",
      "statistics": {
        "total_features": 900,
        "road_segments": 856,
        "railway_segments": 44,
        "total_length_km": 241.69
      }
    }
  },
  "limitations": [
    "Live traffic data not available via free APIs",
    "OSM road network is static geometry only (no traffic speed or congestion)"
  ]
}
```

**Test Status:** PASS

---

### 13. Get Road Network

**Endpoint:** `GET /api/traffic/road-network`

**Purpose:** Get OSM road network statistics

**Request:** None

**Response Structure:**
```json
{
  "success": true,
  "source": "OpenStreetMap",
  "data_type": "road_network",
  "statistics": {
    "total_features": 900,
    "road_segments": 856,
    "railway_segments": 44,
    "total_length_km": 241.69,
    "highway_types": {
      "tertiary": 120,
      "residential": 600,
      "service": 50,
      "track": 30,
      "primary": 20,
      "secondary": 36
    },
    "named_roads": 41
  },
  "data_availability": {
    "road_geometry": "Available",
    "traffic_speed": "Not available in OSM",
    "traffic_congestion": "Not available in OSM"
  }
}
```

**Test Status:** PASS

---

### 14. Get Rainfall for Traffic

**Endpoint:** `GET /api/traffic/rainfall`

**Purpose:** Get rainfall data relevant for traffic analysis

**Request:** None

**Response Structure:**
```json
{
  "success": true,
  "source": "Open-Meteo API",
  "current": {
    "precipitation_mm": 0.0,
    "rain_mm": 0.0,
    "timestamp": "ISO-8601 timestamp"
  },
  "forecast": {
    "daily_precipitation_sum": [array of 7 days]
  },
  "traffic_relevance": {
    "note": "Heavy rainfall can cause traffic congestion and road closures",
    "historical_context": "September 2024: 334.2 mm rainfall caused NH-65 closure for 30 hours"
  },
  "disclaimer": "Rainfall alone does not establish traffic impact. Requires local observations."
}
```

**Test Status:** PASS

---

### 15. Get Flood-Traffic Events

**Endpoint:** `GET /api/traffic/flood-events`

**Purpose:** Get historical flood-related traffic events

**Request:** None

**Response Structure:**
```json
{
  "success": true,
  "september_2024_event": {
    "date_range": "2024-08-31 to 2024-09-03",
    "rainfall": {
      "vijayawada_city": "334.2 mm (957.6% excess)",
      "prakasam_barrage_peak": "177.2 mm on 2024-08-31"
    },
    "river_conditions": {
      "krishna_river": "Water level 19.512 m (above danger level 19.332 m)"
    },
    "traffic_impact": {
      "nh65_vijayawada_hyderabad": {
        "status": "Closed for 30 hours",
        "closure_start": "September 1, 2024"
      }
    },
    "sources": ["The Hindu", "Times of India", "NDMA Situation Reports"]
  }
}
```

**Test Status:** PASS

---

### 16. Get Live Traffic Status

**Endpoint:** `GET /api/traffic/live-status`

**Purpose:** Get live traffic status (documented source only)

**Request:** None

**Response Structure:**
```json
{
  "success": true,
  "status": "no_live_data",
  "note": "No live traffic data available without paid subscription",
  "government_sources": {
    "ntr_police": "Manual dashboard only (https://ntr-police-traffic-updates.pages.dev)",
    "astram_app": "Mobile app only (no API)"
  },
  "commercial_apis": {
    "google_maps": "Paid subscription required",
    "mappls": "Paid subscription required"
  }
}
```

**Test Status:** PASS

---

## Parking Endpoints

### 17. Get Parking Overview

**Endpoint:** `GET /api/parking/overview`

**Purpose:** Get overview of parking data sources and availability

**Request:** None

**Response Structure:**
```json
{
  "success": true,
  "timestamp": "ISO-8601 timestamp",
  "study_area": { ... },
  "data_sources": {
    "osm_parking": {
      "status": "zero_features",
      "parking_features": 0,
      "note": "No OSM parking features found in Ajit Singh Nagar"
    },
    "government_sources": {
      "status": "manual_app_only",
      "sources": [
        {
          "provider": "NTR Police",
          "data": "Manual parking information",
          "access": "Manual dashboard only"
        },
        {
          "provider": "ASTraM Citizen App",
          "data": "Live parking information",
          "access": "Mobile app only (no API)"
        }
      ]
    },
    "commercial_apis": {
      "status": "paid_subscription",
      "sources": [
        {
          "provider": "ParkingRhino",
          "access": "Paid subscription required"
        }
      ]
    }
  },
  "limitations": [
    "No OSM parking features in study area",
    "No public occupancy data",
    "No capacity data",
    "No historical occupancy time series"
  ]
}
```

**Test Status:** PASS

---

### 18. Get Parking Data Structure

**Endpoint:** `GET /api/parking/data-structure`

**Purpose:** Get parking data structure schema

**Request:** None

**Response Structure:**
```json
{
  "success": true,
  "data_structure": {
    "osm_schema": {
      "point_features": {
        "amenity": "parking",
        "capacity": "number",
        "fee": "string",
        "access": "string"
      }
    },
    "current_data": {
      "osm_points": "116 features (0 parking)",
      "capacity_data": "Not available",
      "occupancy_data": "Not available"
    }
  }
}
```

**Test Status:** PASS

---

### 19. Get Parking Events

**Endpoint:** `GET /api/parking/events`

**Purpose:** Get event-related parking arrangements

**Request:** None

**Response Structure:**
```json
{
  "success": true,
  "event_parking": {
    "dasara_2026": {
      "date_range": "October 11-20, 2026",
      "arrangements": "40+ designated parking lots",
      "access_methods": ["QR code scanning", "ASTraM app", "Navigation"],
      "monitoring": "ANPR cameras at all 40+ parking areas",
      "limitations": ["No capacity numbers", "No occupancy data", "No spatial geometry"]
    }
  }
}
```

**Test Status:** PASS

---

### 20. Get Rainfall for Parking

**Endpoint:** `GET /api/parking/rainfall`

**Purpose:** Get rainfall data relevant for parking analysis

**Request:** None

**Response Structure:**
```json
{
  "success": true,
  "source": "Open-Meteo API",
  "current": {
    "precipitation_mm": 0.0,
    "rain_mm": 0.0
  },
  "parking_relevance": {
    "note": "Heavy rainfall can reduce parking demand",
    "disclaimer": "Rainfall alone does not establish parking impact. Requires local observations."
  }
}
```

**Test Status:** PASS

---

### 21. Get Parking Locations

**Endpoint:** `GET /api/parking/locations`

**Purpose:** Get parking locations (documented source only)

**Request:** None

**Response Structure:**
```json
{
  "success": true,
  "status": "no_spatial_data",
  "osm_audit": "0 parking features in study area",
  "government_data": "Available via manual dashboards (no API)",
  "commercial_data": "Available via paid subscription (no API)"
}
```

**Test Status:** PASS

---

### 22. Get Parking Availability

**Endpoint:** `GET /api/parking/availability`

**Purpose:** Get parking availability (documented source only)

**Request:** None

**Response Structure:**
```json
{
  "success": true,
  "status": "no_occupancy_data",
  "note": "No real-time parking occupancy data available",
  "limitations": [
    "No occupancy data available",
    "No capacity data available",
    "No historical occupancy time series"
  ]
}
```

**Test Status:** PASS

---

### 23. Get Parking Summary

**Endpoint:** `GET /api/parking/summary`

**Purpose:** Get parking summary

**Request:** None

**Response Structure:**
```json
{
  "success": true,
  "summary": {
    "osm_features": "116 points (0 parking)",
    "capacity_data": "Not available",
    "occupancy_data": "Not available",
    "event_parking": "Documented arrangements (Dasara 2026)"
  },
  "data_gaps": [
    "No verified permanent parking locations",
    "No public occupancy data",
    "No capacity data",
    "No historical occupancy time series"
  ]
}
```

**Test Status:** PASS

---

## Events Endpoints

### 24. Get Events Overview

**Endpoint:** `GET /api/events/overview`

**Purpose:** Get overview of event data sources

**Request:** None

**Response Structure:**
```json
{
  "success": true,
  "timestamp": "ISO-8601 timestamp",
  "data_type": "events_overview",
  "data_sources": {
    "public_event_api": {
      "status": "not_available",
      "description": "No public event API available for Vijayawada"
    },
    "news_reports": {
      "status": "available",
      "sources": ["The Hindu", "The Hans India", "Deccan Chronicle", "Times of India"]
    },
    "manual_entry": {
      "status": "supported",
      "description": "Manual event entry supported for research purposes"
    }
  },
  "current_events": {
    "total": 5,
    "verified": 5,
    "unverified": 0,
    "documented": 5,
    "manual": 0,
    "hypothetical": 0
  }
}
```

**Test Status:** PASS

---

### 25. Get All Events

**Endpoint:** `GET /api/events/`

**Purpose:** Get all events

**Request:** None

**Response Structure:**
```json
{
  "success": true,
  "events": [
    {
      "id": "dasara-2026",
      "event_type": "festival",
      "name": "Dasara 2026",
      "description": "Annual Dasara festival at Sri Durga Malleswara Swamy Varla Devasthanam",
      "location": {
        "latitude": 16.555359,
        "longitude": 80.64824,
        "place_name": "Indrakeeladri, Vijayawada"
      },
      "start_time": "2026-10-11T00:00:00",
      "end_time": "2026-10-20T23:59:59",
      "expected_attendance": "Large (thousands)",
      "affected_roads": ["Roads to Indrakeeladri"],
      "source": "The Hindu, The Hans India",
      "verification_status": "verified",
      "provenance": "news_report",
      "event_status": "completed",
      "timestamp": "ISO-8601 timestamp"
    },
    // ... 4 more events
  ]
}
```

**Test Status:** PASS

---

### 26. Get Event by ID

**Endpoint:** `GET /api/events/{event_id}`

**Purpose:** Get specific event by ID

**Path Parameters:**
- `event_id`: Event identifier

**Request Example:**
```
GET /api/events/dasara-2026
```

**Response Structure:**
```json
{
  "success": true,
  "event": {
    "id": "dasara-2026",
    // ... same structure as above
  }
}
```

**Test Status:** PASS

---

### 27. Create Event

**Endpoint:** `POST /api/events/`

**Purpose:** Create a new event (manual entry)

**Request Body:**
```json
{
  "event_type": "festival",
  "name": "Event Name",
  "description": "Event description",
  "location": {
    "latitude": 16.5394512,
    "longitude": 80.6404977,
    "place_name": "Location name"
  },
  "start_time": "2026-12-01T00:00:00",
  "end_time": "2026-12-02T23:59:59",
  "expected_attendance": "Large",
  "affected_roads": ["Road names"],
  "source": "manual_entry",
  "verification_status": "unverified"
}
```

**Response Structure:**
```json
{
  "success": true,
  "event": {
    "id": "generated-id",
    // ... event fields
  }
}
```

**Test Status:** Not tested (manual entry only)

---

### 28. Update Event

**Endpoint:** `PUT /api/events/{event_id}`

**Purpose:** Update an existing event

**Path Parameters:**
- `event_id`: Event identifier

**Request Body:** Same as create event

**Response Structure:**
```json
{
  "success": true,
  "event": {
    "id": "event_id",
    // ... updated event fields
  }
}
```

**Test Status:** Not tested (manual entry only)

---

### 29. Delete Event

**Endpoint:** `DELETE /api/events/{event_id}`

**Purpose:** Delete an event

**Path Parameters:**
- `event_id`: Event identifier

**Response Structure:**
```json
{
  "success": true,
  "message": "Event deleted successfully",
  "event_id": "event_id"
}
```

**Test Status:** Not tested (manual entry only)

---

## OSM Endpoints

### 30. Get OSM Summary

**Endpoint:** `GET /api/osm/summary`

**Purpose:** Get summary of OSM data

**Request:** None

**Response Structure:**
```json
{
  "success": true,
  "source": "OpenStreetMap",
  "datasets": {
    "roads": {
      "status": "available",
      "features_count": 900,
      "geometry_type": "LineString",
      "file_path": "data/processed/osm/ajit_singh_nagar_lines.geojson"
    },
    "buildings": {
      "status": "available",
      "features_count": 9731,
      "geometry_type": "Polygon",
      "file_path": "data/processed/osm/ajit_singh_nagar_multipolygons.geojson"
    },
    "points": {
      "status": "available",
      "features_count": 116,
      "geometry_type": "Point",
      "file_path": "data/processed/osm/ajit_singh_nagar_points.geojson"
    }
  },
  "total_features": 10747
}
```

**Test Status:** PASS

---

### 31. Get OSM Roads

**Endpoint:** `GET /api/osm/roads`

**Purpose:** Get OSM road network GeoJSON

**Request:** None

**Response Structure:**
```json
{
  "type": "FeatureCollection",
  "name": "ajit_singh_nagar_lines",
  "crs": { "type": "name", "properties": { "name": "urn:ogc:def:crs:OGC:1.3:CRS84" } },
  "features": [
    {
      "type": "Feature",
      "properties": {
        "osm_id": "177626308",
        "name": null,
        "highway": "tertiary",
        "railway": null,
        "z_order": 4
      },
      "geometry": {
        "type": "LineString",
        "coordinates": [[80.6378092, 16.5274322], ...]
      }
    },
    // ... 899 more features
  ]
}
```

**Test Status:** PASS

---

### 32. Get OSM Buildings

**Endpoint:** `GET /api/osm/buildings`

**Purpose:** Get OSM buildings GeoJSON

**Request:** None

**Response Structure:**
```json
{
  "type": "FeatureCollection",
  "name": "ajit_singh_nagar_multipolygons",
  "crs": { ... },
  "features": [
    {
      "type": "Feature",
      "properties": {
        "osm_id": "123456",
        "building": "yes",
        "building:levels": "2"
      },
      "geometry": {
        "type": "Polygon",
        "coordinates": [[[80.637, 16.527], ...]]
      }
    },
    // ... 9730 more features
  ]
}
```

**Test Status:** PASS

---

### 33. Get OSM Points

**Endpoint:** `GET /api/osm/points`

**Purpose:** Get OSM points GeoJSON

**Request:** None

**Response Structure:**
```json
{
  "type": "FeatureCollection",
  "name": "ajit_singh_nagar_points",
  "crs": { ... },
  "features": [
    {
      "type": "Feature",
      "properties": {
        "osm_id": "123456",
        "amenity": "school",
        "name": "School Name"
      },
      "geometry": {
        "type": "Point",
        "coordinates": [80.637, 16.527]
      }
    },
    // ... 115 more features
  ]
}
```

**Test Status:** PASS

---

## Prediction Endpoints

### 34. Get Persistence Baseline

**Endpoint:** `GET /api/prediction/rainfall/persistence`

**Purpose:** Get persistence baseline prediction (tomorrow = today)

**Query Parameters:**
- `date` (optional): Target date (YYYY-MM-DD). If None, uses last available date.

**Request Example:**
```
GET /api/prediction/rainfall/persistence?date=2024-12-31
```

**Response Structure:**
```json
{
  "success": true,
  "model": "persistence_baseline",
  "model_type": "statistical",
  "target_date": "2024-12-31",
  "prediction_mm": 0.0,
  "input_date": "2024-12-30",
  "input_rainfall_mm": 0.0,
  "units": "mm",
  "timestamp": "ISO-8601 timestamp",
  "data_provenance": {
    "source": "Open-Meteo Historical Weather API (ERA5/ERA5-Land reanalysis)",
    "data_file": "path/to/ajit_singh_nagar_precipitation_daily.csv",
    "coordinate_offset": "~1.6 km from requested Ajit Singh Nagar center"
  },
  "limitations": [
    "Simple persistence model (tomorrow = today)",
    "No weather pattern recognition",
    "No external forecast inputs",
    "Reanalysis data (not ground measurements)",
    "Single coordinate does not represent 4.8 km² area"
  ]
}
```

**Test Status:** PASS

---

### 35. Get Moving Average Prediction

**Endpoint:** `GET /api/prediction/rainfall/moving-average`

**Purpose:** Get moving average prediction (tomorrow = N-day moving average)

**Query Parameters:**
- `date` (optional): Target date (YYYY-MM-DD)
- `window_days` (optional): Moving average window in days (default: 7, min: 1, max: 30)

**Request Example:**
```
GET /api/prediction/rainfall/moving-average?window_days=7
```

**Response Structure:**
```json
{
  "success": true,
  "model": "moving_average",
  "model_type": "statistical",
  "target_date": "2024-12-31",
  "prediction_mm": 5.60,
  "window_days": 7,
  "input_date_range": {
    "start": "2024-12-24",
    "end": "2024-12-30"
  },
  "average_rainfall_mm": 5.60,
  "units": "mm",
  "timestamp": "ISO-8601 timestamp",
  "data_provenance": { ... },
  "limitations": [ ... ]
}
```

**Test Status:** PASS

---

### 36. Get Flood Concern Indicator

**Endpoint:** `GET /api/prediction/rainfall/concern`

**Purpose:** Get flood concern indicator based on rainfall thresholds

**Query Parameters:**
- `rainfall_mm` (required): Current or forecasted daily rainfall in mm

**Request Example:**
```
GET /api/prediction/rainfall/concern?rainfall_mm=150
```

**Response Structure:**
```json
{
  "success": true,
  "model": "flood_concern_indicator",
  "model_type": "rule_based",
  "concern_level": "MEDIUM",
  "concern_description": "Moderate rainfall - monitor for increasing rainfall",
  "rainfall_mm": 150.0,
  "thresholds": {
    "HIGH": 200.0,
    "MEDIUM": 100.0,
    "LOW": 50.0
  },
  "units": "mm",
  "timestamp": "ISO-8601 timestamp",
  "limitations": [
    "Rule-based indicator (NOT a flood prediction)",
    "Based on single historical event (September 2024)",
    "Does not account for river levels, soil saturation, or drainage",
    "Does not predict flooding (only rainfall concern)",
    "Reanalysis rainfall data (not ground measurements)",
    "No validated flood-rainfall relationship model"
  ],
  "disclaimer": "This is a rainfall concern indicator, not a flood prediction. Do not use for emergency decision-making without local validation."
}
```

**Test Status:** PASS

---

### 37. Evaluate Persistence Baseline

**Endpoint:** `GET /api/prediction/evaluation/persistence`

**Purpose:** Evaluate persistence baseline on test set (2024)

**Request:** None

**Response Structure:**
```json
{
  "success": true,
  "model": "persistence_baseline",
  "evaluation_period": {
    "start": "2024-01-01",
    "end": "2024-12-31",
    "test_days": 365
  },
  "metrics": {
    "mae_mm": 5.573,
    "rmse_mm": 14.824,
    "mean_actual_mm": 5.052,
    "mean_predicted_mm": 5.052
  },
  "interpretation": {
    "mae": "On average, predictions are off by 5.57 mm",
    "rmse": "Root mean squared error is 14.82 mm"
  },
  "timestamp": "ISO-8601 timestamp",
  "limitations": [
    "Simple baseline model",
    "Test period: 2024 only (single year)",
    "No cross-validation",
    "Reanalysis data (not ground measurements)"
  ]
}
```

**Test Status:** PASS

---

### 38. Evaluate Moving Average

**Endpoint:** `GET /api/prediction/evaluation/moving-average`

**Purpose:** Evaluate moving average on test set (2024)

**Query Parameters:**
- `window_days` (optional): Moving average window in days (default: 7, min: 1, max: 30)

**Request Example:**
```
GET /api/prediction/evaluation/moving-average?window_days=7
```

**Response Structure:**
```json
{
  "success": true,
  "model": "moving_average",
  "window_days": 7,
  "evaluation_period": {
    "start": "2024-01-01",
    "end": "2024-12-31",
    "test_days": 365
  },
  "metrics": {
    "mae_mm": 5.598,
    "rmse_mm": 13.869,
    "mean_actual_mm": 5.052,
    "mean_predicted_mm": 5.052
  },
  "interpretation": { ... },
  "timestamp": "ISO-8601 timestamp",
  "limitations": [ ... ]
}
```

**Test Status:** PASS

---

### 39. Get Model Comparison

**Endpoint:** `GET /api/prediction/evaluation/comparison`

**Purpose:** Compare both models on test set

**Request:** None

**Response Structure:**
```json
{
  "success": true,
  "comparison": {
    "persistence_baseline": {
      "mae_mm": 5.573,
      "rmse_mm": 14.824
    },
    "moving_average_7day": {
      "mae_mm": 5.598,
      "rmse_mm": 13.869
    }
  },
  "better_model": "persistence_baseline",
  "improvement": {
    "mae_reduction_mm": -0.025,
    "mae_reduction_percent": -0.45
  },
  "evaluation_period": {
    "start": "2024-01-01",
    "end": "2024-12-31"
  },
  "timestamp": "ISO-8601 timestamp",
  "limitations": [
    "Comparison on single test year (2024)",
    "No statistical significance testing",
    "Reanalysis data (not ground measurements)"
  ]
}
```

**Test Status:** PASS

---

### 40. Get Prediction Model Info

**Endpoint:** `GET /api/prediction/models`

**Purpose:** Get information about available prediction models

**Request:** None

**Response Structure:**
```json
{
  "success": true,
  "available_models": [
    {
      "name": "persistence_baseline",
      "type": "statistical",
      "description": "Tomorrow's rainfall = today's rainfall",
      "complexity": "minimal",
      "requires_training": false
    },
    {
      "name": "moving_average",
      "type": "statistical",
      "description": "Tomorrow's rainfall = N-day moving average",
      "complexity": "low",
      "requires_training": false,
      "default_window_days": 7
    },
    {
      "name": "flood_concern_indicator",
      "type": "rule_based",
      "description": "Rainfall concern level based on thresholds",
      "complexity": "minimal",
      "requires_training": false,
      "note": "NOT a flood prediction - rainfall concern indicator only"
    }
  ],
  "data_used": {
    "dataset": "ajit_singh_nagar_precipitation_daily.csv",
    "time_range": "2022-01-01 to 2024-12-31",
    "total_days": 1096,
    "variables": ["date", "precipitation_sum_mm", "rain_sum_mm", "precipitation_hours"]
  },
  "train_test_split": {
    "train_end": "2023-12-31",
    "test_start": "2024-01-01",
    "test_end": "2024-12-31"
  },
  "flood_concern_thresholds": {
    "HIGH": 200.0,
    "MEDIUM": 100.0,
    "LOW": 50.0
  },
  "limitations": [
    "No ML models implemented (statistical baselines only)",
    "No flood labels available for supervised learning",
    "No river level data integrated",
    "Reanalysis data (not ground measurements)",
    "Single coordinate does not represent 4.8 km² area",
    "No spatial prediction capabilities"
  ],
  "scientific_integrity": {
    "provider_forecast_distinction": "Open-Meteo forecast is provider forecast, not our model",
    "rainfall_vs_flood": "Rainfall prediction is NOT flood prediction",
    "no_flood_probability": "No flood probability without flood-labeled data",
    "no_fabricated_data": "No fabricated observations or training records"
  },
  "timestamp": "ISO-8601 timestamp"
}
```

**Test Status:** PASS

---

## Root Endpoint

### Root

**Endpoint:** `GET /`

**Purpose:** Root endpoint with all module endpoints

**Request:** None

**Response Structure:**
```json
{
  "message": "PARALLAX-URBAN Backend - ...",
  "status": "Project foundation established with ...",
  "version": "0.1.0",
  "weather_endpoints": { ... },
  "flood_endpoints": { ... },
  "traffic_endpoints": { ... },
  "parking_endpoints": { ... },
  "events_endpoints": { ... },
  "osm_endpoints": { ... },
  "prediction_endpoints": { ... }
}
```

**Test Status:** PASS

---

## Health Endpoint

### Health Check

**Endpoint:** `GET /health`

**Purpose:** Health check endpoint

**Request:** None

**Response Structure:**
```json
{
  "status": "healthy"
}
```

**Test Status:** PASS

---

## Error Handling

All endpoints return HTTP 500 on errors with detail message:

```json
{
  "detail": "Error message"
}
```

---

## API Flow Diagram

```mermaid
graph LR
    FE[Frontend] --> API[FastAPI]
    API --> WS[Weather Service]
    API --> FS[Flood Service]
    API --> TS[Traffic Service]
    API --> PS[Parking Service]
    API --> ES[Event Service]
    API --> OS[OSM Service]
    API --> PDS[Prediction Service]
    
    WS --> DATA[data/processed/weather]
    OS --> DATA
    PDS --> DATA
    ES --> DATA
    
    API --> FE
```

---

**API Reference Status:** Complete - All 40 endpoints documented based on actual implementation.

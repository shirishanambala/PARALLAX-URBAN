# PARALLAX-URBAN: System Architecture

**Project:** AI-Driven Counterfactual Digital Twin for Urban Decision Intelligence  
**Date:** 2026-12-03  

---

## Overview

PARALLAX-URBAN is a full-stack web application with a FastAPI backend and React + TypeScript frontend. The system integrates multiple urban data sources through a file-based data storage approach.

## High-Level Architecture

```mermaid
graph TB
    subgraph "External Data Sources"
        OSM[OpenStreetMap]
        OMM[Open-Meteo]
        APSDMA[APSDMA]
        CWC[CWC]
        NTR[NTR Police]
        News[News Reports]
    end
    
    subgraph "Data Layer"
        RAW[data/raw]
        PROC[data/processed]
        INVENTORY[Dataset Inventory]
    end
    
    subgraph "Backend Services"
        WS[Weather Service]
        FS[Flood Service]
        TS[Traffic Service]
        PS[Parking Service]
        ES[Event Service]
        OS[OSM Service]
        PDS[Prediction Service]
    end
    
    subgraph "API Layer"
        WR[Weather Routes]
        FR[Flood Routes]
        TR[Traffic Routes]
        PR[Parking Routes]
        ER[Event Routes]
        OR[OSM Routes]
        PRD[Prediction Routes]
    end
    
    subgraph "Frontend"
        APP[React App]
        WEATHER[Weather Page]
        FLOOD[Flood Page]
        TRAFFIC[Traffic Page]
        PARKING[Parking Page]
        EVENTS[Events Page]
        PRED[Prediction Page]
        TWIN[Digital Twin]
    end
    
    OSM --> RAW
    OMM --> RAW
    News --> PROC
    
    RAW --> PROC
    PROC --> INVENTORY
    
    PROC --> WS
    PROC --> FS
    PROC --> TS
    PROC --> PS
    PROC --> ES
    PROC --> OS
    PROC --> PDS
    
    WS --> WR
    FS --> FR
    TS --> TR
    PS --> PR
    ES --> ER
    OS --> OR
    PDS --> PRD
    
    WR --> APP
    FR --> APP
    TR --> APP
    PR --> APP
    ER --> APP
    OR --> APP
    PRD --> APP
    
    APP --> WEATHER
    APP --> FLOOD
    APP --> TRAFFIC
    APP --> PARKING
    APP --> EVENTS
    APP --> PRED
    APP --> TWIN
    
    style INVENTORY fill:#f9f,stroke:#333,stroke-width:2px
    style APP fill:#bbf,stroke:#333,stroke-width:2px
    style TWIN fill:#bfb,stroke:#333,stroke-width:2px
```

**Legend:**
- Solid lines: Implemented connections
- Dashed lines: Planned connections (not shown in this diagram)
- Colored nodes: Key components

## Backend Architecture

### Service Layer Pattern

The backend follows a service layer pattern where business logic is encapsulated in service classes:

```
backend/app/
├── services/
│   ├── weather_service.py       # Weather data from Open-Meteo
│   ├── flood_service.py          # Flood data from APSDMA/CWC
│   ├── traffic_service.py        # Traffic data from OSM
│   ├── parking_service.py        # Parking data from government sources
│   ├── event_service.py          # Event data from news reports
│   ├── osm_service.py            # OSM data processing
│   └── prediction_service.py     # Rainfall prediction models
├── routes/
│   ├── weather.py                # Weather API endpoints
│   ├── flood.py                  # Flood API endpoints
│   ├── traffic.py                # Traffic API endpoints
│   ├── parking.py                # Parking API endpoints
│   ├── events.py                 # Event API endpoints
│   ├── osm.py                    # OSM API endpoints
│   └── prediction.py             # Prediction API endpoints
└── main.py                       # FastAPI application entry point
```

### Service Responsibilities

| Service | Responsibility | Data Source | API Endpoints |
|---------|---------------|-------------|---------------|
| WeatherService | Fetch current, forecast, historical weather | Open-Meteo API | 3 |
| FloodService | Provide flood information and data sources | APSDMA, CWC | 8 |
| TrafficService | Provide road network and traffic data | OSM, NTR Police | 5 |
| ParkingService | Provide parking information | Government sources | 7 |
| EventService | Manage event data | News reports | 6 |
| OSMService | Process and serve OSM data | OSM PBF | 4 |
| PredictionService | Run rainfall prediction models | Historical rainfall CSV | 7 |

### Route Organization

Each route module follows the same pattern:

```python
from fastapi import APIRouter
from ..services.module_service import ModuleService

router = APIRouter(prefix="/api/module", tags=["module"])
service = ModuleService()

@router.get("/endpoint")
async def get_endpoint():
    result = service.get_data()
    return result
```

### Data Flow

```mermaid
sequenceDiagram
    participant FE as Frontend
    participant API as FastAPI
    participant S as Service
    participant D as Data Files
    
    FE->>API: GET /api/weather/current
    API->>S: service.get_current_weather()
    S->>D: Load weather CSV
    D-->>S: Return data
    S->>API: Return processed data
    API-->>FE: JSON response
```

## Frontend Architecture

### Component Structure

```
frontend/src/
├── api/
│   ├── client.ts           # HTTP client configuration
│   └── endpoints.ts        # API endpoint definitions
├── components/
│   ├── Layout.tsx          # Main layout with sidebar
│   ├── Icon.tsx            # Icon component
│   ├── MapView.tsx         # Reusable map component
│   └── ui.tsx              # UI components
├── hooks/
│   ├── useApi.ts           # Custom hook for API calls
│   └── useOsmData.ts       # Custom hook for OSM data
├── lib/
│   └── geo.ts              # Geospatial utilities
├── pages/
│   ├── Overview.tsx        # Overview page
│   ├── Weather.tsx         # Weather dashboard
│   ├── Flood.tsx           # Flood dashboard
│   ├── Traffic.tsx         # Traffic dashboard
│   ├── Parking.tsx         # Parking dashboard
│   ├── Events.tsx          # Events dashboard
│   ├── Prediction.tsx      # Prediction dashboard
│   ├── DigitalTwin.tsx     # GIS map
│   └── Planned.tsx         # Placeholder pages
├── types/
│   └── api.ts              # TypeScript type definitions
├── config.ts               # Application configuration
├── main.tsx                # Application entry point
└── index.css               # Global styles
```

### Navigation Pattern

The application uses hash-based routing with a sidebar navigation:

```typescript
type PageId = 'overview' | 'weather' | 'flood' | 'traffic' | 'parking' | 'events' | 'prediction' | 'twin' | 'scenario' | 'risk'

const NAV = [
  { id: 'overview', label: 'Overview', icon: 'overview', group: 'monitor' },
  { id: 'weather', label: 'Weather Intelligence', icon: 'weather', group: 'monitor' },
  { id: 'flood', label: 'Flood Monitoring', icon: 'flood', group: 'monitor' },
  { id: 'traffic', label: 'Traffic Intelligence', icon: 'traffic', group: 'monitor' },
  { id: 'parking', label: 'Smart Parking', icon: 'parking', group: 'monitor' },
  { id: 'events', label: 'Events & Incidents', icon: 'events', group: 'monitor' },
  { id: 'prediction', label: 'Rainfall Prediction', icon: 'chart', group: 'monitor' },
  { id: 'twin', label: 'Digital Twin GIS', icon: 'map', group: 'analyse' },
  { id: 'scenario', label: 'Scenario Analysis', icon: 'scenario', group: 'analyse' },
  { id: 'risk', label: 'Risk & Decision Support', icon: 'risk', group: 'analyse' }
]
```

### API Communication Pattern

```typescript
// api/endpoints.ts
export const api = {
  weather: {
    current: () => fetch(`${API_BASE}/api/weather/current`),
    forecast: () => fetch(`${API_BASE}/api/weather/forecast`),
    historical: () => fetch(`${API_BASE}/api/weather/historical`)
  },
  // ... other modules
}

// hooks/useApi.ts
export function useApi<T>(url: string) {
  const [data, setData] = useState<T | null>(null)
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState<string | null>(null)
  
  useEffect(() => {
    fetch(url)
      .then(res => res.json())
      .then(setData)
      .catch(setError)
      .finally(() => setLoading(false))
  }, [url])
  
  return { data, loading, error }
}
```

## Data Architecture

### File-Based Storage

Since no database is implemented, data is stored in files:

```
data/
├── raw/           # Original API responses and raw data
├── processed/     # Cleaned and processed datasets
└── synthetic/     # Placeholder for synthetic data (empty)
```

### Data Provenance Tracking

Each data file has associated metadata:

```json
{
  "dataset_name": "Ajit Singh Nagar Daily Precipitation",
  "source_provider": "Open-Meteo (ERA5/ERA5-Land reanalysis)",
  "source_url": "https://archive-api.open-meteo.com/v1/archive",
  "collection_timestamp": "2024-08-31T00:00:00Z to 2024-12-31T23:59:59Z",
  "retrieval_timestamp": "2026-11-16T00:00:00Z",
  "geographic_coverage": { ... },
  "temporal_coverage": { ... },
  "fields": [ ... ],
  "provenance_category": "external_benchmark",
  "license": { ... },
  "processing_steps": [ ... ],
  "known_limitations": [ ... ]
}
```

### Dataset Preservation

`data/DATASET_PRESERVATION_INVENTORY.json` tracks all datasets with checksums.

## GIS Architecture

### Map Implementation

**Library:** Leaflet + React-Leaflet

**Map Configuration:**
```typescript
<MapContainer
  center={[16.5394512, 80.6404977]}  // Ajit Singh Nagar center
  zoom={14}
  style={{ height: '100%', width: '100%' }}
>
  <TileLayer
    url="https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png"
    attribution='&copy; OpenStreetMap contributors'
  />
  <LayersControl position="topright">
    <Overlay name="Roads">
      <GeoJSON data={roadsData} style={roadStyle} />
    </Overlay>
    <Overlay name="Buildings">
      <GeoJSON data={buildingsData} style={buildingStyle} />
    </Overlay>
    <Overlay name="Points">
      <GeoJSON data={pointsData} pointToLayer={pointToLayer} />
    </Overlay>
  </LayersControl>
</MapContainer>
```

### Layer Architecture

```mermaid
graph TB
    subgraph "Map Layers"
        TILE[OSM Base Tiles]
        ROADS[Roads Layer]
        BUILDINGS[Buildings Layer]
        POINTS[Points Layer]
        EVENTS[Events Layer - Planned]
    end
    
    subgraph "Data Sources"
        OSM_ROADS[OSM Lines GeoJSON]
        OSM_BUILDINGS[OSM Multipolygons GeoJSON]
        OSM_POINTS[OSM Points GeoJSON]
        EVENT_DATA[Events JSON]
    end
    
    TILE --> MAP
    OSM_ROADS --> ROADS
    OSM_BUILDINGS --> BUILDINGS
    OSM_POINTS --> POINTS
    EVENT_DATA --> EVENTS
    
    ROADS --> MAP
    BUILDINGS --> MAP
    POINTS --> MAP
    EVENTS --> MAP
```

### Coordinate System

**CRS:** CRS84 (WGS84, EPSG:4326)

**Coordinate Reference:**
- **Format:** Latitude, Longitude (decimal degrees)
- **Center:** 16.5394512°N, 80.6404977°E
- **Bounding Box:**
  - min_lon: 80.6304977
  - min_lat: 16.5294512
  - max_lon: 80.6504977
  - max_lat: 16.5494512

## Prediction Architecture

### Model Architecture

```mermaid
graph TB
    subgraph "Input Data"
        HIST[Historical Rainfall CSV]
        CURRENT[Current Weather]
    end
    
    subgraph "Prediction Models"
        PERSIST[Persistence Baseline]
        MA[Moving Average]
        CONCERN[Flood Concern Indicator]
    end
    
    subgraph "Output"
        PRED[Prediction Response]
        EVAL[Evaluation Metrics]
    end
    
    HIST --> PERSIST
    HIST --> MA
    CURRENT --> CONCERN
    
    PERSIST --> PRED
    MA --> PRED
    CONCERN --> PRED
    
    HIST --> EVAL
    PERSIST --> EVAL
    MA --> EVAL
```

### Model Types

**Statistical Baselines:**
- Persistence: tomorrow = today
- Moving Average: tomorrow = mean(last N days)

**Rule-Based Indicator:**
- Flood Concern: threshold-based (HIGH >200mm, MEDIUM >100mm, LOW >50mm)

**NOT Implemented:**
- ML models (no training data)
- Spatial prediction (no spatial labels)
- Flood prediction (no flood labels)

## Integration Architecture

### Module Integration

```mermaid
graph LR
    subgraph "Implemented Integrations"
        W[Weather] --> P[Prediction]
        E[Events] --> T[Traffic]
        E --> PA[Parking]
        OSM[OSM] --> T
        OSM --> PA
        OSM --> DT[Digital Twin]
    end
    
    subgraph "Planned Integrations"
        P --> CE[Counterfactual Engine]
        T --> CE
        PA --> CE
        DT --> CE
        CE --> MR[Multi-Risk Analysis]
    end
```

### Data Flow

**Implemented:**
1. Weather → Rainfall → Prediction (Phase 6B)
2. Events → Documented road closures → Traffic impact (documentation only)
3. Events → Documented parking arrangements → Parking (documentation only)
4. OSM → Roads/buildings/points → GIS base map (Phase 5)

**Planned:**
1. Prediction → Future rainfall → Counterfactual scenarios
2. Traffic/Parking → Future predictions → Counterfactual scenarios
3. Counterfactual → Scenario comparison → Decision support

## Security and CORS

### CORS Configuration

```python
app.add_middleware(
    CORSMiddleware,
    allow_origin_regex=r"^https?://(localhost|127\.0\.0\.1)(:\d+)?$",
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
```

### Data Security

- No API keys stored in code
- No user authentication implemented
- No sensitive data processed
- Public data sources only

## Error Handling

### Backend Error Handling

```python
try:
    result = service.get_data()
    return result
except Exception as e:
    raise HTTPException(status_code=500, detail=str(e))
```

### Frontend Error Handling

```typescript
const { data, loading, error } = useApi(url)

if (error) {
  return <div className="error">{error}</div>
}
```

## Performance Optimization

### Response Compression

```python
app.add_middleware(GZipMiddleware, minimum_size=1024)
```

### Lazy Loading

- Frontend uses hash-based routing
- Map layers loaded on demand
- API calls triggered by user interaction

## Scalability Considerations

### Current Limitations

- File-based storage (not database)
- No caching layer
- No CDN for static assets
- Single-server deployment

### Future Improvements

- PostgreSQL + PostGIS for spatial data
- Redis for caching
- CDN for static assets
- Load balancing for API

## Deployment Architecture

### Development Environment

```
Developer Machine
├── Backend: Uvicorn (http://127.0.0.1:8000)
└── Frontend: Vite Dev Server (http://localhost:5173)
```

### Production Build

```
Frontend Build
├── npm run build
├── Output: dist/
└── Files: index.html, CSS bundle, JS bundle
```

### Database Status

**Not Implemented**
- No PostgreSQL
- No PostGIS
- No SQLite
- File-based storage only

## Monitoring and Logging

### Current Status

- No application logging implemented
- No error tracking
- No performance monitoring
- No uptime monitoring

### Data Preservation

- Dataset inventory with checksums
- Metadata tracking for all data sources
- Manual data preservation process

---

**Architecture Status:** Documented based on actual implementation. All diagrams reflect current state, not planned features.

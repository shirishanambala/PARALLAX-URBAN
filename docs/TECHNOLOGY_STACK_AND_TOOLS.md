# PARALLAX-URBAN: Technology Stack and Tools

**Project:** AI-Driven Counterfactual Digital Twin for Urban Decision Intelligence  
**Date:** 2026-12-03  

---

## Complete Technology Inventory

### Frontend Technologies

| Technology | Version | Purpose | Module Using | Installed |
|-------------|---------|---------|--------------|----------|
| React | 19.2.8 | UI component library | All pages | Yes |
| TypeScript | 6.0.2 | Type-safe JavaScript | All pages | Yes |
| Vite | 8.3.0 | Build tool and dev server | Build process | Yes |
| Leaflet | 1.9.4 | Open-source mapping library | Digital Twin | Yes |
| React-Leaflet | 5.0.0 | React wrapper for Leaflet | Digital Twin | Yes |
| @types/leaflet | 1.9.23 | TypeScript definitions for Leaflet | Digital Twin | Yes |
| @types/react | 19.2.18 | TypeScript definitions for React | All pages | Yes |
| @types/react-dom | 19.2.7 | TypeScript definitions for React DOM | All pages | Yes |
| @types/node | 24.13.3 | TypeScript definitions for Node | Build process | Yes |
| @vitejs/plugin-react | 6.1.1 | Vite plugin for React | Build process | Yes |
| oxlint | 1.81.0 | Fast JavaScript linter | Build process | Yes |

### Backend Technologies

| Technology | Version | Purpose | Module Using | Installed |
|-------------|---------|---------|--------------|----------|
| Python | 3.13.3 | Programming language | All backend | Yes |
| FastAPI | 0.115.0+ | Web framework for API | All routes | Yes |
| Uvicorn | 0.32.0+ | ASGI server | Server startup | Yes |
| Pydantic | 2.9.0+ | Data validation and settings | All services | Yes |
| Pydantic Settings | 2.6.0+ | Configuration management | Config (future) | Yes |
| SQLAlchemy | 2.0.35+ | Database ORM (future use) | Models (placeholder) | Yes |
| Alembic | 1.13.0+ | Database migrations (future use) | Migrations (placeholder) | Yes |
| pathlib2 | 2.3.7+ | Cross-platform path handling | All services | Yes |
| httpx | 0.27.0+ | Async HTTP client | Weather service | Yes |
| pandas | 2.2.3+ | Data manipulation and analysis | Weather, Prediction | Yes |
| numpy | 2.3.0+ | Numerical computing | Prediction | Yes |
| geopandas | 1.2.0+ | Geospatial data processing | OSM, Traffic | Yes |
| shapely | 2.0.6+ | Geometric operations | Traffic (OSM length) | Yes |
| pyogrio | 0.13.0+ | Fast GeoJSON I/O | Indirect (geopandas) | Yes |
| pyproj | 3.7.0+ | Coordinate transformations | Indirect (geopandas) | Yes |

### Geospatial Technologies

| Technology | Version | Purpose | Module Using | Status |
|-------------|---------|---------|--------------|--------|
| Leaflet | 1.9.4 | Mapping library | Digital Twin | Implemented |
| React-Leaflet | 5.0.0 | React wrapper for Leaflet | Digital Twin | Implemented |
| OpenStreetMap | Latest | Map data and tiles | All modules | Implemented |
| GeoJSON | Specification | Geospatial data format | OSM, Digital Twin | Implemented |
| CRS84 / WGS84 | EPSG:4326 | Coordinate reference system | All spatial data | Implemented |
| OSM PBF | Latest | OSM binary format | Raw data | Implemented |

### External Data Sources

| Source | Type | Access Method | Module Using | Status |
|--------|------|---------------|--------------|--------|
| Open-Meteo Current | API | HTTP GET | Weather | Implemented |
| Open-Meteo Forecast | API | HTTP GET | Weather | Implemented |
| Open-Meteo Historical | API | HTTP GET | Weather | Implemented |
| OpenStreetMap | PBF/GeoJSON | Download/Process | OSM, Traffic, Digital Twin | Implemented |
| APSDMA FeatureServer | API | HTTP GET (not used) | Flood | Investigated only |
| CWC Flood Dashboard | Manual | Manual download | Flood | Investigated only |
| NTR Police | Manual | Manual dashboard | Traffic | Investigated only |
| ASTraM App | Mobile App | Mobile app only | Parking, Traffic | Investigated only |
| Google Maps | API | Paid subscription | Traffic | Investigated only |
| Mappls | API | Paid subscription | Traffic | Investigated only |
| TomTom | API | Paid subscription | Traffic | Investigated only |
| HERE | API | Paid subscription | Traffic | Investigated only |
| ParkingRhino | API | Paid subscription | Parking | Investigated only |
| Parking Intelligence | API | Paid subscription | Parking | Investigated only |

### Development Tools

| Tool | Purpose | Usage | Status |
|------|---------|-------|--------|
| Devin AI Coding Agent | AI-assisted development | Code generation, debugging | Used throughout project |
| Git (implied) | Version control | Project history | Not confirmed as used |
| VS Code | Code editor | Frontend improvements | Used (reported by user) |
| PowerShell | Shell execution | Windows commands | Used for backend execution |
| npm | Package manager | Frontend dependencies | Used |
| pip | Package manager | Backend dependencies | Used |
| Python venv | Virtual environment | Backend isolation | Used |

### Build and Testing Tools

| Tool | Purpose | Status |
|------|---------|--------|
| Vite Build | Production build | Implemented |
| TypeScript Compiler | Type checking | Implemented |
| oxlint | Linting | Configured |
| Uvicorn | ASGI server | Used for backend |
| No test framework | Unit testing | Not implemented |
| No test runner | Integration testing | Not implemented |

### Data Tools

| Tool | Purpose | Status |
|------|---------|--------|
| pandas | CSV processing | Implemented |
| geopandas | GeoJSON processing | Implemented |
| Dataset Preservation Inventory | Checksum tracking | Implemented |
| Metadata JSON files | Provenance tracking | Implemented |

---

## Technology Usage by Module

### Weather Module

**Frontend:**
- React (component rendering)
- TypeScript (type safety)
- Vite (build)

**Backend:**
- FastAPI (API endpoints)
- httpx (API calls to Open-Meteo)
- pandas (CSV processing)

**Data Sources:**
- Open-Meteo Current API
- Open-Meteo Forecast API
- Open-Meteo Historical API

### Flood Module

**Frontend:**
- React, TypeScript, Vite

**Backend:**
- FastAPI (API endpoints)
- httpx (investigated for APSDMA)
- No flood data downloaded

**Data Sources:**
- APSDMA FeatureServer (investigated only)
- CWC Dashboard (investigated only)

### Traffic Module

**Frontend:**
- React, TypeScript, Vite

**Backend:**
- FastAPI (API endpoints)
- geopandas (OSM GeoJSON processing)
- shapely (length calculations)
- pandas (data analysis)

**Data Sources:**
- OpenStreetMap (OSM PBF, GeoJSON)
- NTR Police (investigated only)
- Commercial APIs (investigated only)

### Parking Module

**Frontend:**
- React, TypeScript, Vite

**Backend:**
- FastAPI (API endpoints)
- geopandas (OSM point audit)

**Data Sources:**
- OpenStreetMap (point audit)
- NTR Police (investigated only)
- ASTraM (investigated only)
- Commercial APIs (investigated only)

### Events Module

**Frontend:**
- React, TypeScript, Vite

**Backend:**
- FastAPI (API endpoints)
- json (event data storage)

**Data Sources:**
- News reports (The Hindu, The Hans India, Deccan Chronicle, Times of India)

### Digital Twin Module

**Frontend:**
- React, TypeScript, Vite
- Leaflet (mapping)
- React-Leaflet (React wrapper)
- OpenStreetMap (tiles)

**Backend:**
- FastAPI (API endpoints)
- geopandas (GeoJSON serving)

**Data Sources:**
- OpenStreetMap (tiles, GeoJSON)

### Prediction Module

**Frontend:**
- React, TypeScript, Vite

**Backend:**
- FastAPI (API endpoints)
- pandas (time-series processing)
- numpy (statistical calculations)

**Data Sources:**
- Historical rainfall CSV (Open-Meteo derived)

---

## Development Environment

### Backend Environment

**Python Version:** 3.13.3

**Virtual Environment:** `.venv/`

**Installation Directory:** `backend/`

**Startup Command:**
```bash
cd backend
.venv\Scripts\Activate.ps1
python -m uvicorn main:app --host 127.0.0.1 --port 8000
```

**Server URL:** http://127.0.0.1:8000

### Frontend Environment

**Node Version:** Not specified (npm used)

**Package Manager:** npm

**Installation Directory:** `frontend/`

**Startup Command:**
```bash
cd frontend
npm run dev
```

**Dev Server URL:** http://localhost:5173

**Build Command:**
```bash
npm run build
```

**Build Output:** `dist/`

---

## Database and Infrastructure

### Current Status: No Database

**PostgreSQL:** Not installed
**PostGIS:** Not installed
**SQLite:** Not installed
**Docker:** Not used

**Current Storage:** File-based (CSV, JSON, GeoJSON)

**Future Plan:** PostgreSQL + PostGIS (SQLAlchemy and Alembic installed for future use)

---

## Why Each Technology Was Used

### React 19
- Modern, component-based UI framework
- Large ecosystem and community support
- Type-safe with TypeScript
- Fast development with hooks

### TypeScript
- Type safety prevents bugs
- Better IDE support
- Self-documenting code
- Easier refactoring

### Vite
- Fast development server
- Optimized production builds
- Modern module resolution
- Hot module replacement

### Leaflet
- Open-source and free
- No API key required
- Works well with OSM
- Lightweight (~40KB)
- Good community support

### React-Leaflet
- React wrapper for Leaflet
- Easy integration with React components
- Type-safe with TypeScript

### FastAPI
- Modern Python web framework
- Automatic API documentation (Swagger)
- Type hints for validation
- Async support
- Fast performance

### Pydantic
- Data validation
- Automatic schema generation
- Type safety
- Settings management

### pandas
- Data manipulation and analysis
- CSV processing
- Time-series operations
- Statistical calculations

### geopandas
- Geospatial data processing
- GeoJSON I/O
- Spatial operations
- Coordinate transformations

### shapely
- Geometric operations
- Distance calculations
- Spatial analysis

### Open-Meteo
- Free weather API
- No API key required
- Historical data available
- Global coverage

### OpenStreetMap
- Free map data
- Community-maintained
- Comprehensive coverage
- No API key required

---

## Tools Investigated But Not Integrated

### Paid APIs
- Google Maps Platform - Traffic data (paid)
- Mappls (MapmyIndia) - Traffic and parking (paid)
- TomTom Traffic API - Traffic data (paid)
- HERE Traffic API - Traffic data (paid)
- ParkingRhino - Parking data (paid)
- Parking Intelligence API - Parking data (paid)

**Reason not integrated:** Requires paid subscription, no budget allocated

### Government APIs
- NTR Police Traffic Updates - Manual dashboard only (no API)
- ASTraM Citizen App - Mobile app only (no API)
- CWC Flood Dashboard - Manual download only (no API)

**Reason not integrated:** No public API access

### Databases
- PostgreSQL - Not installed
- PostGIS - Not installed
- SQLite - Not installed

**Reason not integrated:** File-based storage sufficient for current scope

### Docker
- Not used

**Reason not integrated:** Single-machine deployment sufficient

---

## Technology Dependencies

### Frontend Dependency Tree

```
react
├── react-dom
├── @types/react
├── @types/react-dom
└── @types/node

leaflet
└── @types/leaflet

react-leaflet (depends on react, leaflet)

vite
├── @vitejs/plugin-react
└── typescript

oxlint (standalone)
```

### Backend Dependency Tree

```
fastapi
├── pydantic
└── pydantic-settings

uvicorn[standard]
├── uvicorn
└── uvloop, httptools, etc.

sqlalchemy
└── alembic

httpx (standalone)

pandas
└── numpy

geopandas
├── shapely
├── pyproj
└── pyogrio

pathlib2 (standalone)
```

---

## Version Compatibility

### Frontend Compatibility

- React 19.2.8 is compatible with TypeScript 6.0.2
- React-Leaflet 5.0.0 is compatible with React 19
- Leaflet 1.9.4 is compatible with React-Leaflet 5.0.0
- Vite 8.3.0 is compatible with React 19 and TypeScript 6

### Backend Compatibility

- Python 3.13.3 is compatible with all installed packages
- FastAPI 0.115.0+ is compatible with Python 3.13
- Pydantic 2.9.0+ is compatible with FastAPI 0.115.0+
- pandas 2.2.3+ is compatible with Python 3.13
- geopandas 1.2.0+ is compatible with pandas 2.2.3+

---

## Security Considerations

### Current Security Measures

- CORS configured for localhost only
- No API keys stored in code
- No user authentication (not required)
- No sensitive data processed
- Public data sources only

### Future Security Needs

- User authentication (if multi-user access needed)
- API key management (if paid APIs adopted)
- Rate limiting (if public API exposed)
- HTTPS (if deployed to production)

---

## Performance Considerations

### Backend Performance

- FastAPI: Fast async framework
- httpx: Async HTTP client
- GZip middleware: Compresses large GeoJSON responses
- File-based storage: May become bottleneck with large datasets

### Frontend Performance

- Vite: Fast HMR and optimized builds
- Leaflet: Lightweight (~40KB)
- Code splitting: Not implemented (single bundle)
- Lazy loading: Not implemented

### Optimization Opportunities

- Add caching layer (Redis)
- Implement database for data storage
- Add CDN for static assets
- Implement code splitting

---

## Maintenance and Updates

### Dependency Updates

**Frontend:**
- npm update for security patches
- Follow React and TypeScript release notes

**Backend:**
- pip install --upgrade for security patches
- Follow FastAPI and Pydantic release notes

### Data Updates

**Automatic:**
- Weather data (API calls on demand)

**Manual:**
- OSM data (periodic updates)
- Event data (manual updates)
- Historical rainfall (periodic API calls)

---

**Technology Stack Status:** Documented based on actual package.json and requirements.txt versions.

> **Updated edition:** the four-manager platform with authentication, shared intelligence and what-if scenarios is described in [`START_HERE.md`](START_HERE.md). The text below is the original project README, kept unchanged.

# PARALLAX-URBAN

**AI-Driven Counterfactual Digital Twin for Urban Decision Intelligence**

---

## Project Objective

PARALLAX-URBAN is an urban digital twin and decision-support application for Vijayawada, Andhra Pradesh, India. The system will combine geospatial urban data, predictive models, and what-if scenario analysis to investigate possible effects of urban changes and events.

### Future Capabilities (Not Yet Implemented)

- Road closures and traffic changes
- Parking demand changes
- Heavy rainfall and potential flood risk
- Waste collection demand
- Building energy demand
- Interactions between multiple urban risks

The system will eventually compare a baseline urban state against a hypothetical scenario and display possible changes through maps, risk layers, explanations, alerts, and decision-support reports.

**Note:** These features are planned for future modules. Module 1 (Project Foundation), Module 2.2.4 (Weather API Integration), Phase 1 (Flood Data Integration), Phase 2 (Traffic Data Acquisition), Phase 3 (Smart Parking Data Acquisition), Phase 4 (Event Integration), Phase 5 (Integrated Urban Digital Twin), and Phase 6B (Rainfall Baseline Prediction) have been implemented.

---

## Target City

**Vijayawada, Andhra Pradesh, India**

---

## Current Development Status

**Module 1: Project Foundation** - COMPLETED

The project foundation has been established with:
- Project directory structure
- Python virtual environment
- Minimal backend dependencies
- Frontend project initialization
- Configuration placeholders
- Documentation

**Module 2.2.4: Weather API Integration** - COMPLETED

Weather data integration has been implemented with:
- Live current weather API (Open-Meteo)
- Weather forecast API (7-day)
- Historical weather API (daily and hourly)
- Backend FastAPI endpoints for weather data
- Frontend React component for weather display
- Data preservation of all existing OSM and weather datasets
- CSV export of historical weather data for analysis

**Phase 1: Flood Data Integration** - COMPLETED

Flood data integration has been implemented with:
- Investigation of CWC, APSDMA, and NRSC/ISRO flood data sources
- Backend flood data service with 8 API endpoints
- Frontend flood monitoring dashboard with 6 tabs
- Integration of existing weather rainfall data
- Data storage structure for flood data
- Documentation of all sources and limitations
- Scientific integrity compliance (no fabricated data)

**Key Findings:**
- Live river level data: Manual dashboard access only (no API)
- Live flood alerts: Manual dashboard access only (no API)
- APSDMA static layers: Available via ArcGIS FeatureServer
- CWC historical data: Available via NWDP CSV download (1961-2025)
- NRSC flood maps: PDF only (not georeferenced)
- Budameru monitoring: Not available (no dedicated gauge)

**Phase 2: Traffic Data Acquisition** - COMPLETED

Traffic data acquisition has been implemented with:
- Investigation of commercial traffic APIs (Google Maps, Mappls, TomTom, HERE)
- Investigation of government traffic sources (NTR Police, ASTraM)
- Investigation of historical traffic datasets
- Investigation of event-related traffic (September 2024 flood)
- Backend traffic data service with 5 API endpoints
- Frontend traffic data dashboard with 5 tabs
- OSM road network analysis (856 road segments, 241.69 km)
- Data storage structure for traffic data
- Documentation of all sources and limitations
- Scientific integrity compliance (no fabricated data)

**Key Findings:**
- Live traffic data: Paid subscription required (no free API available)
- Government traffic: Manual dashboard access only (no API)
- Historical traffic: Limited research datasets available
- OSM road network: Static geometry only (no traffic speed or congestion)
- Event data: Documented from news reports (not real-time)
- September 2024: NH-65 closure for 30 hours due to Munneru river overflow

**Phase 3: Smart Parking Data Acquisition** - COMPLETED

Smart parking data acquisition has been implemented with:
- Investigation of OSM parking audit (zero features found in study area)
- Investigation of government parking sources (NTR Police, ASTraM)
- Investigation of commercial parking APIs (ParkingRhino, Parking Intelligence)
- Investigation of event-related parking (Dasara 2026)
- Backend parking data service with 7 API endpoints
- Frontend parking dashboard with 6 tabs
- Parking data structure specification
- Data storage structure for parking data
- Documentation of all sources and limitations
- Scientific integrity compliance (no fabricated data)

**Key Findings:**
- OSM parking: Zero features found in Ajit Singh Nagar study area
- Government parking: Manual app/dashboard access only (no API)
- Commercial APIs: Paid subscription required (no free tier for India)
- Historical parking: Not publicly available
- ASTraM app: Live parking available via mobile app only (no API)
- Event-specific parking: 40+ designated lots for Dasara (temporary arrangements)

**Phase 4: Event and Incident Integration** - COMPLETED

Event and incident integration has been implemented with:
- Investigation of event sources (public APIs, government feeds, news reports)
- 5 documented historical events from verified news sources
- Backend event data service with 6 API endpoints
- Frontend event dashboard with event status tracking
- Manual event entry support for research purposes
- Data storage structure for events
- Documentation of all sources and limitations
- Scientific integrity compliance (no fabricated data)

**Key Findings:**
- Public event APIs: Not available for Vijayawada
- Government event feeds: Manual dashboard access only (NTR Police website)
- News reports: Verified events from The Hindu, The Hans India, Deccan Chronicle, Times of India
- Documented events: 5 (all historical/completed)
- Event status tracking: Active, completed, upcoming
- Affected roads: Documented where available

**Phase 5: Integrated Urban Digital Twin** - COMPLETED

Integrated urban digital twin has been implemented with:
- Mapping library installation (Leaflet + React-Leaflet)
- OSM data integration (roads: 900, buildings: 9,731, points: 116)
- Backend OSM data service with 4 API endpoints
- Frontend digital twin component with interactive map
- Layer controls (roads, buildings, points, events)
- Feature selection and information panels
- All existing modules integrated into navigation
- Documentation of all layers and limitations
- Scientific integrity compliance (no fabricated data)

**Key Findings:**
- OSM data: Successfully integrated (10,747 total features)
- Map: Interactive with OpenStreetMap tiles, zoom, pan
- Layer controls: Functional toggle for all layers
- Flood layers: Static APSDMA data only (not georeferenced)
- Traffic: No live data (manual dashboard only)
- Parking: Zero features in OSM study area
- Events: Documented events only (event markers not yet added to map)

**Phase 6B: Rainfall Baseline Prediction** - COMPLETED

Rainfall baseline prediction has been implemented with:
- Statistical baseline models (persistence and moving average)
- Historical rainfall data (2022-2024, 1,096 days)
- Backend prediction service with 7 API endpoints
- Frontend prediction dashboard with 4 tabs
- Model evaluation metrics (MAE, RMSE)
- Train/test split (2022-2023 train, 2024 test)
- Flood concern indicator (rule-based, NOT a flood prediction)
- Documentation of models, limitations, and scientific integrity
- No new dependencies required (pandas and numpy sufficient)

**Key Findings:**
- Persistence baseline: MAE 5.57 mm, RMSE 14.82 mm
- Moving average (7-day): MAE 5.60 mm, RMSE 13.87 mm
- Persistence baseline performed slightly better
- No ML models implemented (statistical baselines only)
- No flood labels available for supervised learning
- Reanalysis data (not ground measurements)
- Flood concern indicator is rule-based only (not a flood prediction)

**Status:** Weather, flood, traffic, parking, events, OSM, and rainfall prediction APIs operational. Interactive map with layer controls operational. Rainfall baseline prediction implemented (persistence and moving average models). No traffic prediction, parking prediction, ML models, or counterfactual scenario engine implemented yet.

---

## Planned 12-Module Architecture

1. **User Authentication and Role Management** - Not implemented
2. **Urban Data Integration and Preprocessing** - Partially implemented (weather, flood, traffic, parking, events, OSM)
3. **Urban Digital Twin and GIS Visualization** - Partially implemented (interactive map with OSM layers)
4. **GNN-Based Traffic Analysis** - Not implemented
5. **Smart Parking Prediction** - Not implemented
6. **Flood and Drainage Prediction** - Not implemented
7. **Waste Management Intelligence** - Not implemented
8. **Building Energy Consumption Prediction** - Not implemented
9. **Counterfactual / What-If Scenario Simulator** - Not implemented
10. **Baseline vs Scenario and Multi-Risk Analysis** - Not implemented
11. **Multi-Risk Heatmap and Explainable AI** - Not implemented
12. **Intelligent Alerts, Event Timeline and Decision Support** - Not implemented

**Phase 6: Prediction Modules** - Partially implemented
- Rainfall baseline prediction (Phase 6B): Completed
- Traffic prediction (Phase 6C): Not started
- Parking prediction (Phase 6D): Not started

---

## High-Level Architecture

```
PARALLAX-URBAN/
├── frontend/          # React + TypeScript + Vite (Weather, Flood, Traffic, Parking, Events, Digital Twin components)
├── backend/           # FastAPI + Pydantic (weather, flood, traffic, parking, events, OSM, prediction routes)
├── ai/                # AI/ML models and pipelines (placeholders)
├── database/          # PostgreSQL + PostGIS (not installed)
├── data/              # Raw, processed, and synthetic data (weather, flood, traffic, parking, events, OSM)
├── models/            # Model artifacts (empty)
├── notebooks/         # Jupyter notebooks (empty)
├── reports/           # Generated reports (empty)
├── tests/             # Integration tests (empty)
└── docs/              # Architecture documentation (Phase 0, 1, 2, 3, 4, 5, 6A, 6B)
```

---

## Planned Technology Stack

### AI Stack
- Python 3.13.3
- PyTorch (not installed)
- torchvision (not installed)
- OpenCV (not installed)
- NumPy (not installed)
- Pandas (not installed)
- scikit-learn (not installed)
- Matplotlib (not installed)

### Backend
- Python 3.13.3
- FastAPI 0.143.2 (installed)
- Pydantic 2.14.1 (installed)
- SQLAlchemy 2.1.4 (installed)
- Uvicorn 0.54.0 (installed)

### Database
- PostgreSQL (not installed)
- PostGIS (not installed)

### Frontend
- React (installed)
- TypeScript (installed)
- Vite 8.3.4 (installed)
- Tailwind CSS (not installed)
- Leaflet (installed, ^1.9.4)
- React-Leaflet (installed, ^5.0.0)
- @types/leaflet (installed, ^1.9.23)

---

## Directory Structure

```
PARALLAX-URBAN/
├── frontend/
│   ├── public/
│   ├── src/
│   │   ├── App.tsx
│   │   ├── Weather.tsx
│   │   ├── Flood.tsx
│   │   ├── Traffic.tsx
│   │   ├── Parking.tsx
│   │   ├── Events.tsx
│   │   ├── DigitalTwin.tsx
│   │   └── *.css
│   ├── package.json
│   └── vite.config.ts
├── backend/
│   ├── app/
│   │   ├── api/          # API endpoints (placeholder)
│   │   ├── core/         # Core configuration (placeholder)
│   │   ├── models/       # Database models (placeholder)
│   │   ├── schemas/      # Pydantic schemas (placeholder)
│   │   ├── services/     # Business logic (weather, flood, traffic, parking, events, OSM)
│   │   ├── routes/       # FastAPI routes (weather, flood, traffic, parking, events, OSM)
│   │   └── utils/        # Utilities (placeholder)
│   ├── tests/            # Backend tests (placeholder)
│   ├── main.py           # Entry point (weather, flood, traffic, parking, events, OSM routers)
│   ├── requirements.txt  # Python dependencies
│   └── .venv/            # Virtual environment (not committed)
├── ai/
│   ├── models/           # Trained model artifacts (empty)
│   ├── datasets/         # AI datasets (empty)
│   ├── preprocessing/    # Data preprocessing (placeholder)
│   ├── training/         # Model training (placeholder)
│   ├── evaluation/       # Model evaluation (placeholder)
│   ├── inference/        # Model inference (placeholder)
│   └── visualization/   # AI visualization (placeholder)
├── database/             # Database schemas and migrations (placeholder)
├── data/
│   ├── raw/              # Raw source data (weather, flood, traffic, parking, events, OSM)
│   ├── processed/        # Processed data (weather, flood, traffic, parking, events, OSM)
│   └── synthetic/        # Synthetic data (empty)
├── models/               # Additional model artifacts (empty)
├── notebooks/            # Jupyter notebooks (empty)
├── reports/              # Generated reports (empty)
├── tests/                # Integration tests (empty)
├── docs/                 # Architecture documentation (Phase 0, 1, 2, 3, 4, 5)
├── .env.example          # Environment configuration template
├── .gitignore            # Git ignore rules
└── README.md             # This file
```

---

## Environment Prerequisites

### Required Tools
- **Python 3.13.3** (detected)
- **pip 25.2** (detected)
- **Node.js v24.18.0** (detected)
- **npm 11.16.0** (detected)
- **Git 2.55.0** (detected)

### Optional Tools (Not Required for Module 1)
- **PostgreSQL** (not detected) - Will be installed in future modules
- **Docker** (not detected) - Optional for future deployment
- **VS Code** (detected) - Recommended IDE

---

## Windows PowerShell Setup Commands

### 1. Clone or Navigate to Project
```powershell
cd "C:\Users\namba\OneDrive\Desktop\Parallax major"
```

### 2. Activate Python Virtual Environment
```powershell
& backend\.venv\Scripts\Activate.ps1
```

### 3. Install Backend Dependencies
```powershell
pip install -r backend\requirements.txt
```

### 4. Install Frontend Dependencies
```powershell
cd frontend
npm install
```

### 5. Run Backend (Foundation Check)
```powershell
# Activate virtual environment first
& backend\.venv\Scripts\Activate.ps1
cd backend
python main.py
```

Or using uvicorn directly:
```powershell
& backend\.venv\Scripts\uvicorn.exe main:app --reload
```

### 6. Run Frontend Development Server
```powershell
cd frontend
npm run dev
```

### 7. Access Weather, Flood, Traffic and Parking API Endpoints

With the backend running, the following endpoints are available:

**Weather Endpoints:**
- **Current Weather:** `http://127.0.0.1:8000/api/weather/current`
- **Weather Forecast:** `http://127.0.0.1:8000/api/weather/forecast`
- **Historical Weather:** `http://127.0.0.1:8000/api/weather/historical?start_date=YYYY-MM-DD&end_date=YYYY-MM-DD`

**Flood Endpoints:**
- **Flood Overview:** `http://127.0.0.1:8000/api/flood/overview`
- **Flood Rainfall:** `http://127.0.0.1:8000/api/flood/rainfall`
- **Historical Rainfall:** `http://127.0.0.1:8000/api/flood/rainfall/historical?start_date=YYYY-MM-DD&end_date=YYYY-MM-DD`
- **River Levels:** `http://127.0.0.1:8000/api/flood/river-levels`
- **Flood Alerts:** `http://127.0.0.1:8000/api/flood/alerts`
- **Flood Extent:** `http://127.0.0.1:8000/api/flood/extent`
- **Flood History:** `http://127.0.0.1:8000/api/flood/history`
- **APSDMA Layer:** `http://127.0.0.1:8000/api/flood/apsdma/layer/{layer_id}`

**Traffic Endpoints:**
- **Traffic Overview:** `http://127.0.0.1:8000/api/traffic/overview`
- **Road Network:** `http://127.0.0.1:8000/api/traffic/road-network`
- **Rainfall for Traffic:** `http://127.0.0.1:8000/api/traffic/rainfall`
- **Flood Events:** `http://127.0.0.1:8000/api/traffic/flood-events`
- **Live Status:** `http://127.0.0.1:8000/api/traffic/live-status`

**Parking Endpoints:**
- **Parking Overview:** `http://127.0.0.1:8000/api/parking/overview`
- **Data Structure:** `http://127.0.0.1:8000/api/parking/data-structure`
- **Events:** `http://127.0.0.1:8000/api/parking/events`
- **Rainfall for Parking:** `http://127.0.0.1:8000/api/parking/rainfall`
- **Locations:** `http://127.0.0.1:8000/api/parking/locations`
- **Availability:** `http://127.0.0.1:8000/api/parking/availability`
- **Summary:** `http://127.0.0.1:8000/api/parking/summary`

**Events Endpoints:**
- **All Events:** `http://127.0.0.1:8000/api/events/`
- **Events Overview:** `http://127.0.0.1:8000/api/events/overview`
- **Event Details:** `http://127.0.0.1:8000/api/events/{event_id}`
- **Create Event:** `http://127.0.0.1:8000/api/events/` (POST)
- **Update Event:** `http://127.0.0.1:8000/api/events/{event_id}` (PUT)
- **Delete Event:** `http://127.0.0.1:8000/api/events/{event_id}` (DELETE)

**OSM Endpoints:**
- **OSM Summary:** `http://127.0.0.1:8000/api/osm/summary`
- **OSM Roads:** `http://127.0.0.1:8000/api/osm/roads`
- **OSM Buildings:** `http://127.0.0.1:8000/api/osm/buildings`
- **OSM Points:** `http://127.0.0.1:8000/api/osm/points`

**Prediction Endpoints:**
- **Persistence Baseline:** `http://127.0.0.1:8000/api/prediction/rainfall/persistence`
- **Moving Average:** `http://127.0.0.1:8000/api/prediction/rainfall/moving-average`
- **Flood Concern:** `http://127.0.0.1:8000/api/prediction/rainfall/concern`
- **Persistence Evaluation:** `http://127.0.0.1:8000/api/prediction/evaluation/persistence`
- **Moving Average Evaluation:** `http://127.0.0.1:8000/api/prediction/evaluation/moving-average`
- **Model Comparison:** `http://127.0.0.1:8000/api/prediction/evaluation/comparison`
- **Model Info:** `http://127.0.0.1:8000/api/prediction/models`

The frontend at `http://localhost:5173` displays weather, flood monitoring, traffic data, parking data, events, rainfall prediction, and an integrated map with OSM layers for Ajit Singh Nagar, Vijayawada.

---

## Documentation

Comprehensive project documentation is available in the `docs/` directory:

**Master Documentation:**
- **[PARALLAX_URBAN_MASTER_PROJECT_REPORT.md](docs/PARALLAX_URBAN_MASTER_PROJECT_REPORT.md)** - Complete project report from beginning to current stage
- **[SYSTEM_ARCHITECTURE.md](docs/SYSTEM_ARCHITECTURE.md)** - Technical architecture, components, and data flow diagrams
- **[API_REFERENCE.md](docs/API_REFERENCE.md)** - Complete verified backend endpoint reference (40 endpoints)
- **[TECHNOLOGY_STACK_AND_TOOLS.md](docs/TECHNOLOGY_STACK_AND_TOOLS.md)** - All technologies, versions, tools, and purpose
- **[PROJECT_ROADMAP_AND_REMAINING_WORK.md](docs/PROJECT_ROADMAP_AND_REMAINING_WORK.md)** - Completed, paused, and future phases

**Phase 6 Documentation:**
- **[PHASE_6_DATA_READINESS_REPORT.md](docs/PHASE_6_DATA_READINESS_REPORT.md)** - Data audit and prediction feasibility
- **[PHASE_6B_COMPLETION_REPORT.md](docs/PHASE_6B_COMPLETION_REPORT.md)** - Rainfall baseline prediction implementation report

**Phase-Specific Documentation:**
- **[PHASE_0_PROJECT_AUDIT.md](docs/PHASE_0_PROJECT_AUDIT.md)** - Project audit and dataset preservation
- **[PHASE_1_FLOOD_DATA_INTEGRATION.md](docs/PHASE_1_FLOOD_DATA_INTEGRATION.md)** - Flood data integration
- **[TRAFFIC_DATA_ACQUISITION_AND_INTEGRATION.md](docs/TRAFFIC_DATA_ACQUISITION_AND_INTEGRATION.md)** - Traffic data acquisition
- **[PARKING_DATA_INTEGRATION.md](docs/PARKING_DATA_INTEGRATION.md)** - Parking data integration
- **[EVENT_INCIDENT_INTEGRATION.md](docs/EVENT_INCIDENT_INTEGRATION.md)** - Event and incident integration
- **[INTEGRATED_URBAN_DIGITAL_TWIN.md](docs/INTEGRATED_URBAN_DIGITAL_TWIN.md)** - Integrated urban digital twin

**Data Source Documentation:**
- **[WEATHER_API_INTEGRATION.md](docs/WEATHER_API_INTEGRATION.md)** - Weather API integration
- **[WEATHER_DATA_ACQUISITION.md](docs/WEATHER_DATA_ACQUISITION.md)** - Weather data acquisition
- **[FLOOD_DATA_AVAILABILITY_AUDIT.md](docs/FLOOD_DATA_AVAILABILITY_AUDIT.md)** - Flood data availability audit
- **[FLOOD_DATA_SOURCE_TECHNICAL_VERIFICATION.md](docs/FLOOD_DATA_SOURCE_TECHNICAL_VERIFICATION.md)** - Flood data source verification
- **[FLOOD_MAP_GEOREFERENCING_FEASIBILITY.md](docs/FLOOD_MAP_GEOREFERENCING_FEASIBILITY.md)** - Flood map georeferencing feasibility
- **[AJIT_SINGH_NAGAR_DATA_AVAILABILITY_AUDIT.md](docs/AJIT_SINGH_NAGAR_DATA_AVAILABILITY_AUDIT.md)** - Neighbourhood boundary and data availability
- **[BOUNDARY_AND_DATA_ACCESS_REVIEW.md](docs/BOUNDARY_AND_DATA_ACCESS_REVIEW.md)** - Boundary and data access review
- **[OSM_STUDY_AREA_VALIDATION.md](docs/OSM_STUDY_AREA_VALIDATION.md)** - OSM study area validation
- **[DATA_SOURCE_AND_DATABASE_PLAN.md](docs/DATA_SOURCE_AND_DATABASE_PLAN.md)** - Data source and database plan
- **[DATA_INFRASTRUCTURE_SETUP.md](docs/DATA_INFRASTRUCTURE_SETUP.md)** - Data infrastructure setup
- **[DATA_INFRASTRUCTURE_PREPARATION.md](docs/DATA_INFRASTRUCTURE_PREPARATION.md)** - Data infrastructure preparation
- **[ARCHITECTURE.md](docs/ARCHITECTURE.md)** - Original architecture document

---

## Foundation Sanity Checks

### Backend Dependency Check
```powershell
& backend\.venv\Scripts\python.exe -c "import fastapi; import pydantic; import sqlalchemy; print('All dependencies OK')"
```

### Frontend Check
```powershell
cd frontend
npm run dev
```
Then visit http://localhost:5173

---

## Dataset Policy

PARALLAX-URBAN will distinguish between four types of data:

### 1. Real Data
- Directly measured observations from sensors, surveys, or official records
- Requires source verification and license review

### 2. Reanalysis Data
- Derived from combining multiple sources using statistical methods
- Must document transformation methodology

### 3. Derived Data
- Computed from real data using mathematical operations
- Must preserve provenance information

### 4. Synthetic Data
- Artificially generated for testing or prototyping
- Must be clearly labelled as synthetic

**Current Status:** No datasets have been downloaded or integrated in Module 1.

---

## Planned Implementation Milestones (Four-Week Prototype)

### Week 1: Foundation
- [x] Project structure and environment setup
- [x] Frontend and backend scaffolding
- [ ] Database initialization (PostgreSQL + PostGIS)
- [ ] Basic data pipeline infrastructure

### Week 2: Data Integration
- [ ] Urban data source integration
- [ ] Data preprocessing pipelines
- [ ] Basic GIS visualization setup

### Week 3: AI Models
- [ ] Traffic prediction model
- [ ] Parking demand model
- [ ] Model evaluation and testing

### Week 4: Scenario Engine
- [ ] What-if scenario framework
- [ ] Baseline vs scenario comparison
- [ ] Decision-support reports

---

## Current Limitations

**Module 1 + Module 2.2.4 implementation. The following are NOT implemented:**

- No authentication or user management
- No database tables or data storage (file-based storage only)
- No AI models or predictions
- No GIS visualization or maps
- No scenario simulation or what-if analysis
- No traffic, parking, flood, waste, or energy predictions
- No alerts or decision-support features
- Weather data is model-based reanalysis (ERA5/ERA5-Land), not direct ground measurements
- Weather data alone cannot provide real-time flood monitoring
- Single coordinate does not represent rainfall variation across entire neighbourhood

---

## License

To be determined for the project.

---

## Contact

For project information, refer to the architecture documentation in `docs/`.

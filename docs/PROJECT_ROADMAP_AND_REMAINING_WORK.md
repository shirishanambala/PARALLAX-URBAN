# PARALLAX-URBAN: Project Roadmap and Remaining Work

**Project:** AI-Driven Counterfactual Digital Twin for Urban Decision Intelligence  
**Date:** 2026-12-03  

---

## Project Status Summary

**Completed Phases:**
- Module 1: Project Foundation
- Module 2.2.4: Weather API Integration
- Phase 1: Flood Data Integration
- Phase 2: Traffic Data Acquisition
- Phase 3: Smart Parking Data Acquisition
- Phase 4: Event and Incident Integration
- Phase 5: Integrated Urban Digital Twin
- Phase 6A: Data Audit and Feasibility Report
- Phase 6B: Rainfall Baseline Prediction

**Paused Phases:**
- Phase 6C: Traffic Prediction (Paused - requires data audit)

**Not Started:**
- Phase 6D: Parking Prediction
- Phase 7: Counterfactual Scenario Engine
- Phase 8: Multi-Risk Analysis and Decision Support

---

## Completed Phases

### Module 1: Project Foundation

**Status:** COMPLETE

**Deliverables:**
- Project directory structure
- Python virtual environment
- Backend dependencies (FastAPI, Pydantic, SQLAlchemy, Alembic, httpx, pandas, numpy, geopandas, shapely, pyogrio, pyproj)
- Frontend project initialization (React, TypeScript, Vite)
- Configuration placeholders
- Documentation

**Files Created:**
- backend/ directory structure
- frontend/ directory structure
- data/ directory structure
- backend/requirements.txt
- frontend/package.json
- README.md
- .gitignore
- .env.example

---

### Module 2.2.4: Weather API Integration

**Status:** COMPLETE

**Deliverables:**
- Weather service implementation
- Weather API routes (current, forecast, historical)
- Raw weather data storage
- Processed weather CSV files
- Weather frontend component
- Weather dashboard

**Data:**
- Current weather from Open-Meteo API
- 7-day forecast from Open-Meteo API
- Historical weather from Open-Meteo Archive API
- Historical rainfall CSV (2022-2024, 1,096 days)

**Files Created:**
- backend/app/services/weather_service.py
- backend/app/routes/weather.py
- frontend/src/pages/Weather.tsx
- frontend/src/pages/Weather.css
- data/raw/weather/ (multiple files)
- data/processed/weather/ (CSV files)

---

### Phase 1: Flood Data Integration

**Status:** COMPLETE

**Deliverables:**
- Flood service implementation
- Flood API routes (overview, rainfall, river-levels, alerts, extent, history, APSDMA layer)
- Flood frontend component
- Flood dashboard
- Flood data source investigation

**Data:**
- APSDMA FeatureServer (investigated, not downloaded)
- CWC Flood Dashboard (investigated, not downloaded)
- Historical flood event documentation (September 2024)

**Files Created:**
- backend/app/services/flood_service.py
- backend/app/routes/flood.py
- frontend/src/pages/Flood.tsx
- frontend/src/pages/Flood.css
- docs/FLOOD_DATA_AVAILABILITY_AUDIT.md
- docs/FLOOD_DATA_SOURCE_TECHNICAL_VERIFICATION.md
- docs/FLOOD_MAP_GEOREFERENCING_FEASIBILITY.md
- docs/PHASE_1_FLOOD_DATA_INTEGRATION.md

**Limitations:**
- No local flood data downloaded
- No georeferenced flood layers
- No flood labels for prediction

---

### Phase 2: Traffic Data Acquisition

**Status:** COMPLETE

**Deliverables:**
- Traffic service implementation
- Traffic API routes (overview, road-network, rainfall, flood-events, live-status)
- Traffic frontend component
- Traffic dashboard
- Traffic data source investigation

**Data:**
- OSM road network (900 features, 241.69 km)
- Documented flood-traffic event (September 2024)
- No actual traffic observations

**Files Created:**
- backend/app/services/traffic_service.py
- backend/app/routes/traffic.py
- frontend/src/pages/Traffic.tsx
- frontend/src/pages/Traffic.css
- docs/TRAFFIC_DATA_ACQUISITION_AND_INTEGRATION.md

**Limitations:**
- No live traffic data
- No traffic speed, congestion, or volume
- Static OSM geometry only

---

### Phase 3: Smart Parking Data Acquisition

**Status:** COMPLETE

**Deliverables:**
- Parking service implementation
- Parking API routes (overview, data-structure, events, rainfall, locations, availability, summary)
- Parking frontend component
- Parking dashboard with 6 tabs
- Parking data source investigation

**Data:**
- OSM parking audit (0 features in study area)
- Documented event parking arrangements (Dasara 2026)
- No capacity or occupancy data

**Files Created:**
- backend/app/services/parking_service.py
- backend/app/routes/parking.py
- frontend/src/pages/Parking.tsx
- frontend/src/pages/Parking.css
- docs/PARKING_DATA_INTEGRATION.md

**Limitations:**
- No OSM parking features
- No capacity data
- No occupancy data
- No historical time series

---

### Phase 4: Event and Incident Integration

**Status:** COMPLETE

**Deliverables:**
- Event service implementation
- Event API routes (overview, list, by_id, create, update, delete)
- Event frontend component
- Event dashboard
- Event data (5 documented events)
- Event status tracking

**Data:**
- 5 documented events (festival, public_event, religious, emergency, road_closure)
- All events marked as completed (historical)
- Sources: The Hindu, The Hans India, Deccan Chronicle, Times of India

**Files Created:**
- backend/app/services/event_service.py
- backend/app/routes/events.py
- frontend/src/pages/Events.tsx
- frontend/src/pages/Events.css
- data/processed/events/events.json
- docs/EVENT_INCIDENT_INTEGRATION.md

**Limitations:**
- All events historical
- No source URLs in individual events
- Qualitative attendance estimates

---

### Phase 5: Integrated Urban Digital Twin

**Status:** COMPLETE

**Deliverables:**
- Leaflet + React-Leaflet integration
- OSM data service (roads, buildings, points)
- OSM API routes (roads, buildings, points, summary)
- Digital Twin frontend component
- Interactive map with layer controls
- Feature selection and information panels
- GIS map integration

**Data:**
- OSM roads: 900 features
- OSM buildings: 9,731 features
- OSM points: 116 features
- Total: 10,747 features

**Files Created:**
- backend/app/services/osm_service.py
- backend/app/routes/osm.py
- frontend/src/pages/DigitalTwin.tsx
- frontend/src/pages/DigitalTwin.css
- docs/INTEGRATED_URBAN_DIGITAL_TWIN.md

**Limitations:**
- No spatial flood visualization (not georeferenced)
- No spatial traffic visualization (no data)
- No spatial parking visualization (zero features)
- Event markers not added to map

---

### Phase 6A: Data Audit and Feasibility Report

**Status:** COMPLETE

**Deliverables:**
- Comprehensive data audit
- Data readiness report
- Prediction feasibility assessment
- Model recommendations
- Data gap analysis

**Files Created:**
- docs/PHASE_6_DATA_READINESS_REPORT.md

**Key Findings:**
- Flood/Rainfall: Medium feasibility (3 years data, no flood labels)
- Traffic: Low feasibility (no observed data)
- Parking: Low feasibility (no observed data)

---

### Phase 6B: Rainfall Baseline Prediction

**Status:** COMPLETE

**Deliverables:**
- Prediction service implementation
- Prediction API routes (7 endpoints)
- Persistence baseline model
- Moving average model (7-day window)
- Flood concern indicator (rule-based)
- Model evaluation (MAE, RMSE)
- Prediction frontend dashboard

**Data:**
- Historical rainfall CSV (2022-2024, 1,096 days)
- Training: 2022-2023
- Test: 2024

**Model Results:**
- Persistence: MAE 5.57 mm, RMSE 14.82 mm
- Moving Average: MAE 5.60 mm, RMSE 13.87 mm
- Better model: Persistence baseline

**Files Created:**
- backend/app/services/prediction_service.py
- backend/app/routes/prediction.py
- frontend/src/pages/Prediction.tsx
- frontend/src/pages/Prediction.css
- docs/PHASE_6B_COMPLETION_REPORT.md

**Limitations:**
- No ML models (statistical baselines only)
- No flood labels (cannot implement supervised flood prediction)
- Reanalysis data (not ground measurements)

---

## Paused Phases

### Phase 6C: Traffic Prediction

**Status:** PAUSED

**Reason:** Data audit required before implementation

**What is Required:**
- Complete traffic data audit
- Investigate actual traffic data availability
- Assess prediction feasibility
- Determine if supervised learning is possible

**Current Data Situation:**
- No actual traffic observations
- No traffic speed, congestion, or volume data
- No historical traffic time series
- Static OSM road geometry only

**Potential Approaches:**
- Rule-based estimation (if feasible)
- Manual data collection protocol (if resources available)
- Paid API subscription (if budget available)

**Deliverables (when resumed):**
- Traffic data audit report
- Prediction feasibility assessment
- Data collection protocol (if manual collection)
- Rule-based estimation model (if feasible)
- Traffic prediction API endpoints
- Traffic prediction frontend

**Prerequisites:**
- Complete data audit (requested but not started)
- Approval for data collection or paid API subscription

---

## Not Started Phases

### Phase 6D: Parking Prediction

**Status:** NOT STARTED

**What is Required:**
- Parking data audit
- Capacity and occupancy data collection
- Event parking demand analysis
- Prediction feasibility assessment

**Current Data Situation:**
- No OSM parking features in study area
- No capacity data
- No occupancy data
- No historical time series
- Documented event parking arrangements only

**Potential Approaches:**
- Qualitative demand estimation (event-based)
- Manual capacity/occupancy data collection
- Paid API subscription (if budget available)

**Deliverables:**
- Parking data audit report
- Prediction feasibility assessment
- Data collection protocol
- Qualitative demand estimation model
- Parking prediction API endpoints
- Parking prediction frontend

**Prerequisites:**
- Complete data audit
- Approval for data collection or paid API subscription

---

### Phase 7: Counterfactual Scenario Engine

**Status:** NOT STARTED

**Research Objective:**
Compare baseline urban state against hypothetical scenarios to understand possible outcomes of alternative decisions.

**Intended Functionality:**
- Scenario definition (what-if scenarios)
- Baseline state capture
- Scenario simulation
- Multi-system impact analysis
- Comparison and visualization

**Potential Scenarios:**
- Heavy rainfall vs. normal rainfall
- Road closure vs. no closure
- Event with traffic management vs. without
- Alternative diversion routes
- Parking allocation alternatives
- Different intervention strategies

**Intended Inputs:**
- Weather data (actual or forecast)
- Traffic state (observed or estimated)
- Parking state (observed or estimated)
- Event parameters
- Scenario parameters

**Intended Outputs:**
- System state under scenario
- Comparison metrics (before vs. after)
- Affected systems
- Visualizations (maps, charts)
- Decision support recommendations

**Architecture Requirements:**
- Scenario definition language
- State snapshot mechanism
- Impact propagation model
- Comparison engine
- Visualization layer

**Data Requirements:**
- Baseline state data
- Scenario parameters
- Impact models (traffic, parking, flood)
- Validation data

**Prerequisites:**
- Complete Phase 6B (rainfall prediction)
- Complete Phase 6C (traffic prediction or estimation)
- Complete Phase 6D (parking estimation)
- Scientific validation of impact models

---

### Phase 8: Multi-Risk Analysis and Decision Support

**Status:** NOT STARTED

**Research Objective:**
Assess combined risks across urban systems and provide decision support.

**Intended Functionality:**
- Multi-risk scoring
- Risk aggregation
- Spatial risk mapping
- Decision support recommendations
- Alert prioritization

**Potential Risk Types:**
- Flood risk
- Traffic disruption risk
- Parking shortage risk
- Event crowd management risk
- Combined multi-risk scenarios

**Intended Inputs:**
- Rainfall prediction
- Flood concern indicators
- Traffic estimation
- Parking estimation
- Event parameters
- Scenario parameters

**Intended Outputs:**
- Risk scores (by system, by area)
- Risk maps (heatmaps)
- Risk aggregation
- Decision recommendations
- Alert priorities

**Architecture Requirements:**
- Risk scoring model
- Risk aggregation logic
- Spatial risk mapping
- Decision support engine
- Alert system

**Data Requirements:**
- Risk thresholds
- Vulnerability indices
- Exposure data
- Impact models

**Prerequisites:**
- Complete Phase 7 (Counterfactual Scenario Engine)
- Validation of risk models
- Scientific validation of decision support

---

## Optional Future Extensions

### Potential Module 9: Waste Management Intelligence

**Concept:** Monitor and predict waste collection needs

**Data Requirements:**
- Waste generation rates
- Collection schedules
- Container capacity
- Service routes

**Feasibility:** Low (no data available)

---

### Potential Module 10: Building Energy Consumption Prediction

**Concept:** Predict building energy use

**Data Requirements:**
- Building attributes
- Energy consumption data
- Weather data
- Occupancy data

**Feasibility:** Low (no data available)

---

### Potential Module 11: 3D City Model

**Concept:** Three-dimensional city visualization

**Data Requirements:**
- Building heights
- 3D geometry
- CityGML data

**Feasibility:** Medium (OSM has some building data, but limited)

---

## Implementation Priorities

### High Priority (Before Scenario Engine)

1. **Phase 6C: Traffic Prediction**
   - Data audit
   - Feasibility assessment
   - Rule-based estimation or data collection

2. **Phase 6D: Parking Prediction**
   - Data audit
   - Feasibility assessment
   - Qualitative estimation or data collection

### Medium Priority (Scenario Engine Prerequisites)

3. **Data Collection**
   - Traffic observation data
   - Parking capacity/occupancy data
   - Flood labels for supervised learning

4. **Model Validation**
   - Validate rainfall models beyond 2024
   - Validate rule-based estimations
   - Collect ground truth data

### Low Priority (Future Extensions)

5. **Phase 7: Counterfactual Scenario Engine**
   - Scenario definition
   - Impact modeling
   - Comparison engine

6. **Phase 8: Multi-Risk Analysis**
   - Risk scoring
   - Risk aggregation
   - Decision support

7. **Optional Extensions**
   - Waste management
   - Energy prediction
   - 3D city model

---

## Recommended Next Steps

### Immediate Next Step

**Decision Required:** Phase 6C Traffic Prediction

**Options:**
1. **Proceed with data audit** - Investigate traffic data availability and feasibility
2. **Skip to Phase 6D** - Focus on parking prediction first
3. **Pause prediction modules** - Focus on data collection for both traffic and parking

**Recommendation:** Proceed with Phase 6C data audit to understand what is actually possible for traffic prediction.

### Data Collection Strategy

If prediction modules require actual data:

**Short-term (0-3 months):**
- Manual traffic counts at key locations
- Event traffic observations
- Parking capacity documentation
- Weather-ground station validation

**Medium-term (3-6 months):**
- Partnership with NTR Police for data access
- Partnership with ASTraM for API access
- IoT sensor deployment (if resources available)

**Long-term (6-12 months):**
- Commercial API subscription (if budget approved)
- Municipal data partnerships
- Research collaboration for data access

---

## Timeline Estimates

**Note:** These are rough estimates and not commitments.

### Phase 6C: Traffic Prediction
- Data audit: 1-2 weeks
- Feasibility assessment: 1 week
- Rule-based estimation: 2-3 weeks (if feasible)
- Data collection protocol: 1-2 weeks (if manual collection)
- Total: 1-2 months

### Phase 6D: Parking Prediction
- Data audit: 1-2 weeks
- Feasibility assessment: 1 week
- Qualitative estimation: 2-3 weeks (if feasible)
- Data collection protocol: 1-2 weeks (if manual collection)
- Total: 1-2 months

### Phase 7: Counterfactual Scenario Engine
- Architecture design: 2-3 weeks
- Scenario definition language: 3-4 weeks
- Impact modeling: 4-6 weeks
- Comparison engine: 3-4 weeks
- Visualization: 3-4 weeks
- Validation: 2-3 weeks
- Total: 4-6 months

### Phase 8: Multi-Risk Analysis
- Risk model design: 2-3 weeks
- Risk aggregation: 2-3 weeks
- Spatial mapping: 3-4 weeks
- Decision support: 3-4 weeks
- Validation: 2-3 weeks
- Total: 3-5 months

---

## Resource Requirements

### Computational Resources

**Current:**
- Single machine (development)
- No cloud deployment
- No GPU required (no ML models yet)

**Future (if ML models added):**
- GPU for training (if neural networks)
- Cloud deployment for production
- Scalable infrastructure

### Human Resources

**Current:**
- AI coding agent (Devin)
- Human supervision and direction

**Future (if data collection required):**
- Field observers for traffic counts
- Partnerships with government agencies
- Research collaboration

### Budget Resources

**Current:**
- Free APIs (Open-Meteo, OpenStreetMap)
- No paid subscriptions

**Future (if commercial APIs required):**
- Google Maps Platform budget
- Mappls budget
- Parking API budget
- IoT sensor deployment budget

---

## Scientific Validation Requirements

### Rainfall Prediction
- Beyond 2024 test set
- Cross-validation
- Ground station validation
- Comparison with provider forecasts

### Traffic Estimation
- Comparison with actual observations (if collected)
- Validation of rule-based thresholds
- Expert review of concern indicators

### Parking Estimation
- Comparison with actual observations (if collected)
- Validation of qualitative categories
- Expert review of demand estimates

### Scenario Engine
- Historical scenario validation
- Expert review of scenario outcomes
- Sensitivity analysis
- Uncertainty quantification

### Multi-Risk Analysis
- Historical event validation
- Expert review of risk scores
- Calibration of risk thresholds
- Comparison with actual outcomes

---

## Risk Assessment

### Technical Risks

| Risk | Likelihood | Impact | Mitigation |
|------|------------|-------|------------|
| Data unavailability for traffic/parking | High | High | Investigate early, plan manual collection |
| ML model overfitting | Medium | Medium | Use simple baselines, cross-validation |
| Scientific validation impossible | Medium | High | Document limitations clearly |
| Budget for paid APIs unavailable | High | Medium | Use free sources, manual collection |

### Scientific Risks

| Risk | Likelihood | Impact | Mitigation |
|------|------------|-------|------------|
| No ground truth for validation | High | High | Document as limitation, use alternative validation |
| Reanalysis data limitations | Medium | Medium | Document coordinate offset, grid resolution |
| Rule-based estimates not accurate | Medium | Medium | Clearly label as estimates, not predictions |
| Scenario assumptions unrealistic | Medium | High | Expert review, sensitivity analysis |

---

## Success Criteria

### Phase 6C Success Criteria
- Data audit completed
- Feasibility assessed honestly
- Clear limitations documented
- No fabricated data
- Rule-based estimation implemented (if feasible) OR data collection protocol defined

### Phase 6D Success Criteria
- Data audit completed
- Feasibility assessed honestly
- Clear limitations documented
- No fabricated data
- Qualitative estimation implemented (if feasible) OR data collection protocol defined

### Phase 7 Success Criteria
- Scenario engine implemented
- Scenarios definable
- Impact models documented
- Comparison engine functional
- Visualization working
- Historical validation completed

### Phase 8 Success Criteria
- Risk models implemented
- Risk aggregation functional
- Spatial mapping working
- Decision support recommendations generated
- Historical validation completed

---

## Conclusion

**Current Status:** Phase 6B complete, Phase 6C paused for data audit

**Immediate Decision:** Approve Phase 6C data audit, skip to Phase 6D, or pause prediction modules for data collection

**Critical Path:** Data collection → Traffic prediction → Parking prediction → Scenario engine → Multi-risk analysis

**Overall Timeline:** 12-18 months to complete all phases (assuming data collection and validation)

**Scientific Integrity:** All phases must maintain scientific integrity, document limitations clearly, and avoid fabricating data or results.

---

**Project Roadmap Status:** Documented based on actual implementation and remaining work.

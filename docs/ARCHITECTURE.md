# PARALLAX-URBAN Architecture Documentation

**Module 1: Project Foundation**

---

## Overview

PARALLAX-URBAN is designed as a modular urban digital twin system with separate concerns for frontend, backend, database, and AI components. This document describes the planned architecture and how components will interact.

**Note:** This describes the planned architecture. Only Module 1 (Project Foundation) has been implemented.

---

## Component Responsibilities

### Frontend (React + TypeScript + Vite)

**Responsibilities:**
- User interface and dashboard
- GIS map visualization (Leaflet/React Leaflet)
- Scenario configuration and parameter input
- Visualization of risk layers and predictions
- Display of decision-support reports and alerts

**Planned Implementation:**
- Component-based React architecture
- TypeScript for type safety
- State management for scenario parameters
- API communication with backend via HTTP/REST
- Leaflet for interactive maps
- Tailwind CSS for styling

**Current Status:** Project initialized with Vite. No UI components or GIS visualization implemented.

---

### Backend (FastAPI + Pydantic + SQLAlchemy)

**Responsibilities:**
- REST API endpoints for frontend communication
- Request validation and data serialization
- Business logic orchestration
- Database interaction via ORM
- Integration with AI model inference
- Authentication and authorization (future)
- Scenario engine coordination (future)

**Planned Implementation:**
- FastAPI for high-performance API
- Pydantic for request/response validation
- SQLAlchemy ORM for database operations
- Alembic for database migrations
- CORS configuration for frontend access
- Background task processing for model inference

**Current Status:** Minimal scaffolding with basic entry point. No production APIs implemented.

---

### Database (PostgreSQL + PostGIS)

**Responsibilities:**
- Persistent storage of urban data
- Geospatial data storage and spatial queries
- User and role management (future)
- Scenario and prediction result storage (future)
- Time-series data for historical analysis

**Planned Implementation:**
- PostgreSQL for relational data
- PostGIS extension for geospatial operations
- Spatial indexes for query performance
- Partitioning for large time-series datasets
- Backup and recovery procedures

**Current Status:** Directory created. PostgreSQL and PostGIS not installed or configured.

---

### AI Engine (Python + PyTorch)

**Responsibilities:**
- Training urban prediction models
- Model inference and prediction generation
- Data preprocessing and feature engineering
- Model evaluation and validation
- Visualization of model outputs

**Planned Implementation:**
- PyTorch for deep learning models
- GNN (Graph Neural Networks) for traffic analysis
- Time-series models for demand prediction
- Independent model testing and validation
- Model versioning and artifact management
- Batch and real-time inference pipelines

**Current Status:** Directory structure created. No models trained or deployed.

---

## Component Integration

### AI Model to Backend Integration

**Planned Flow:**
1. AI models are trained independently in the `ai/` directory
2. Trained models are saved with version metadata
3. Backend loads models via the inference pipeline
4. Backend provides REST endpoints that call model inference
5. Model predictions are returned as structured JSON responses

**Key Design Principles:**
- Models are tested independently before backend integration
- Model versioning allows rollback and A/B testing
- Inference is isolated from training to prevent resource conflicts
- Model performance is monitored in production

**Current Status:** Not implemented.

---

### Geospatial Data Flow

**Planned Flow:**
1. Raw geospatial data is stored in `data/raw/`
2. Data is preprocessed and loaded into PostgreSQL/PostGIS
3. PostGIS handles spatial queries and transformations
4. Backend retrieves geospatial data via SQLAlchemy
5. Frontend renders data on Leaflet maps

**PostGIS Role:**
- Store geometry types (points, lines, polygons)
- Perform spatial queries (intersects, contains, within distance)
- Calculate spatial aggregations
- Enable efficient spatial indexing

**Current Status:** Not implemented.

---

### Scenario Engine Architecture

**Planned Flow:**
1. User configures scenario parameters in frontend
2. Frontend sends scenario configuration to backend
3. Backend retrieves baseline urban state from database
4. Backend applies scenario modifications to baseline
5. Backend calls AI models to predict scenario outcomes
6. Backend compares baseline vs scenario predictions
7. Backend returns comparison results to frontend
8. Frontend visualizes differences on maps and charts

**Comparison Metrics:**
- Traffic flow changes
- Parking demand shifts
- Flood risk variations
- Energy consumption differences
- Multi-risk interaction analysis

**Current Status:** Not implemented.

---

## Dataset Provenance and Model Versioning

### Dataset Provenance

**Required Metadata for All Datasets:**
- Source URL or provider
- Acquisition date
- License terms
- Geographic coverage
- Time period covered
- Data quality assessment
- Known limitations
- Processing history

**Provenance Tracking:**
- Raw datasets are never modified
- All transformations are documented
- Processed datasets reference source datasets
- Synthetic datasets are clearly labelled

**Current Status:** No datasets integrated.

---

### Model Versioning

**Required Metadata for All Models:**
- Model name and version
- Training dataset used (with version)
- Training hyperparameters
- Performance metrics on test set
- Training date
- Model architecture description
- Deployment date

**Versioning Strategy:**
- Semantic versioning (major.minor.patch)
- Artifacts stored with metadata files
- Git tags for production deployments
- Model registry for tracking

**Current Status:** No models trained.

---

## 12-Module Architecture Status

| Module | Description | Status |
|--------|-------------|--------|
| 1 | Project Foundation | **COMPLETED** |
| 2 | User Authentication and Role Management | Not implemented |
| 3 | Urban Data Integration and Preprocessing | Not implemented |
| 4 | Urban Digital Twin and GIS Visualization | Not implemented |
| 5 | GNN-Based Traffic Analysis | Not implemented |
| 6 | Smart Parking Prediction | Not implemented |
| 7 | Flood and Drainage Prediction | Not implemented |
| 8 | Waste Management Intelligence | Not implemented |
| 9 | Building Energy Consumption Prediction | Not implemented |
| 10 | Counterfactual / What-If Scenario Simulator | Not implemented |
| 11 | Baseline vs Scenario and Multi-Risk Analysis | Not implemented |
| 12 | Intelligent Alerts, Event Timeline and Decision Support | Not implemented |

---

## Security Considerations

**Planned Security Measures:**
- Environment-based configuration (no hardcoded secrets)
- API key management via environment variables
- Database connection encryption
- HTTPS for frontend-backend communication
- Role-based access control (future)
- Input validation on all API endpoints
- Rate limiting on public APIs

**Current Status:** Basic .env.example template created. No security implementation.

---

## Scalability Considerations

**Planned Scalability Strategies:**
- Stateless API design for horizontal scaling
- Database connection pooling
- Cached geospatial queries
- Async processing for long-running model inference
- CDN for static frontend assets
- Load balancing for multiple API instances

**Current Status:** Not implemented.

---

## Deployment Architecture (Future)

**Planned Deployment:**
- Frontend: Static hosting (Vercel, Netlify, or similar)
- Backend: Containerized (Docker) on cloud platform
- Database: Managed PostgreSQL with PostGIS (AWS RDS, Google Cloud SQL)
- AI Models: Separate inference service or batch processing
- Monitoring: Application performance monitoring and logging

**Current Status:** Not implemented.

---

## Development Workflow

**Planned Process:**
1. Feature development in isolated branches
2. Unit tests for backend logic
3. Integration tests for API endpoints
4. Manual testing for UI components
5. Code review before merging
6. CI/CD pipeline for automated testing and deployment

**Current Status:** No CI/CD pipeline configured.

---

## Technology Rationale

### Why FastAPI?
- High performance with async support
- Automatic API documentation
- Type safety with Pydantic
- Modern Python async/await support

### Why PostgreSQL + PostGIS?
- Robust relational database
- Industry-standard geospatial support
- Strong spatial query capabilities
- Open-source and well-maintained

### Why React + TypeScript?
- Component-based UI architecture
- Strong ecosystem and community
- Type safety reduces bugs
- Vite for fast development

### Why PyTorch?
- Flexible deep learning framework
- Strong GPU support
- Research-friendly with production-ready deployment
- Active development and community

---

## Documentation Maintenance

This architecture document should be updated as:
- New modules are implemented
- Technology decisions change
- Security requirements evolve
- Deployment architecture is finalized

**Last Updated:** Module 1 implementation (Project Foundation)

# PARALLAX-URBAN Data Infrastructure Preparation

**Module 2.2.1: Data Infrastructure Preparation**

---

## Executive Summary

This document outlines the preparation for safe urban data ingestion using a file-based prototype approach, with a clear migration path to PostgreSQL + PostGIS. The goal is to establish data infrastructure without database installation delays, enabling immediate progress on data integration tasks.

**Key Findings:**
- Python 3.13.3 is installed and compatible with most geospatial libraries
- Geospatial library ecosystem has mature Python 3.13 support as of late 2025
- Recommended minimal dependency set identified for prototype
- File-based storage layout and formats proposed
- .gitignore requires updates to prevent accidental commits of large geospatial files
- SQLite + GeoJSON/GeoPackage approach suitable for initial prototyping
- Clear migration path to PostgreSQL + PostGIS documented

---

## Environment Findings

### Python Environment

**Python Version:** 3.13.3 (detected in `backend/.venv`)

**Current Backend Dependencies:**
- FastAPI 0.143.2
- Pydantic 2.14.1
- SQLAlchemy 2.1.4
- Uvicorn 0.54.0
- Pydantic-settings 2.16.0
- Alembic 1.20.0
- httpx 0.28.1
- pathlib2 2.3.7.post1

**Project Structure:**
- Frontend: React + TypeScript + Vite (initialized)
- Backend: FastAPI with app package structure
- Data directories: `data/raw/`, `data/processed/`, `data/synthetic/` (empty, only README.md)
- Database directory: `database/` (empty, only README.md)
- AI directories: Placeholder structure created

**Module 2.1 Plan Status:**
- Document reviewed: `docs/DATA_SOURCE_AND_DATABASE_PLAN.md`
- Confirms file-based approach recommendation for Module 2.2
- Identifies OpenStreetMap and Open-Meteo as first-stage data sources

---

## Recommended Dependency Set and Compatibility Risks

### Candidate Libraries

Based on Module 2.1 plan and geospatial data processing requirements, the following libraries were evaluated:

1. **pandas** - Tabular data manipulation
2. **numpy** - Numerical computing (pandas dependency)
3. **shapely** - Geometric operations
4. **geopandas** - Geospatial data manipulation
5. **pyogrio** - Fast geospatial file I/O (GDAL interface)
6. **SQLAlchemy** - ORM (already installed, for future migration)

### Compatibility Assessment

**Python 3.13.3 Compatibility:**

| Library | Minimum Python Version | Python 3.13 Support Status | Risk Level |
|---------|----------------------|---------------------------|------------|
| pandas | 3.9 | ✓ Supported (2.2.3+, confirmed in Sep 2024) | Low |
| numpy | 3.11 | ✓ Supported (2.3.4, confirmed Oct 2025) | Low |
| shapely | 3.9 | ✓ Supported (2.0.6+, wheels available) | Low |
| geopandas | 3.11 | ✓ Supported (1.2.0, requires Python 3.11+) | Low |
| pyogrio | 3.10 | ✓ Supported (0.13.0, wheels for 3.13) | Low |
| pyproj | 3.12 | ⚠ Minimum 3.12 (our version is 3.13) | Medium |
| SQLAlchemy | 3.9 | ✓ Supported (2.1.4 already installed) | None |

**Evidence Sources:**
- Pandas 2.2.3 release notes: "Pandas 2.2.3 is now compatible with Python 3.13" (Sep 2024)
- NumPy 2.3.4 release notes: "Supports Python versions 3.11-3.14" (Oct 2025)
- Shapely 2.0.6: "Wheels are available for Python 3.13"
- GeoPandas 1.2.0: "Requires Python 3.11 or greater" (Sep 2026)
- pyogrio 0.13.0: "Wheels are now available for Python 3.13" (Jun 2026)
- pyproj 3.7.2: "Minimum supported Python version 3.12" (Sep 2025)

**Compatibility Risks:**

1. **pyproj Minimum Python Version:** pyproj 3.7.2 requires Python 3.12 or greater. Our Python 3.13.3 meets this requirement, but this is a recent change (Sep 2025) and may indicate cutting-edge dependencies.
   - **Mitigation:** Use latest stable versions; test installation before proceeding.

2. **Geospatial Stack Interdependencies:** geopandas depends on shapely, pyproj, pyogrio, pandas, and numpy. Version compatibility must be maintained.
   - **Mitigation:** Install geopandas last (it will install compatible versions of dependencies via pip), or use specific version constraints.

3. **Windows Wheel Availability:** All libraries provide Windows wheels for Python 3.13, but binary wheel issues can occur.
   - **Mitigation:** If installation fails, consider conda environment as alternative.

---

### Recommended Minimal Dependency Set

**For Module 2.2.2 (Data Ingestion Setup):**

```txt
# Data manipulation
pandas>=2.2.3
numpy>=2.3.0

# Geospatial data processing
geopandas>=1.2.0
shapely>=2.0.6
pyogrio>=0.13.0
pyproj>=3.7.0

# Already installed (do not reinstall)
sqlalchemy>=2.0.35
alembic>=1.13.0
```

**Rationale:**
- **geopandas** as the primary geospatial library (installs compatible versions of shapely, pyproj, pyogrio)
- **pandas** and **numpy** for tabular data processing (weather data, synthetic data generation)
- **SQLAlchemy** already installed for future database migration
- **Alembic** already installed for future migrations

**Alternative (Conservative) Approach:**
If geopandas installation encounters issues, install dependencies individually with specific versions:
```txt
pandas==2.2.3
numpy==2.3.4
shapely==2.0.6
pyogrio==0.13.0
pyproj==3.7.2
geopandas==1.2.0
```

**Not Installing (Defer to Later Modules):**
- PyTorch, torchvision (AI/ML - Module 3+)
- scikit-learn (AI/ML - Module 3+)
- matplotlib (visualization - Module 3+)
- PostgreSQL driver (psycopg2) - wait until PostgreSQL is installed
- Additional geospatial libraries (rasterio, folium) - defer to Module 3

---

## Proposed Storage Layout and Formats

### Directory Structure

```
data/
├── raw/
│   ├── osm/
│   │   ├── vijayawada_roads.geojson
│   │   ├── vijayawada_buildings.geojson
│   │   ├── vijayawada_poi.geojson
│   │   └── metadata.json
│   ├── weather/
│   │   ├── vijayawada_rainfall_2020_2024.csv
│   │   └── metadata.json
│   └── benchmarks/
│       ├── largest/
│       └── urban-traffic-benchmark/
├── processed/
│   ├── osm/
│   │   ├── road_network_graph.pkl
│   │   └── spatial_index.rtree
│   ├── weather/
│   │   ├── rainfall_hourly.parquet
│   │   └── rainfall_daily_aggregated.csv
│   └── schemas/
│       └── data_dictionary.csv
├── synthetic/
│   ├── parking/
│   │   ├── parking_demand_2024.csv
│   │   └── generation_parameters.json
│   ├── flood/
│   │   ├── flood_scenarios.csv
│   │   └── generation_parameters.json
│   ├── waste/
│   │   └── ...
│   └── energy/
│       └── ...
└── sqlite/
    └── parallax_urban.db
```

### Format Recommendations by Stage

#### Stage 1: Raw Data (Ingestion)

**OpenStreetMap Data:**
- **Format:** GeoJSON
- **Reasoning:** Human-readable, widely supported, easy to inspect, compatible with Leaflet for frontend
- **Alternative:** Shapefile (if GeoJSON file size becomes problematic)
- **Location:** `data/raw/osm/`

**Weather Data (Open-Meteo):**
- **Format:** CSV
- **Reasoning:** Simple tabular format, compatible with pandas, easy to inspect
- **Alternative:** Parquet (for compression if data size grows)
- **Location:** `data/raw/weather/`

**Benchmark Datasets:**
- **Format:** Original format (e.g., .h5, .npz for LargeST)
- **Reasoning:** Keep original format to avoid transformation errors
- **Location:** `data/raw/benchmarks/`

**Metadata:**
- **Format:** JSON
- **Reasoning:** Structured, human-readable, easy to parse
- **Fields:** source, license, acquisition_date, geographic_coverage, temporal coverage, data_quality_notes
- **Location:** Each raw data subdirectory

---

#### Stage 2: Processed Data

**Road Network Graph:**
- **Format:** Pickle (.pkl) or NetworkX format
- **Reasoning:** Efficient serialization of graph structures for GNN processing
- **Alternative:** GraphML (human-readable but larger)
- **Location:** `data/processed/osm/`

**Spatial Index:**
- **Format:** Rtree or pickled index
- **Reasoning:** Fast spatial queries without PostGIS
- **Alternative:** GeoPackage with spatial index
- **Location:** `data/processed/osm/`

**Time-Series Weather Data:**
- **Format:** Parquet
- **Reasoning:** Efficient columnar storage, compression, fast querying
- **Alternative:** CSV (if Parquet complexity is undesirable)
- **Location:** `data/processed/weather/`

**Data Dictionary:**
- **Format:** CSV
- **Reasoning:** Simple reference for field definitions
- **Location:** `data/processed/schemas/`

---

#### Stage 3: Synthetic Data

**All Synthetic Data:**
- **Format:** CSV
- **Reasoning:** Simple, compatible with pandas, easy to inspect
- **Alternative:** Parquet (for large synthetic datasets)
- **Location:** `data/synthetic/{domain}/`

**Generation Parameters:**
- **Format:** JSON
- **Reasoning:** Document synthetic data generation methodology
- **Fields:** random_seed, distribution_parameters, temporal_range, spatial_extent
- **Location:** Each synthetic data subdirectory

---

#### Stage 4: Relational Metadata (SQLite)

**Metadata and Lookup Tables:**
- **Format:** SQLite database
- **Reasoning:** Lightweight relational storage for:
  - Data source catalog
  - Data version tracking
  - Lookup tables (e.g., road type classifications)
  - User-defined configurations
- **Location:** `data/sqlite/parallax_urban.db`

**NOT Recommended for SQLite:**
- Large geospatial datasets (use GeoJSON/GeoPackage instead)
- High-concurrency access (SQLite has limited multi-user support)
- Complex spatial queries (use PostGIS later)

---

### File Naming Conventions

**Raw Data:**
- `{source}_{dataset}_{date_range}.{format}`
- Examples: `osm_vijayawada_roads_2025.geojson`, `openmeteo_vijayawada_rainfall_2020_2024.csv`

**Processed Data:**
- `{dataset}_{processing_stage}.{format}`
- Examples: `road_network_graph_final.pkl`, `rainfall_hourly_aggregated.parquet`

**Synthetic Data:**
- `{domain}_synthetic_{date_range}.{format}`
- Examples: `parking_demand_synthetic_2024.csv`, `flood_scenarios_synthetic_2024.csv`

**Metadata:**
- `metadata.json` (in each data directory)

---

## .gitignore Assessment

### Current .gitignore Coverage

**Currently Covered:**
- ✓ Python bytecode and caches (`__pycache__`, `*.pyc`)
- ✓ Virtual environments (`backend/.venv/`, `venv/`)
- ✓ Environment and secrets (`.env`, `*.key`, `*.pem`)
- ✓ Node modules and frontend build (`node_modules/`, `dist/`)
- ✓ Dataset directories (`data/raw/*`, `data/processed/*`, `data/synthetic/*`)
- ✓ Model artifacts (`*.pth`, `*.pt`, `*.pkl`, `*.h5`)
- ✓ Jupyter notebooks (`.ipynb_checkpoints/`, `*.ipynb`)
- ✓ Reports and outputs (`reports/*`, `*.pdf`, `*.docx`)
- ✓ IDE and OS temporary files (`.vscode/`, `.idea/`, `Thumbs.db`)
- ✓ SQLite databases (`*.db`, `*.sqlite`, `*.sqlite3`)

**Potential Gaps:**

1. **Large Geospatial Files:** Current .gitignore excludes entire `data/raw/*`, `data/processed/*`, `data/synthetic/*` directories. This is appropriate for large datasets but may be too broad if we want to track small metadata files.
   - **Status:** Currently acceptable (only README.md files are tracked via exceptions)
   - **Recommendation:** Keep current approach - track only README.md and metadata.json if small

2. **Geospatial File Formats:** No specific patterns for `.geojson`, `.shp`, `.gpkg`, `.pbf` files
   - **Status:** Covered by wildcard directory exclusions
   - **Recommendation:** Add explicit patterns for clarity (optional)

3. **Temporary Processing Files:** No pattern for intermediate processing files (e.g., `_temp`, `_tmp` suffixes)
   - **Status:** Not covered
   - **Recommendation:** Add pattern for temporary files

4. **Parquet Files:** No pattern for `.parquet` files
   - **Status:** Not covered (but directory-level exclusion covers this)
   - **Recommendation:** Add explicit pattern for clarity (optional)

5. **GraphML and NetworkX Files:** No pattern for `.graphml`, `.gml` files
   - **Status:** Not covered (but directory-level exclusion covers this)
   - **Recommendation:** Add explicit pattern for clarity (optional)

---

### Recommended .gitignore Updates

**Additions (for clarity and completeness):**

```gitignore
# Geospatial file formats (explicit, though covered by directory exclusions)
*.geojson
*.shp
*.shx
*.dbf
*.prj
*.cpg
*.qpj
*.gpkg
*.pbf
*.osm
*.graphml
*.gml

# Columnar data formats
*.parquet
*.feather

# Temporary processing files
*_temp.*
*_tmp.*
*.tmp

# Data-specific exclusions (more granular than directory wildcard)
# Keep existing directory-level exclusions as primary
# These are additional explicit patterns
data/raw/*.geojson
data/raw/*.shp
data/raw/*.gpkg
data/raw/*.pbf
data/raw/*.csv
data/processed/*.pkl
data/processed/*.parquet
data/processed/*.rtee
data/synthetic/*.csv
data/synthetic/*.parquet

# SQLite databases (already exists, confirming)
*.db
*.sqlite
*.sqlite3
```

**Note:** The existing directory-level exclusions (`data/raw/*`, `data/processed/*`, `data/synthetic/*`) are the primary protection. The additions above are for clarity and to handle edge cases where files might be created outside these directories.

**Recommendation:** Update .gitignore to include explicit geospatial file patterns and temporary file patterns. This provides defense-in-depth against accidental commits.

---

## SQLite/GeoJSON Prototype Limitations

### SQLite Limitations

**Spatial Query Capabilities:**
- **Limitation:** SQLite does not have native spatial query functions (e.g., ST_Intersects, ST_Contains)
- **Impact:** Cannot perform complex spatial queries (e.g., "find all roads within 500m of a point")
- **Workaround:** Use Python with geopandas/shapely for spatial operations, store results in SQLite

**Concurrency:**
- **Limitation:** SQLite has limited multi-user concurrency (write locks)
- **Impact:** Not suitable for production web applications with concurrent writes
- **Impact:** Acceptable for development and prototyping (single-user or low concurrency)

**Scalability:**
- **Limitation:** Performance degrades with very large datasets (millions of rows)
- **Impact:** May not scale to city-wide sensor data at high temporal resolution
- **Workaround:** Partition data by time or geography, or migrate to PostgreSQL early

**Extensions:**
- **Limitation:** SpatiaLite exists but requires additional installation and configuration
- **Impact:** Adds complexity to setup
- **Decision:** Do not use SpatiaLite; rely on Python geospatial libraries instead

---

### GeoJSON/GeoPackage Limitations

**File Size:**
- **Limitation:** GeoJSON is text-based and can become very large for city-wide datasets
- **Impact:** OSM data for Vijayawada may be hundreds of MB as GeoJSON
- **Workaround:** Use GeoPackage (binary format) or Shapefile for large datasets

**Query Performance:**
- **Limitation:** No spatial indexing by default (GeoJSON)
- **Impact:** Slow spatial queries on large datasets
- **Workaround:** Build spatial index in Python (Rtree) and cache it, or use GeoPackage with spatial index

**Read-Write Performance:**
- **Limitation:** GeoJSON is inefficient for frequent read-write operations
- **Impact:** Not suitable for frequently updated data
- **Workaround:** Use processed data formats (Parquet, Pickle) for frequently accessed data

**Coordinate Reference Systems:**
- **Limitation:** GeoJSON only supports WGS84 (EPSG:4326)
- **Impact:** Cannot store projected coordinate systems (e.g., UTM)
- **Workaround:** Convert to appropriate CRS on-the-fly using pyproj when needed

---

### Overall Prototype Limitations

**No Built-in Spatial Functions:**
- Must implement spatial operations in Python using geopandas/shapely
- Additional code complexity compared to PostGIS spatial SQL
- Performance may be lower for complex spatial operations

**No Database Server:**
- No network access to database (file-based only)
- No remote access for team collaboration
- Must share SQLite/GeoJSON files manually

**No Migration Path Built-in:**
- Manual data migration required when moving to PostgreSQL
- Schema changes require manual scripts
- No automatic version control for database schema

**No Backup/Recovery Tools:**
- No automated backups
- No point-in-time recovery
- Must implement custom backup strategy

**Acceptable for Module 2.2:**
- These limitations are acceptable for initial data ingestion and prototyping
- Focus is on acquiring and processing data, not on production database operations
- Migration to PostgreSQL + PostGIS is planned for Module 2.3

---

## PostgreSQL + PostGIS Migration Plan

### Migration Triggers

**Migrate to PostgreSQL + PostGIS when:**
1. Database infrastructure is installed (local or managed)
2. GIS visualization requires complex spatial queries
3. Data size exceeds SQLite performance limits
4. Multiple users need concurrent database access
5. Production deployment planning begins

**Recommended Timing:** Module 2.3 (Database Infrastructure)

---

### Migration Steps

#### Phase 1: Database Setup (Module 2.3)

1. **Install PostgreSQL + PostGIS**
   - Attempt local installation on Windows
   - Fallback to managed provider (Supabase, Neon) if local installation fails
   - Activate PostGIS extension
   - Create database and user accounts

2. **Create Database Schema**
   - Define SQLAlchemy models matching file-based data structures
   - Add PostGIS geometry columns for spatial data
   - Create spatial indexes
   - Set up foreign key relationships

3. **Create Migration Scripts**
   - Use Alembic for version-controlled migrations
   - Document migration from file-based to database-based storage

---

#### Phase 2: Data Migration (Module 2.3)

1. **Migrate Relational Data**
   - Export SQLite tables to CSV
   - Import into PostgreSQL using `COPY` command or SQLAlchemy
   - Validate data integrity (row counts, checksums)

2. **Migrate Geospatial Data**
   - Load GeoJSON/GeoPackage files into PostGIS using `shp2pgsql` or `ogr2ogr`
   - Transform coordinate systems if needed (WGS84 to appropriate projection)
   - Create spatial indexes
   - Validate geometry integrity (ST_IsValid, ST_MakeValid)

3. **Migrate Graph Data**
   - Convert road network graph to PostGIS topology
   - Or maintain graph in external format (NetworkX) and load on-demand
   - Benchmark performance to determine best approach

---

#### Phase 3: Code Migration (Module 2.3)

1. **Update SQLAlchemy Configuration**
   - Change database URL from SQLite to PostgreSQL
   - Update connection pooling settings
   - Test database connections

2. **Replace Python Spatial Operations with PostGIS**
   - Identify spatial operations performed in Python
   - Replace with PostGIS spatial functions where beneficial
   - Benchmark performance before and after

3. **Update Data Access Layer**
   - Modify backend code to use PostgreSQL instead of file-based access
   - Update API endpoints to query database
   - Test end-to-end data flow

---

#### Phase 4: Validation (Module 2.3)

1. **Data Integrity Validation**
   - Compare row counts before and after migration
   - Validate geometry preservation
   - Check temporal data continuity

2. **Performance Validation**
   - Benchmark query performance (SQLite vs PostgreSQL)
   - Verify spatial query performance
   - Test concurrent access patterns

3. **Application Validation**
   - Run existing tests with PostgreSQL backend
   - Verify API endpoints return expected results
   - Test GIS visualization with PostGIS data

---

### Migration Risk Mitigation

**Risk 1: Data Loss During Migration**
- **Mitigation:** Create full backups of file-based data before migration
- **Mitigation:** Migrate to new PostgreSQL database (do not overwrite existing data)
- **Mitigation:** Validate data integrity at each step

**Risk 2: Schema Incompatibility**
- **Mitigation:** Design schema with PostgreSQL in mind from the start
- **Mitigation:** Use SQLAlchemy for database-agnostic code
- **Mitigation:** Test schema design with PostgreSQL before full migration

**Risk 3: Performance Regression**
- **Mitigation:** Benchmark critical queries before and after migration
- **Mitigation:** Add appropriate indexes in PostgreSQL
- **Mitigation:** Tune PostgreSQL configuration for workload

**Risk 4: Spatial Reference System Issues**
- **Mitigation:** Document coordinate reference systems for all datasets
- **Mitigation:** Use PostGIS `ST_Transform` for CRS conversions
- **Mitigation:** Validate geometry transformations

---

### Rollback Plan

**If Migration Fails:**
1. Keep file-based data intact during migration
2. Document migration step where failure occurred
3. Roll back code changes to use file-based access
4. Continue with file-based approach until issues are resolved

**Rollback Triggers:**
- Data integrity validation fails
- Performance significantly worse than file-based approach
- PostgreSQL installation cannot be completed
- Critical application functionality breaks

---

## Exact Next Step for Module 2.2.2

### Module 2.2.2: Dependency Installation and Data Ingestion Setup

**Objective:** Install recommended dependencies and set up initial data ingestion infrastructure.

**Tasks:**

1. **Update .gitignore**
   - Add explicit geospatial file patterns (`.geojson`, `.shp`, `.gpkg`, etc.)
   - Add temporary file patterns (`*_temp.*`, `*_tmp.*`)
   - Add Parquet and graph file patterns for clarity
   - Verify existing directory-level exclusions remain in place

2. **Update backend/requirements.txt**
   - Add recommended minimal dependency set:
     - `pandas>=2.2.3`
     - `numpy>=2.3.0`
     - `geopandas>=1.2.0`
     - `shapely>=2.0.6`
     - `pyogrio>=0.13.0`
     - `pyproj>=3.7.0`
   - Keep existing dependencies (FastAPI, Pydantic, SQLAlchemy, etc.)
   - Document Python version requirement (3.13.3)

3. **Install Dependencies**
   - Activate virtual environment: `& backend\.venv\Scripts\Activate.ps1`
   - Install updated requirements: `pip install -r backend\requirements.txt`
   - Verify installation: `python -c "import pandas, numpy, geopandas, shapely; print('OK')"`
   - Document any installation errors or warnings

4. **Create Data Subdirectories**
   - Create `data/raw/osm/`
   - Create `data/raw/weather/`
   - Create `data/raw/benchmarks/`
   - Create `data/processed/osm/`
   - Create `data/processed/weather/`
   - Create `data/processed/schemas/`
   - Create `data/synthetic/parking/`
   - Create `data/synthetic/flood/`
   - Create `data/synthetic/waste/`
   - Create `data/synthetic/energy/`
   - Create `data/sqlite/`

5. **Create Metadata Template**
   - Create `data/raw/osm/metadata.json` template
   - Create `data/raw/weather/metadata.json` template
   - Define metadata schema fields

6. **Update Documentation**
   - Update `data/raw/README.md` with new subdirectory structure
   - Update `docs/DATA_SOURCE_AND_DATABASE_PLAN.md` with implementation progress

**Deliverables:**
- Updated `.gitignore` with geospatial file patterns
- Updated `backend/requirements.txt` with data processing dependencies
- Installed and verified pandas, numpy, geopandas, shapely, pyogrio, pyproj
- Created data subdirectory structure
- Created metadata file templates

**Blocking Items:**
- Approval to update .gitignore
- Approval to modify requirements.txt
- Approval to install packages
- Confirmation that Python 3.13.3 compatibility is acceptable

**Do not proceed to Module 2.2.2 without explicit user approval.**

---

## Appendix: Compatibility Verification Commands

**To verify library compatibility after installation:**

```python
import sys
print(f"Python version: {sys.version}")

import pandas
print(f"pandas: {pandas.__version__}")

import numpy
print(f"numpy: {numpy.__version__}")

import geopandas
print(f"geopandas: {geopandas.__version__}")

import shapely
print(f"shapely: {shapely.__version__}")

import pyogrio
print(f"pyogrio: {pyogrio.__version__}")

import pyproj
print(f"pyproj: {pyproj.__version__}")

import sqlalchemy
print(f"sqlalchemy: {sqlalchemy.__version__}")

print("All imports successful")
```

**To verify geospatial file I/O:**

```python
import geopandas as gpd
import pyogrio

# Test GeoJSON read/write
gdf = gpd.GeoDataFrame.from_file("test.geojson")
gdf.to_file("test_output.geojson", driver="GeoJSON")

# Test Shapefile read/write
gdf = gpd.read_file("test.shp")
gdf.to_file("test_output.shp")
```

---

**Document Version:** 1.0
**Last Updated:** Module 2.2.1 (Data Infrastructure Preparation)
**Next Review:** After Module 2.2.2 completion

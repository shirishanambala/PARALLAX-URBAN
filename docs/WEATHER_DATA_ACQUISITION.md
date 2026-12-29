# Weather Data Acquisition

**Module 2.2.4: Weather Data Acquisition**

---

## Acquisition Information

**Acquisition Date/Time:** 2026-11-16 (IST, UTC+5:30)

**Acquisition Type:** Historical weather data retrieval from Open-Meteo API

**Study Area:** Ajit Singh Nagar, Vijayawada, Andhra Pradesh, India

**Project Context:** PARALLAX-URBAN urban digital twin prototype focused on flood-risk analysis and parking prediction

---

## Source Provenance

### Data Source

**Source Provider:** Open-Meteo Historical Weather API

**Source URL:** https://archive-api.open-meteo.com/v1/archive

**Underlying Dataset:** ERA5/ERA5-Land reanalysis (European Centre for Medium-Range Weather Forecasts)

**License:** Attribution 4.0 International (CC BY 4.0)

**License URL:** https://creativecommons.org/licenses/by/4.0/

**Attribution Required:** Yes

**Attribution Text:** "Data from Open-Meteo. For attribution, please cite: Open-Meteo Historical Weather API (https://open-meteo.com/)"

---

## Request Parameters

### Coordinates

**Requested Coordinates (Provisional Study-Area Center):**
- Latitude: 16.5394512°N
- Longitude: 80.6404977°E

**API Actual Coordinates (Nearest Grid Point):**
- Latitude: 16.555359°N
- Longitude: 80.64824°E

**Offset:** ~1.6 km north-northeast of requested point (normal behavior - API snaps to grid)

**Elevation:** 21.0 m above sea level

### Date Range

**Start Date:** 2022-01-01

**End Date:** 2024-12-31

**Total Period:** 3 years (1,096 days)

**Rationale:** Covers the September 2024 Vijayawada flood event plus 2 years of context data

### Timezone

**Timezone:** Asia/Kolkata (UTC+5:30)

**UTC Offset:** +19,800 seconds

### Variables Requested

1. **precipitation_sum** - Total daily precipitation (rain + snow) in mm
2. **rain_sum** - Total daily rainfall in mm
3. **precipitation_hours** - Number of hours with precipitation on that day

---

## Files Created

### Raw Data

**File:** `data/raw/weather/raw_openmeto_api_response.json`

**Description:** Complete API response including metadata and time series arrays

**File Size:** ~200 KB (estimated based on 1,096 daily records)

**Format:** JSON

**Preservation:** Raw response saved unchanged for reproducibility

### Processed Data

**File:** `data/processed/weather/ajit_singh_nagar_precipitation_daily.csv`

**Description:** Cleaned CSV with date and precipitation variables

**Rows:** 1,096

**Columns:** 4 (date, precipitation_sum_mm, rain_sum_mm, precipitation_hours)

**Format:** CSV

### Metadata

**File:** `data/raw/weather/metadata.json`

**Description:** Dataset metadata including source, coverage, processing steps, and limitations

**Fields:** 30+ metadata fields following project template

**Format:** JSON

---

## Data Quality and Validation

### HTTP Status

**Status:** 200 OK

**Response Time:** ~7.7 ms (API generation time)

### Date Coverage

**Expected Range:** 2022-01-01 to 2024-12-31

**Actual Range:** 2022-01-01 to 2024-12-31

**Missing Dates:** 0

**Date Continuity:** Complete, no gaps

### Data Statistics

**Total Rows:** 1,096

**Total Precipitation:** 4,498.70 mm (3-year period)

**Total Rain:** 4,498.70 mm (3-year period)

**Total Precipitation Hours:** 4,446.0 hours

**Non-Zero Precipitation Days:** 645 (59% of days)

**Dry Days:** 451 (41% of days)

### Extreme Rainfall Events

**Top 5 Daily Precipitation Events:**

| Date | Precipitation (mm) | Rain (mm) | Hours (h) |
|------|---------------------|-----------|-----------|
| 2024-08-31 | 175.2 | 175.2 | 24.0 |
| 2024-09-01 | 81.9 | 81.9 | 19.0 |
| 2023-12-05 | 75.9 | 75.9 | 24.0 |
| 2023-07-26 | 73.4 | 73.4 | 24.0 |
| 2024-06-02 | 69.2 | 69.2 | 11.0 |

### September 2024 Flood Event

**Evidence Type:** Verified from Open-Meteo API data

**Event Period:** 2024-08-31 to 2024-09-01

**Observations:**
- 2024-08-31: 175.2 mm precipitation (highest daily value in 3-year dataset)
- 2024-09-01: 81.9 mm precipitation (second-highest daily value)
- 2024-09-03: 42.6 mm precipitation (continuing event)
- 2024-08-30: 40.1 mm precipitation (preceding event)

**Interpretation:** The dataset captures the extreme rainfall event that caused the September 2024 Vijayawada floods. The 175.2 mm single-day rainfall on 2024-08-31 is consistent with reports of extreme rainfall in the Budameru catchment area.

**Important Note:** This is gridded reanalysis data, not ground station measurements. The exact values may differ from local station measurements, but the magnitude and timing of the extreme event are captured.

---

## Scientific Limitations

### Reanalysis Data Nature

**Evidence Label:** Verified from authoritative source (Open-Meteo documentation)

**Limitation:** This is ERA5/ERA5-Land reanalysis data, NOT direct ground measurements

**Explanation:** Reanalysis combines weather station, aircraft, buoy, radar, and satellite observations using a numerical weather prediction model. It provides physically consistent global coverage but is model-based, not direct ground truth.

### Spatial Resolution

**Evidence Label:** Verified from authoritative source (Open-Meteo documentation)

**Resolution:** Approximately 0.1 degree (~11 km) for ERA5-Land

**Limitation:** The API snapped coordinates to the nearest grid point (16.555359, 80.64824 vs requested 16.5394512, 80.6404977). This is ~1.6 km north-northeast of the requested Ajit Singh Nagar center point.

**Implication:** The data represents weather conditions for a 11 km grid cell, not hyper-local conditions within Ajit Singh Nagar. Local variations in rainfall (e.g., convective storms) may not be captured.

### Single Point Representation

**Evidence Label:** Inference

**Limitation:** A single coordinate does not represent rainfall variation across the entire Ajit Singh Nagar study area (~4.8 km² provisional bounding box).

**Implication:** Localized rainfall patterns, urban heat island effects, or microclimates within the study area are not captured.

### Temporal Resolution

**Evidence Label:** Verified from authoritative source (Open-Meteo documentation)

**Resolution:** Daily aggregates (24-hour totals)

**Limitation:** Daily totals do not capture sub-daily intensity (e.g., hourly rainfall rates). Flood risk depends on both total rainfall and intensity.

### No Ground Verification

**Evidence Label:** Unresolved

**Limitation:** No local ground station data was obtained for validation against the reanalysis values.

**Implication:** The accuracy of these values for Ajit Singh Nagar specifically is unknown. Reanalysis is generally reliable for broad-scale patterns but may have errors at local scales.

---

## Scientific Integrity Statement

### What This Data Does NOT Support

**Evidence Label:** Explicit statement based on data limitations

**Does NOT Prove:**
- Exact rainfall amounts at specific locations within Ajit Singh Nagar
- Local ground truth for any specific point in the study area
- Flood extent or flood depth (rainfall alone does not determine flooding)
- Neighbourhood-level flood impact without additional hydraulic modelling
- Real-time validation of reanalysis accuracy

**Does NOT Prove Flood Extent:**
- Rainfall data alone cannot verify the spatial extent of flooding
- Rainfall alone cannot verify flood depth in Ajit Singh Nagar
- Rainfall alone cannot confirm that specific buildings or roads were inundated

### What This Data Does Support

**Evidence Label:** Verified from data

**Supports:**
- Exploratory analysis of rainfall patterns in the study area
- Identification of extreme rainfall events (e.g., 2024-08-31 event)
- Context for flood-risk modelling when combined with other data sources
- Temporal trends in precipitation over a 3-year period
- Input for synthetic flood scenario generation

---

## Tools Used

### Environment

**Python Version:** 3.13.3

**Virtual Environment:** `backend/.venv`

**Environment Changes:** None - used existing dependencies from Module 2.2.2

### Libraries Used

- **requests** - HTTP API request (standard library)
- **pandas 3.0.6** - Data manipulation and CSV export
- **json** - Raw response handling (standard library)

### Libraries NOT Used

- **rasterio:** Not installed (not required for this task)
- **fiona:** Not installed (not required for this task)
- **geopandas:** Not required for tabular weather data

**Assessment:** Standard Python libraries and pandas provided sufficient functionality. No additional package installation was required.

---

## Comparison with External Evidence

### APSDMA Report Evidence

**Evidence Label:** Secondary-source evidence

**Source:** APSDMA flood report mentions 334.2 mm rainfall at Prakasham Barrage station

**Comparison:** The Open-Meteo dataset shows 175.2 mm on 2024-08-31 at the grid point near Ajit Singh Nagar. This is significantly lower than the 334.2 mm reported at Prakasham Barrage.

**Interpretation:** The difference is expected because:
1. Different locations (Prakasham Barrage vs Ajit Singh Nagar grid point)
2. Different measurement methods (ground station vs reanalysis)
3. Possible time aggregation differences (e.g., 24-hour vs 48-hour totals)
4. Localized convective storms may not be captured at 11 km resolution

**Conclusion:** The Open-Meteo data captures the occurrence and timing of the extreme event but not the exact magnitude reported at specific ground stations. This is consistent with reanalysis limitations.

---

## Recommendations

### For Academic Prototype Use

**Evidence Label:** Recommendation based on data limitations

**Appropriate Uses:**
- Exploratory flood-risk analysis
- Synthetic flood scenario generation
- Context for qualitative flood-impact assessment
- Temporal pattern analysis (seasonality, trends)

**Inappropriate Uses:**
- Precise hydraulic modelling without additional local data
- Claims of exact rainfall amounts at specific locations
- Verification of flood extent or depth without additional spatial data
- Ground-truth validation without local station data

### For Production Use

**Evidence Label:** Recommendation

**Required:**
- Local ground station data for validation
- Higher-resolution rainfall data (e.g., radar or dense station network)
- Sub-daily (hourly) rainfall data for intensity analysis
- Additional spatial data (elevation, drainage network, soil properties) for hydraulic modelling

---

## Next Steps

### Immediate

**Status:** Complete

**Next Module:** Awaiting user approval

**Recommended Options:**
1. Module 2.2.5: Synthetic Parking Data Generation (if OSM parking coverage is insufficient)
2. Module 2.2.6: Synthetic Flood Scenario Generation (using rainfall data as input)
3. Module 3: Urban Digital Twin and GIS Visualization (start with OSM data)

### Data Integration

**Status:** Ready for integration

**Integration Notes:**
- Weather data can be joined with OSM data by date for time-series analysis
- Rainfall data can serve as input for synthetic flood scenario generation
- The 2024-08-31 extreme event (175.2 mm) provides a realistic flood scenario baseline

---

## Completion Summary

**Files Created:**
1. `data/raw/weather/raw_openmeto_api_response.json` - Raw API response
2. `data/processed/weather/ajit_singh_nagar_precipitation_daily.csv` - Cleaned CSV (1,096 rows)
3. `data/raw/weather/metadata.json` - Dataset metadata
4. `docs/WEATHER_DATA_ACQUISITION.md` - This documentation

**Date Coverage:** 2022-01-01 to 2024-12-31 (1,096 days, complete)

**Extreme Event Captured:** Yes - 175.2 mm on 2024-08-31 (consistent with reported Vijayawada floods)

**Scientific Limitations:** Reanalysis data, 11 km resolution, single-point representation, no ground verification

**Blockers:** None

**Environment Changes:** None

**Dependency Changes:** None

---

**Module 2.2.4 Status:** COMPLETE - Weather data acquired, processed, and documented. Ready for integration or synthetic scenario generation.

**Wait for approval before proceeding to next module.**
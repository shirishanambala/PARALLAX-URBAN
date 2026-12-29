# Weather Data Summary - Ajit Singh Nagar

## Dataset Overview

**Dataset Name:** Ajit Singh Nagar Daily Precipitation

**File:** `ajit_singh_nagar_precipitation_daily.csv`

**Format:** CSV

**Original Source:** Open-Meteo Historical Weather API (ERA5/ERA5-Land reanalysis)

**Source URL:** https://archive-api.open-meteo.com/v1/archive

**Attribution:** Data from Open-Meteo. For attribution, please cite: Open-Meteo Historical Weather API (https://open-meteo.com/)

**License:** Attribution 4.0 International (CC BY 4.0)

## Data Coverage

**Geographic Coverage:** Ajit Singh Nagar, Vijayawada, Andhra Pradesh, India

**Study Area Coordinates:**
- Latitude: 16.5394512°N
- Longitude: 80.6404977°E
- Approximate area: 4.8 km²

**API Snapped Location:** Latitude 16.555359, Longitude 80.64824

**Date Range:** 2022-01-01 to 2024-12-31 (3 years, 1,096 days)

**Temporal Resolution:** Daily

## Data Fields

| Field | Description | Unit |
|-------|-------------|------|
| date | Date of observation | YYYY-MM-DD |
| precipitation_sum_mm | Total precipitation (rain + snow) | mm |
| rain_sum_mm | Rain precipitation only | mm |
| precipitation_hours | Hours with precipitation | hours |

## Data Statistics

**Total Records:** 1,096 days

**Total Precipitation:** 4,498.70 mm

**Non-Zero Precipitation Days:** 645 days

**Maximum Daily Precipitation:** 175.2 mm on 2024-08-31

**Dry Days:** 451 days

## Data Quality

**Missing Values:** 0

**Duplicate Dates:** 0

**Data Type:** Reanalysis (ERA5/ERA5-Land)

**Grid Resolution:** ~11 km

**Limitations:**
- Reanalysis data, not direct ground measurements
- Single coordinate does not represent rainfall variation across 4.8 km² study area
- API snapped coordinates (~1.6 km from requested Ajit Singh Nagar center)
- No local rain gauge data incorporated

## Usage in Project

**Backend Service:** `backend/app/services/weather_service.py`, `backend/app/services/prediction_service.py`

**API Endpoints:**
- `/api/weather/historical` (historical data)
- `/api/prediction/rainfall/persistence` (persistence prediction)
- `/api/prediction/rainfall/moving-average` (moving average prediction)

**Prediction Models:**
- Persistence baseline (tomorrow = today)
- Moving average (7-day window)
- Flood concern indicator (rule-based, NOT a flood prediction)

## Demonstration for Faculty Review

**Open File:** Excel or text editor

**Sample Preview:** See `sample_10_days.csv`

**Show:**
- Date range (2022-2024)
- Total precipitation (4,498.70 mm)
- Extreme event (175.2 mm on 2024-08-31)
- Data quality (no missing values, no duplicates)

**API Demo:** 
- Open backend at http://127.0.0.1:8000/api/prediction/rainfall/persistence
- Show prediction output with MAE/RMSE metrics

## Important Distinctions

1. **Rainfall ≠ Flood:** This is rainfall data, NOT flood data. Rainfall is a causal factor for flooding, but this dataset does not contain flood labels, flood extent, or flood depth.

2. **Reanalysis ≠ Ground Measurements:** This is model-based reanalysis data, not direct ground station measurements. The accuracy is limited by grid resolution and model assumptions.

3. **Single Point ≠ Area Coverage:** The data represents a single coordinate point, not the entire 4.8 km² study area. Rainfall may vary spatially within the study area.

4. **Prediction ≠ Forecast:** The persistence and moving-average predictions are statistical baselines, not weather service forecasts. Open-Meteo provides separate forecasts (7-day ahead) which are provider forecasts, not our models.

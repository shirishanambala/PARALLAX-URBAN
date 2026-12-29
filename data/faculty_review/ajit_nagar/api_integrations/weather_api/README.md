# Weather API Integration Documentation

## API Provider: Open-Meteo

## API Endpoints

### 1. Current Weather API
- **URL:** https://api.open-meteo.com/v1/forecast
- **Parameters:**
  - latitude: 16.5394512
  - longitude: 80.6404977
  - current: temperature_2m, precipitation, rain, weather_code
  - timezone: auto
- **Response:** Current weather conditions
- **Update Frequency:** Real-time (updates every 15 minutes)
- **License:** Free for non-commercial use
- **Attribution Required:** Yes

### 2. Forecast API
- **URL:** https://api.open-meteo.com/v1/forecast
- **Parameters:**
  - latitude: 16.5394512
  - longitude: 80.6404977
  - daily: precipitation_sum, rain_sum
  - forecast_days: 7
  - timezone: auto
- **Response:** 7-day daily forecast
- **Update Frequency:** Every 6 hours
- **License:** Free for non-commercial use
- **Attribution Required:** Yes

### 3. Historical Weather API
- **URL:** https://archive-api.open-meteo.com/v1/archive
- **Parameters:**
  - latitude: 16.5394512
  - longitude: 80.6404977
  - start_date: 2022-01-01
  - end_date: 2024-12-31
  - daily: precipitation_sum, rain_sum, precipitation_hours
  - timezone: auto
- **Response:** Historical daily data
- **License:** Free for non-commercial use
- **Attribution Required:** Yes

## Data Provenance

**Data Source:** ERA5/ERA5-Land reanalysis (ECMWF)

**Grid Resolution:** ~11 km

**Quality:** Model-based reanalysis, not direct ground measurements

**Coordinate Offset:** API snapped coordinates (~1.6 km from requested Ajit Singh Nagar center)

**Limitations:**
- Single coordinate does not represent rainfall variation across 4.8 km² study area
- Reanalysis data, not ground station measurements
- Grid resolution (~11 km) may not capture local variations

## Integration in Project

**Backend Service:** `backend/app/services/weather_service.py`

**API Endpoints:**
- `/api/weather/current` (current weather)
- `/api/weather/forecast` (7-day forecast)
- `/api/weather/historical` (historical data)

**Cached Snapshots:** `data/raw/weather/current/`, `data/raw/weather/forecast/`, `data/raw/weather/historical/`

## Sample API Response

**Current Weather:**
```json
{
  "latitude": 16.555359,
  "longitude": 80.64824,
  "current": {
    "time": "2026-12-13T00:00",
    "temperature_2m": 25.5,
    "precipitation": 0.0,
    "rain": 0.0,
    "weather_code": 0
  }
}
```

**Forecast:**
```json
{
  "latitude": 16.555359,
  "longitude": 80.64824,
  "daily": {
    "time": ["2026-12-13", "2026-12-14", ...],
    "precipitation_sum": [0.0, 2.5, ...],
    "rain_sum": [0.0, 2.5, ...]
  }
}
```

## Usage for Faculty Review

**Demonstration:** Open backend at http://127.0.0.1:8000/api/weather/current

**Show:**
- Current temperature
- Current precipitation
- API response format
- Provider attribution

**Clarify:**
- This is provider forecast, not our model
- Reanalysis data, not ground measurements
- Coordinate offset from requested location

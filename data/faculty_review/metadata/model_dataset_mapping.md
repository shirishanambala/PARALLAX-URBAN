# Model to Dataset Mapping - Ajit Singh Nagar Faculty Review

## Overview

This document maps the prediction models in the PARALLAX-URBAN project to the datasets they use, and explains which models are operational and which are blocked by missing data.

## Operational Models

### 1. Rainfall Prediction Models

#### Persistence Baseline Model
- **Model Type:** Statistical baseline
- **Logic:** Tomorrow's rainfall = today's rainfall
- **Dataset Used:** `data/processed/weather/ajit_singh_nagar_precipitation_daily.csv`
- **Dataset Source:** Open-Meteo Historical Weather API (ERA5/ERA5-Land reanalysis)
- **Date Range:** 2022-01-01 to 2024-12-31 (1,096 days)
- **Train/Test Split:** Train (2022-2023), Test (2024)
- **Evaluation Metrics:** MAE, RMSE
- **Backend Service:** `backend/app/services/prediction_service.py`
- **API Endpoint:** `/api/prediction/rainfall/persistence`
- **Status:** ✅ OPERATIONAL
- **Limitations:**
  - Simple baseline model (no weather pattern recognition)
  - No external forecast inputs
  - Reanalysis data (not ground measurements)
  - Single coordinate does not represent 4.8 km² area

#### Moving Average Model
- **Model Type:** Statistical baseline
- **Logic:** Tomorrow's rainfall = 7-day moving average
- **Dataset Used:** `data/processed/weather/ajit_singh_nagar_precipitation_daily.csv`
- **Dataset Source:** Open-Meteo Historical Weather API (ERA5/ERA5-Land reanalysis)
- **Date Range:** 2022-01-01 to 2024-12-31 (1,096 days)
- **Train/Test Split:** Train (2022-2023), Test (2024)
- **Evaluation Metrics:** MAE, RMSE
- **Backend Service:** `backend/app/services/prediction_service.py`
- **API Endpoint:** `/api/prediction/rainfall/moving-average`
- **Status:** ✅ OPERATIONAL
- **Limitations:**
  - 7-day moving average (simple smoothing)
  - No seasonal pattern recognition
  - No external forecast inputs
  - Reanalysis data (not ground measurements)
  - Single coordinate does not represent 4.8 km² area

### 2. Flood Concern Indicator

#### Rule-Based Flood Concern Indicator
- **Model Type:** Rule-based indicator (NOT a prediction)
- **Logic:** Concern level based on rainfall thresholds
- **Thresholds:**
  - HIGH: ≥200 mm daily rainfall
  - MEDIUM: ≥100 mm daily rainfall
  - LOW: ≥50 mm daily rainfall
  - NONE: <50 mm daily rainfall
- **Dataset Used:** Current or forecasted rainfall from Open-Meteo API
- **Dataset Source:** Open-Meteo Current/Forecast API
- **Backend Service:** `backend/app/services/prediction_service.py`
- **API Endpoint:** `/api/prediction/flood-concern`
- **Status:** ✅ OPERATIONAL
- **Limitations:**
  - Rule-based indicator (NOT a flood prediction)
  - Based on single historical event (September 2024)
  - Does not account for river levels, soil saturation, or drainage
  - Does not predict flooding (only rainfall concern)
  - Reanalysis rainfall data (not ground measurements)
  - No validated flood-rainfall relationship model
- **Disclaimer:** This is a rainfall concern indicator, not a flood prediction. Do not use for emergency decision-making without local validation.

## Blocked Models (Missing Data)

### 3. Traffic Prediction Models

#### Traffic Volume Prediction
- **Model Type:** Not implemented (requires time-series traffic data)
- **Required Datasets:**
  - Vehicle counts (time-stamped)
  - Vehicle speed (time-stamped)
  - Congestion observations (time-stamped)
- **Current Data Available:** OSM road network (infrastructure only, NOT traffic observations)
- **Missing Data Status:** ❌ MISSING
- **Missing Data Reason:** No public free API for Vijayawada traffic data
- **Available via:** Commercial APIs (paid subscription) or manual data collection
- **Status:** ❌ BLOCKED (no traffic observations available)
- **Blocker Level:** HIGH

#### Traffic Speed Prediction
- **Model Type:** Not implemented (requires time-series traffic data)
- **Required Datasets:**
  - Vehicle speed (time-stamped)
- **Current Data Available:** None
- **Missing Data Status:** ❌ MISSING
- **Missing Data Reason:** No public free API for Vijayawada traffic data
- **Available via:** Commercial APIs (paid subscription) or manual data collection
- **Status:** ❌ BLOCKED (no traffic observations available)
- **Blocker Level:** HIGH

#### Congestion Prediction
- **Model Type:** Not implemented (requires time-series traffic data)
- **Required Datasets:**
  - Congestion observations (time-stamped)
  - Vehicle counts (time-stamped)
  - Vehicle speed (time-stamped)
- **Current Data Available:** None
- **Missing Data Status:** ❌ MISSING
- **Missing Data Reason:** Derived from speed and volume data, which are missing
- **Available via:** Commercial APIs (paid subscription) or manual data collection
- **Status:** ❌ BLOCKED (no traffic observations available)
- **Blocker Level:** HIGH

### 4. Parking Prediction Models

#### Parking Occupancy Prediction
- **Model Type:** Not implemented (requires time-series parking data)
- **Required Datasets:**
  - Parking facility locations
  - Capacity
  - Occupied and available spaces (time-stamped)
  - Entry and exit records (time-stamped)
  - Occupancy time series
- **Current Data Available:** OSM points (116 features, ZERO parking amenities)
- **Missing Data Status:** ❌ MISSING
- **Missing Data Reason:** No public free API for Vijayawada parking data, OSM audit found ZERO parking amenities
- **Available via:** Commercial APIs (paid subscription) or manual data collection
- **Status:** ❌ BLOCKED (no parking observations available)
- **Blocker Level:** HIGH

#### Parking Demand Prediction
- **Model Type:** Not implemented (requires time-series parking data)
- **Required Datasets:**
  - Occupancy time series
  - Event records (for demand spikes)
  - Weather data (for demand correlation)
- **Current Data Available:** Event records (qualitative only), Weather data (available)
- **Missing Data Status:** ❌ MISSING
- **Missing Data Reason:** Occupancy time series not available
- **Available via:** Commercial APIs (paid subscription) or manual data collection
- **Status:** ❌ BLOCKED (no parking observations available)
- **Blocker Level:** HIGH

### 5. Flood Prediction Models

#### Supervised Flood Prediction
- **Model Type:** Not implemented (requires flood labels)
- **Required Datasets:**
  - Flood labels (ground truth)
  - Rainfall data (available)
  - River level data (available but not downloaded)
  - Flood extent maps (PDF only, not georeferenced)
- **Current Data Available:** Rainfall data (available), APSDMA static layers (regional context)
- **Missing Data Status:** ❌ MISSING
- **Missing Data Reason:** No supervised flood labels exist
- **Available via:** Ground truth data collection or partnership with flood management authority
- **Status:** ❌ BLOCKED (no flood labels available)
- **Blocker Level:** HIGH

#### Hydrological Flood Prediction
- **Model Type:** Not implemented (requires river level data)
- **Required Datasets:**
  - River level data (historical and live)
  - Rainfall data (available)
  - Topographic data (OSM available)
- **Current Data Available:** Rainfall data (available), Topographic data (OSM available)
- **Missing Data Status:** ❌ MISSING
- **Missing Data Reason:** CWC river level data available but not downloaded
- **Available via:** Manual CSV download from NWDP portal
- **Status:** ❌ BLOCKED (river level data not downloaded)
- **Blocker Level:** MEDIUM

## Dataset to Model Matrix

| Dataset | Used By Models | Model Status | Data Status |
|---------|---------------|--------------|-------------|
| ajit_singh_nagar_precipitation_daily.csv | Persistence Baseline, Moving Average, Flood Concern Indicator | ✅ OPERATIONAL | ✅ AVAILABLE |
| OSM Road Network | Traffic Volume (planned), Traffic Speed (planned), Congestion (planned) | ❌ BLOCKED | ⚠️ INFRASTRUCTURE ONLY (not observations) |
| OSM Points | Parking Occupancy (planned), Parking Demand (planned) | ❌ BLOCKED | ⚠️ INFRASTRUCTURE ONLY (zero parking amenities) |
| Event Records | Parking Demand (planned) | ❌ BLOCKED | ⚠️ QUALITATIVE ONLY (not quantitative) |
| APSDMA Flood Layers | Supervised Flood Prediction (planned) | ❌ BLOCKED | ⚠️ REGIONAL CONTEXT (not labels) |
| River Level Data | Hydrological Flood Prediction (planned) | ❌ BLOCKED | ❌ NOT DOWNLOADED |
| Traffic Observations | Traffic Volume, Traffic Speed, Congestion | ❌ BLOCKED | ❌ MISSING |
| Parking Observations | Parking Occupancy, Parking Demand | ❌ BLOCKED | ❌ MISSING |
| Flood Labels | Supervised Flood Prediction | ❌ BLOCKED | ❌ MISSING |

## Important Distinctions

### 1. Rainfall Prediction ≠ Flood Prediction
- **Rainfall Prediction:** ✅ OPERATIONAL (statistical baselines on rainfall data)
- **Flood Prediction:** ❌ BLOCKED (no flood labels available)

### 2. Infrastructure ≠ Observations
- **OSM Road Network:** Infrastructure (geometry, road classifications) ✅ AVAILABLE
- **Traffic Observations:** Vehicle counts, speed, congestion ❌ MISSING
- **OSM Points:** Infrastructure (POI locations) ✅ AVAILABLE
- **Parking Observations:** Capacity, occupancy ❌ MISSING

### 3. Qualitative ≠ Quantitative
- **Event Records:** Qualitative attendance estimates ✅ AVAILABLE
- **Quantitative Attendance:** Actual headcounts ❌ MISSING

### 4. Regional Context ≠ Neighbourhood Labels
- **APSDMA Flood Layers:** Regional (Krishna River basin) ✅ AVAILABLE
- **Flood Labels:** Neighbourhood-specific ground truth ❌ MISSING

### 5. Provider Forecast ≠ Our Model
- **Open-Meteo Forecast:** Provider forecast (external) ✅ AVAILABLE
- **Our Rainfall Models:** Statistical baselines (internal) ✅ OPERATIONAL
- **Our Flood Models:** Not implemented (no labels) ❌ BLOCKED

## Summary

**Operational Models:** 3
- Persistence Baseline (rainfall)
- Moving Average (rainfall)
- Flood Concern Indicator (rule-based, NOT a prediction)

**Blocked Models:** 7
- Traffic Volume Prediction (no traffic observations)
- Traffic Speed Prediction (no traffic observations)
- Congestion Prediction (no traffic observations)
- Parking Occupancy Prediction (no parking observations)
- Parking Demand Prediction (no parking observations)
- Supervised Flood Prediction (no flood labels)
- Hydrological Flood Prediction (river level data not downloaded)

**Primary Blocker:** Missing observed time-series data (traffic observations, parking observations, flood labels)

**Secondary Blocker:** River level data available but not downloaded

**Data Foundation:** Weather data (rainfall) and GIS data (OSM) are available and operational. Traffic, parking, and flood prediction require additional data acquisition (commercial APIs, manual collection, or partnerships).

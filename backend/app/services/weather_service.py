"""
Weather Service for PARALLAX-URBAN
Handles Open-Meteo API calls for current weather, forecast, and historical data
"""

import os
import json
import httpx

from ..core.ttl_cache import ttl_cache
from datetime import datetime, timezone
from typing import Optional, Dict, Any
from pathlib import Path


class WeatherService:
    """Service for fetching weather data from Open-Meteo APIs"""

    # API endpoints
    CURRENT_FORECAST_URL = "https://api.open-meteo.com/v1/forecast"
    HISTORICAL_URL = "https://archive-api.open-meteo.com/v1/archive"

    # Study area coordinates (provisional)
    LATITUDE = 16.5394512
    LONGITUDE = 80.6404977
    TIMEZONE = "Asia/Kolkata"

    # Data directories
    BASE_DIR = Path(__file__).resolve().parent.parent.parent.parent / "data"
    RAW_WEATHER_DIR = BASE_DIR / "raw" / "weather"
    PROCESSED_WEATHER_DIR = BASE_DIR / "processed" / "weather"

    def __init__(self):
        """Initialize the weather service"""
        self.client = httpx.Client(
            headers={"User-Agent": "PARALLAX-URBAN/1.0 (academic-research@parallax-urban.example)"},
            timeout=30.0
        )

    def _save_raw_response(
        self,
        data: Dict[str, Any],
        data_type: str,
        variables: list[str]
    ) -> str:
        """Save raw API response with metadata"""
        timestamp = datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%S")
        filename = f"{data_type}_{timestamp}.json"
        
        # Choose subdirectory based on data type
        if data_type == "current":
            subdir = self.RAW_WEATHER_DIR / "current"
        elif data_type == "forecast":
            subdir = self.RAW_WEATHER_DIR / "forecast"
        else:  # historical
            subdir = self.RAW_WEATHER_DIR / "historical"
        
        subdir.mkdir(parents=True, exist_ok=True)
        filepath = subdir / filename

        metadata = {
            "retrieval_timestamp": datetime.now(timezone.utc).isoformat(),
            "api_endpoint": data.get("_api_endpoint", "unknown"),
            "coordinates": {
                "latitude": self.LATITUDE,
                "longitude": self.LONGITUDE
            },
            "timezone": self.TIMEZONE,
            "requested_variables": variables,
            "provenance": "Open-Meteo API",
            "data_type": data_type,
            "response": data
        }

        with open(filepath, "w", encoding="utf-8") as f:
            json.dump(metadata, f, ensure_ascii=False, indent=2)

        return str(filepath)

    def _create_metadata(
        self,
        data_type: str,
        variables: list[str],
        date_range: Optional[Dict[str, str]] = None,
        row_count: Optional[int] = None
    ) -> Dict[str, Any]:
        """Create metadata record for a weather data retrieval"""
        return {
            "dataset_name": f"Ajit Singh Nagar {data_type.capitalize()} Weather",
            "description": f"{data_type.capitalize()} weather data for Ajit Singh Nagar, Vijayawada",
            "source_provider": "Open-Meteo",
            "source_url": self.CURRENT_FORECAST_URL if data_type in ["current", "forecast"] else self.HISTORICAL_URL,
            "collection_timestamp": datetime.now(timezone.utc).isoformat(),
            "retrieval_timestamp": datetime.now(timezone.utc).isoformat(),
            "geographic_coverage": {
                "place_name": "Ajit Singh Nagar, Vijayawada, Andhra Pradesh, India",
                "coordinates": {
                    "latitude": self.LATITUDE,
                    "longitude": self.LONGITUDE
                }
            },
            "temporal_coverage": date_range or {},
            "requested_variables": variables,
            "row_count": row_count,
            "provenance_category": "live_api" if data_type in ["current", "forecast"] else "historical_api",
            "license": {
                "name": "Attribution 4.0 International (CC BY 4.0)",
                "url": "https://creativecommons.org/licenses/by/4.0/",
                "attribution_required": True,
                "attribution_text": "Data from Open-Meteo (https://open-meteo.com/)"
            },
            "processing_steps": [
                f"Fetched from Open-Meteo API ({data_type} endpoint)",
                "Saved raw JSON response with metadata",
                "Created metadata record"
            ],
            "known_limitations": [
                "Reanalysis data (ERA5/ERA5-Land) - model-based, not direct ground measurements",
                "Grid resolution approximately 0.1 degree (~11 km) for ERA5-Land",
                "API snaps coordinates to nearest grid point",
                "Single coordinate does not represent variation across entire neighbourhood",
                "Current and forecast values are not necessarily local weather-station measurements"
            ]
        }

    @ttl_cache(600)  # PARALLAX-URBAN: cache successful results 10 min (dashboards poll)
    def get_current_weather(self) -> Dict[str, Any]:
        """
        Fetch current weather from Open-Meteo
        Returns current temperature, humidity, precipitation, wind speed, and weather code
        """
        params = {
            "latitude": self.LATITUDE,
            "longitude": self.LONGITUDE,
            "current": "temperature_2m,relative_humidity_2m,precipitation,rain,wind_speed_10m,wind_direction_10m,weather_code",
            "timezone": self.TIMEZONE
        }

        try:
            response = self.client.get(self.CURRENT_FORECAST_URL, params=params)
            response.raise_for_status()
            data = response.json()
            data["_api_endpoint"] = self.CURRENT_FORECAST_URL

            # Save raw response
            raw_file = self._save_raw_response(data, "current", ["temperature_2m", "relative_humidity_2m", "precipitation", "rain", "wind_speed_10m", "wind_direction_10m", "weather_code"])

            # Create metadata
            metadata = self._create_metadata("current", ["temperature_2m", "relative_humidity_2m", "precipitation", "rain", "wind_speed_10m", "wind_direction_10m", "weather_code"])
            metadata_file = self.RAW_WEATHER_DIR / f"current_metadata_{datetime.now(timezone.utc).strftime('%Y%m%d_%H%M%S')}.json"
            with open(metadata_file, "w", encoding="utf-8") as f:
                json.dump(metadata, f, ensure_ascii=False, indent=2)

            return {
                "success": True,
                "data": data,
                "raw_file": raw_file,
                "metadata_file": str(metadata_file),
                "retrieved_at": datetime.now(timezone.utc).isoformat()
            }

        except httpx.TimeoutException:
            return {
                "success": False,
                "error": "Request timeout",
                "retrieved_at": datetime.now(timezone.utc).isoformat()
            }
        except httpx.HTTPError as e:
            return {
                "success": False,
                "error": str(e),
                "retrieved_at": datetime.now(timezone.utc).isoformat()
            }
        except Exception as e:
            return {
                "success": False,
                "error": f"Unexpected error: {str(e)}",
                "retrieved_at": datetime.now(timezone.utc).isoformat()
            }

    @ttl_cache(1800)  # PARALLAX-URBAN: cache successful results 30 min
    def get_forecast(self, days: int = 7) -> Dict[str, Any]:
        """
        Fetch weather forecast from Open-Meteo
        Returns hourly precipitation, temperature, humidity for specified number of days
        """
        params = {
            "latitude": self.LATITUDE,
            "longitude": self.LONGITUDE,
            "hourly": "precipitation,rain,temperature_2m,relative_humidity_2m",
            "daily": "precipitation_sum,temperature_2m_max,temperature_2m_min",
            "timezone": self.TIMEZONE,
            "forecast_days": days
        }

        try:
            response = self.client.get(self.CURRENT_FORECAST_URL, params=params)
            response.raise_for_status()
            data = response.json()
            data["_api_endpoint"] = self.CURRENT_FORECAST_URL

            # Save raw response
            raw_file = self._save_raw_response(data, "forecast", ["precipitation", "rain", "temperature_2m", "relative_humidity_2m"])

            # Create metadata
            metadata = self._create_metadata("forecast", ["precipitation", "rain", "temperature_2m", "relative_humidity_2m"])
            metadata_file = self.RAW_WEATHER_DIR / f"forecast_metadata_{datetime.now(timezone.utc).strftime('%Y%m%d_%H%M%S')}.json"
            with open(metadata_file, "w", encoding="utf-8") as f:
                json.dump(metadata, f, ensure_ascii=False, indent=2)

            return {
                "success": True,
                "data": data,
                "raw_file": raw_file,
                "metadata_file": str(metadata_file),
                "retrieved_at": datetime.now(timezone.utc).isoformat()
            }

        except httpx.TimeoutException:
            return {
                "success": False,
                "error": "Request timeout",
                "retrieved_at": datetime.now(timezone.utc).isoformat()
            }
        except httpx.HTTPError as e:
            return {
                "success": False,
                "error": str(e),
                "retrieved_at": datetime.now(timezone.utc).isoformat()
            }
        except Exception as e:
            return {
                "success": False,
                "error": f"Unexpected error: {str(e)}",
                "retrieved_at": datetime.now(timezone.utc).isoformat()
            }

    def get_historical(
        self,
        start_date: str,
        end_date: str,
        hourly: bool = False
    ) -> Dict[str, Any]:
        """
        Fetch historical weather data from Open-Meteo
        Returns daily (and optionally hourly) weather data for the specified date range
        """
        if hourly:
            params = {
                "latitude": self.LATITUDE,
                "longitude": self.LONGITUDE,
                "start_date": start_date,
                "end_date": end_date,
                "hourly": "precipitation,rain,temperature_2m",
                "timezone": self.TIMEZONE
            }
        else:
            params = {
                "latitude": self.LATITUDE,
                "longitude": self.LONGITUDE,
                "start_date": start_date,
                "end_date": end_date,
                "daily": "precipitation_sum,temperature_2m_max,temperature_2m_min,temperature_2m_mean",
                "timezone": self.TIMEZONE
            }

        try:
            response = self.client.get(self.HISTORICAL_URL, params=params)
            response.raise_for_status()
            data = response.json()
            data["_api_endpoint"] = self.HISTORICAL_URL

            # Save raw response
            data_type = "historical_hourly" if hourly else "historical_daily"
            variables = ["precipitation", "rain", "temperature_2m"] if hourly else ["precipitation_sum", "temperature_2m_max", "temperature_2m_min", "temperature_2m_mean"]
            raw_file = self._save_raw_response(data, data_type, variables)

            # Create metadata
            metadata = self._create_metadata(
                data_type,
                variables,
                date_range={"start_date": start_date, "end_date:": end_date},
                row_count=len(data.get("hourly", {}).get("time", [])) if hourly else len(data.get("daily", {}).get("time", []))
            )
            metadata_file = self.RAW_WEATHER_DIR / "historical" / f"{data_type}_metadata_{datetime.now(timezone.utc).strftime('%Y%m%d_%H%M%S')}.json"
            with open(metadata_file, "w", encoding="utf-8") as f:
                json.dump(metadata, f, ensure_ascii=False, indent=2)

            return {
                "success": True,
                "data": data,
                "raw_file": raw_file,
                "metadata_file": str(metadata_file),
                "retrieved_at": datetime.now(timezone.utc).isoformat()
            }

        except httpx.TimeoutException:
            return {
                "success": False,
                "error": "Request timeout",
                "retrieved_at": datetime.now(timezone.utc).isoformat()
            }
        except httpx.HTTPError as e:
            return {
                "success": False,
                "error": str(e),
                "retrieved_at": datetime.now(timezone.utc).isoformat()
            }
        except Exception as e:
            return {
                "success": False,
                "error": f"Unexpected error: {str(e)}",
                "retrieved_at": datetime.now(timezone.utc).isoformat()
            }
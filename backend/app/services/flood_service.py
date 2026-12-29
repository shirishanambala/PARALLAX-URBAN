"""
Flood Data Service for PARALLAX-URBAN
Provides access to flood-related data from multiple sources:
- APSDMA ArcGIS FeatureServer (static historical layers)
- CWC historical data (not yet downloaded)
- NRSC flood maps (PDF only, not georeferenced)
- Open-Meteo weather data (reused from weather_service)
"""

import httpx
from datetime import datetime
from typing import Dict, Any, Optional
import json
import os
from pathlib import Path

from .weather_service import WeatherService


class FloodService:
    """Service for fetching and processing flood data from multiple sources"""

    # APSDMA FeatureServer endpoint
    APSDMA_FEATURESERVER_URL = "https://apsdmagis.ap.gov.in/gisserver/rest/services/Hosted/NP_Hazard/FeatureServer"

    # Study area bounding box (Ajit Singh Nagar, Vijayawada)
    BBOX = {
        "min_lon": 80.6304977,
        "min_lat": 16.5294512,
        "max_lon": 80.6504977,
        "max_lat": 16.5494512
    }

    def __init__(self):
        """Initialize flood service with weather service for rainfall data"""
        self.weather_service = WeatherService()
        self.http_client = httpx.Client(timeout=30.0)

    def get_flood_overview(self) -> Dict[str, Any]:
        """
        Get overview of all available flood data sources

        Returns:
            Dictionary with status of all flood data sources
        """
        return {
            "success": True,
            "timestamp": datetime.utcnow().isoformat(),
            "study_area": {
                "name": "Ajit Singh Nagar, Vijayawada, Andhra Pradesh, India",
                "bounding_box": self.BBOX,
                "area_km2": 4.8
            },
            "data_sources": {
                "weather_rainfall": {
                    "status": "available",
                    "description": "Current and forecast rainfall from Open-Meteo",
                    "live": True,
                    "provenance": "live_api",
                    "source": "Open-Meteo (ERA5/ERA5-Land reanalysis)"
                },
                "apsdma_static_layers": {
                    "status": "available",
                    "description": "Static historical flood zones and breach locations",
                    "live": False,
                    "provenance": "static_historical",
                    "source": "APSDMA ArcGIS FeatureServer",
                    "layers": [
                        "budameru_breaches_2024 (21 points)",
                        "krishna_flood_areas (884 polygons)",
                        "krishna_flood_village_lc (village classification)"
                    ]
                },
                "cwc_river_levels": {
                    "status": "historical_available",
                    "description": "Historical water levels via NWDP CSV download",
                    "live": False,
                    "provenance": "historical_download",
                    "source": "CWC National Water Data Portal",
                    "coverage": "Krishna basin (1961-2025)",
                    "note": "Live data available only via manual dashboard (aff.india-water.gov.in)"
                },
                "cwc_live_forecast": {
                    "status": "manual_access_only",
                    "description": "Live water levels and 7-day forecast",
                    "live": True,
                    "provenance": "manual_dashboard",
                    "source": "CWC Flood Forecast Dashboard",
                    "url": "https://aff.india-water.gov.in/table.php",
                    "note": "No public API available"
                },
                "nrsc_flood_maps": {
                    "status": "pdf_only",
                    "description": "September 2024 Vijayawada flood maps",
                    "live": False,
                    "provenance": "historical_pdf",
                    "source": "NRSC/ISRO",
                    "dates": ["2024-09-01", "2024-09-06", "2024-09-11", "2024-09-12", "2024-09-13"],
                    "note": "PDF format, not georeferenced, no programmatic access"
                },
                "budameru_monitoring": {
                    "status": "unavailable",
                    "description": "Continuous Budameru river water level monitoring",
                    "live": False,
                    "provenance": "not_available",
                    "note": "No dedicated Budameru gauge station identified"
                }
            },
            "limitations": [
                "Live river level data not available via API (manual dashboard only)",
                "No Budameru continuous monitoring identified",
                "NRSC flood maps are PDF only (not georeferenced)",
                "CWC historical data requires manual CSV download",
                "Weather data is model-based reanalysis, not direct ground measurements",
                "Coordinate offset: API snapped coordinates ~1.6 km from requested location"
            ]
        }

    def get_apsdma_layer(self, layer_id: int) -> Dict[str, Any]:
        """
        Query APSDMA FeatureServer for a specific layer

        Args:
            layer_id: Layer ID (0=budameru_breaches_2024, 18=krishna_flood_areas, etc.)

        Returns:
            Dictionary with layer data or error
        """
        try:
            # Query the layer with spatial filter for study area
            params = {
                "where": "1=1",
                "outFields": "*",
                "geometry": f"{self.BBOX['min_lon']},{self.BBOX['min_lat']},{self.BBOX['max_lon']},{self.BBOX['max_lat']}",
                "geometryType": "esriGeometryEnvelope",
                "inSR": "4326",
                "spatialRel": "esriSpatialRelIntersects",
                "returnGeometry": True,
                "f": "json"
            }

            response = self.http_client.get(
                f"{self.APSDMA_FEATURESERVER_URL}/{layer_id}",
                params=params
            )
            response.raise_for_status()

            data = response.json()

            return {
                "success": True,
                "layer_id": layer_id,
                "source": "APSDMA ArcGIS FeatureServer",
                "retrieved_at": datetime.utcnow().isoformat(),
                "provenance": "static_historical",
                "data_type": "spatial_layer",
                "record_count": data.get("features", []),
                "metadata": {
                    "layer_name": data.get("name", f"Layer {layer_id}"),
                    "geometry_type": data.get("geometryType"),
                    "fields": data.get("fields", [])
                }
            }

        except Exception as e:
            return {
                "success": False,
                "error": str(e),
                "layer_id": layer_id,
                "source": "APSDMA ArcGIS FeatureServer",
                "retrieved_at": datetime.utcnow().isoformat()
            }

    def get_rainfall_data(self) -> Dict[str, Any]:
        """
        Get current and forecast rainfall data (reuses weather service)

        Returns:
            Dictionary with rainfall data from Open-Meteo
        """
        # Get current weather
        current_result = self.weather_service.get_current_weather()

        # Get forecast
        forecast_result = self.weather_service.get_forecast(days=7)

        return {
            "success": True,
            "source": "Open-Meteo API",
            "retrieved_at": datetime.utcnow().isoformat(),
            "provenance": "live_api",
            "data_type": "rainfall",
            "current": {
                "precipitation_mm": current_result.get("data", {}).get("current", {}).get("precipitation", 0),
                "rain_mm": current_result.get("data", {}).get("current", {}).get("rain", 0),
                "timestamp": current_result.get("data", {}).get("current", {}).get("time")
            },
            "forecast": {
                "days": 7,
                "daily_precipitation_sum": forecast_result.get("data", {}).get("daily", {}).get("precipitation_sum", []),
                "hourly_precipitation": forecast_result.get("data", {}).get("hourly", {}).get("precipitation", [])
            },
            "limitations": [
                "Model-based reanalysis (ERA5/ERA5-Land), not direct ground measurements",
                "Single coordinate does not represent rainfall variation across 4.8 km² study area",
                "Coordinate offset: ~1.6 km from requested Ajit Singh Nagar center"
            ]
        }

    def get_historical_rainfall(self, start_date: str, end_date: str) -> Dict[str, Any]:
        """
        Get historical rainfall data (reuses weather service)

        Args:
            start_date: Start date in YYYY-MM-DD format
            end_date: End date in YYYY-MM-DD format

        Returns:
            Dictionary with historical rainfall data
        """
        result = self.weather_service.get_historical(start_date, end_date, hourly=False)

        return {
            "success": result.get("success", False),
            "source": "Open-Meteo Historical API",
            "retrieved_at": datetime.utcnow().isoformat(),
            "provenance": "historical_api",
            "data_type": "historical_rainfall",
            "date_range": {
                "start_date": start_date,
                "end_date": end_date
            },
            "data": result.get("data", {}),
            "error": result.get("error") if not result.get("success") else None
        }

    def close(self):
        """Close HTTP client"""
        self.http_client.close()

    def get_local_apsdma_layer(self, layer_name: str) -> Dict[str, Any]:
        """
        Get locally validated APSDMA layer from processed data directory

        Args:
            layer_name: Name of the layer (krishna_flood_areas, budameru_breaches_2024, 
                       floodforecast_points, reservoir_flood_zones)

        Returns:
            Dictionary with GeoJSON data or error
        """
        try:
            # Get project root
            project_root = Path(__file__).parent.parent.parent.parent
            processed_path = project_root / "data" / "processed" / "flood" / "apsdma"
            
            # Build file path
            file_path = processed_path / f"{layer_name}_filtered.geojson"
            
            if not file_path.exists():
                return {
                    "success": False,
                    "error": f"Processed file not found: {layer_name}_filtered.geojson",
                    "layer_name": layer_name,
                    "note": "Run spatial validation first to generate filtered datasets"
                }
            
            # Read GeoJSON file
            with open(file_path, 'r', encoding='utf-8') as f:
                geojson_data = json.load(f)
            
            feature_count = len(geojson_data.get("features", []))
            
            return {
                "success": True,
                "layer_name": layer_name,
                "source": "APSDMA ArcGIS FeatureServer (locally validated)",
                "provenance": "locally_downloaded_and_validated",
                "data_type": "spatial_layer",
                "file_path": str(file_path),
                "feature_count": feature_count,
                "study_area_intersection": f"{feature_count} features intersect Ajit Singh Nagar boundary",
                "retrieved_at": datetime.utcnow().isoformat(),
                "geojson": geojson_data,
                "metadata": {
                    "original_source": "APSDMA ArcGIS FeatureServer",
                    "download_date": "2026-12-13",
                    "spatial_validation_date": "2026-12-13",
                    "crs": "EPSG:4326 (WGS84)",
                    "study_area": "Ajit Singh Nagar, Vijayawada, Andhra Pradesh",
                    "study_area_bbox": self.BBOX,
                    "intersection_percentage": f"{(feature_count / self._get_original_count(layer_name) * 100):.2f}%" if self._get_original_count(layer_name) > 0 else "N/A"
                }
            }
        
        except Exception as e:
            return {
                "success": False,
                "error": str(e),
                "layer_name": layer_name,
                "source": "APSDMA ArcGIS FeatureServer (locally validated)"
            }
    
    def _get_original_count(self, layer_name: str) -> int:
        """Get original feature count before spatial filtering"""
        original_counts = {
            "krishna_flood_areas": 884,
            "budameru_breaches_2024": 21,
            "floodforecast_points": 198,
            "reservoir_flood_zones": 5000
        }
        return original_counts.get(layer_name, 0)
    
    def get_local_apsdma_summary(self) -> Dict[str, Any]:
        """
        Get summary of all locally validated APSDMA layers

        Returns:
            Dictionary with summary of all processed APSDMA datasets
        """
        try:
            layers = ["krishna_flood_areas", "budameru_breaches_2024", "floodforecast_points", "reservoir_flood_zones"]
            summary = {}
            
            for layer_name in layers:
                result = self.get_local_apsdma_layer(layer_name)
                summary[layer_name] = {
                    "available": result.get("success", False),
                    "feature_count": result.get("feature_count", 0),
                    "intersection_percentage": result.get("metadata", {}).get("intersection_percentage", "N/A"),
                    "error": result.get("error") if not result.get("success") else None
                }
            
            return {
                "success": True,
                "timestamp": datetime.utcnow().isoformat(),
                "study_area": {
                    "name": "Ajit Singh Nagar, Vijayawada, Andhra Pradesh, India",
                    "bounding_box": self.BBOX,
                    "area_km2": 4.8
                },
                "layers": summary,
                "total_layers": len(layers),
                "layers_with_data": sum(1 for l in summary.values() if l["available"]),
                "spatial_validation_date": "2026-12-13",
                "limitations": [
                    "APSDMA data is regional (Krishna River basin level), not neighbourhood-specific",
                    "Only features intersecting Ajit Singh Nagar boundary are included",
                    "Small intersection percentage indicates limited neighbourhood-level coverage",
                    "No flood depth or severity information in attributes",
                    "No temporal information indicating when each flood event occurred"
                ]
            }
        
        except Exception as e:
            return {
                "success": False,
                "error": str(e),
                "timestamp": datetime.utcnow().isoformat()
            }

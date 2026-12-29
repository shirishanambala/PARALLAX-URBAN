"""
Traffic Data Service for PARALLAX-URBAN
Provides information about available traffic data sources and OSM road network
"""

import json
from datetime import datetime
from pathlib import Path
from typing import Dict, List, Optional

from ..services.weather_service import WeatherService


class TrafficService:
    """
    Traffic data service for PARALLAX-URBAN

    This service provides:
    - Information about available traffic data sources
    - OSM road network statistics
    - Historical flood-related traffic events
    - Current data availability status

    Note: Live traffic data is not available via free APIs.
    This service provides source information and architecture preparation
    for future traffic data integration when sources become available.
    """

    def __init__(self):
        self.project_root = Path(__file__).parent.parent.parent.parent
        self.osm_data_path = self.project_root / "data" / "processed" / "osm" / "ajit_singh_nagar_lines.geojson"
        self.weather_service = WeatherService()

    def get_traffic_overview(self) -> Dict:
        """
        Get overview of all available traffic data sources

        Returns:
            Status of all traffic data sources including:
            - Live traffic APIs (paid/manual access only)
            - Historical traffic data (limited)
            - Event-related traffic (documented from reports)
            - OSM road network (available)
        """
        # Load OSM road network for statistics
        osm_stats = self._get_osm_statistics()

        return {
            "success": True,
            "timestamp": datetime.utcnow().isoformat(),
            "study_area": {
                "name": "Ajit Singh Nagar, Vijayawada, Andhra Pradesh, India",
                "bounding_box": {
                    "min_lon": 80.6304977,
                    "min_lat": 16.5294512,
                    "max_lon": 80.6504977,
                    "max_lat": 16.5494512
                },
                "area_km2": 4.8
            },
            "data_sources": {
                "live_traffic_apis": {
                    "status": "paid_only",
                    "description": "Live traffic data available via paid APIs only",
                    "sources": [
                        {
                            "provider": "Google Maps Platform",
                            "url": "https://mapsplatform.google.com/",
                            "pricing": "India-specific pricing: 70,000 free calls/month, then $1.50 per 1,000 calls (Essentials)",
                            "historical_data": "Available via paid historical traffic API",
                            "update_frequency": "Real-time",
                            "geographic_coverage": "Global (including Vijayawada)",
                            "authentication": "API key required",
                            "licensing": "Paid subscription",
                            "suitable_for_research": "Yes, with paid subscription"
                        },
                        {
                            "provider": "Mappls (MapmyIndia)",
                            "url": "https://about.mappls.com/traffic/",
                            "pricing": "Paid subscription (contact for pricing)",
                            "historical_data": "Available via Traffic APIs",
                            "update_frequency": "Real-time (updated every 30 seconds)",
                            "geographic_coverage": "India-specific (extensive coverage)",
                            "authentication": "API key required",
                            "licensing": "Paid subscription",
                            "suitable_for_research": "Yes, with paid subscription"
                        },
                        {
                            "provider": "TomTom Traffic API",
                            "url": "https://www.tomtom.com/products/traffic-apis/",
                            "pricing": "Paid subscription",
                            "historical_data": "Available via Traffic Stats API",
                            "update_frequency": "Real-time (updated every 30 seconds)",
                            "geographic_coverage": "Global (3.5 billion km coverage)",
                            "authentication": "API key required",
                            "licensing": "Paid subscription",
                            "suitable_for_research": "Yes, with paid subscription"
                        },
                        {
                            "provider": "HERE Traffic API",
                            "url": "https://developer.here.com/products/traffic",
                            "pricing": "Paid subscription",
                            "historical_data": "Available",
                            "update_frequency": "Real-time",
                            "geographic_coverage": "Global",
                            "authentication": "API key required",
                            "licensing": "Paid subscription",
                            "suitable_for_research": "Yes, with paid subscription"
                        }
                    ],
                    "provenance": "commercial_api",
                    "live": True,
                    "note": "No free tier available for research use. Paid subscription required."
                },
                "government_traffic_sources": {
                    "status": "manual_dashboard_only",
                    "description": "Government traffic information available via manual dashboards",
                    "sources": [
                        {
                            "provider": "NTR Police Commissionerate",
                            "url": "https://ntr-police-traffic-updates.pages.dev",
                            "data_available": "Traffic updates, heavy vehicle routes, parking information, road closures, diversions",
                            "update_frequency": "Manual updates",
                            "geographic_coverage": "Vijayawada city",
                            "authentication": "Public access",
                            "licensing": "Public information",
                            "suitable_for_research": "Yes, but manual access only",
                            "api_access": "No public API available"
                        },
                        {
                            "provider": "ASTraM Citizen App",
                            "url": "Mobile app (not public API)",
                            "data_available": "Live traffic updates, paid parking information, traffic density",
                            "update_frequency": "Real-time",
                            "geographic_coverage": "Vijayawada city",
                            "authentication": "Mobile app only",
                            "licensing": "Citizen app (internal police platform)",
                            "suitable_for_research": "No (app access only, no API)",
                            "api_access": "No public API available"
                        }
                    ],
                    "provenance": "manual_dashboard",
                    "live": True,
                    "note": "No public API available for programmatic access. Data accessible via manual website/app only."
                },
                "historical_traffic_data": {
                    "status": "limited_research_datasets",
                    "description": "Historical traffic data available via research datasets",
                    "sources": [
                        {
                            "provider": "HuggingFace Dataset",
                            "url": "https://huggingface.co/Charansaiponnada/vijayawada-traffic-accessibility-v2-fixed",
                            "data_available": "Vijayawada traffic accessibility data",
                            "time_period": "Not specified",
                            "licensing": "Apache-2.0",
                            "suitable_for_research": "Yes",
                            "note": "Dataset details not fully indexed, requires investigation"
                        },
                        {
                            "provider": "Urban Traffic Crash Analysis Research",
                            "url": "Academic paper (DOI: 10.35784/iapgos.5350)",
                            "data_available": "Road accident data for Vijayawada (2019-2021), 12,000+ records",
                            "time_period": "2019-2021",
                            "licensing": "Academic research",
                            "suitable_for_research": "Yes, but requires data access request",
                            "note": "Dataset collected by Velagapudi Ramakrishna Siddhartha Engineering College"
                        },
                        {
                            "provider": "Indian Traffic Trajectory Data",
                            "url": "DOI: 10.13140/rg.2.2.23232.25601",
                            "data_available": "Extended trajectory data from Indian traffic at three flow conditions",
                            "time_period": "Not specified",
                            "licensing": "Research dataset",
                            "suitable_for_research": "Yes",
                            "note": "General Indian traffic data, not Vijayawada-specific"
                        }
                    ],
                    "provenance": "historical_research",
                    "live": False,
                    "note": "Limited historical datasets available. Comprehensive historical traffic time series not publicly available."
                },
                "osm_road_network": {
                    "status": "available",
                    "description": "OpenStreetMap road network available",
                    "statistics": osm_stats,
                    "provenance": "osm_data",
                    "live": False,
                    "note": "Static road network geometry. No traffic speed or congestion data in OSM."
                },
                "event_related_traffic": {
                    "status": "documented_from_reports",
                    "description": "Event-related traffic disruptions documented from news reports",
                    "september_2024_flood": {
                        "date_range": "2024-08-31 to 2024-09-03",
                        "affected_routes": [
                            "National Highway 65 (Vijayawada-Hyderabad) - 30-hour closure",
                            "National Highway (Vijayawada-Khammam) - Suspended",
                            "National Highway (Eluru-Vijayawada) - Suspended"
                        ],
                        "closure_reason": "Munneru river overflow at Itavaram village, Paleru stream overflow",
                        "bridge_damage": "Garikapadu Paleti bridge on national highway (one side collapsed)",
                        "recovery": "Traffic resumed on September 3, 2024 after flood receded",
                        "sources": [
                            "The Hindu (September 1, 2024)",
                            "Times of India (September 3, 2024)",
                            "Hindu BusinessLine (September 3, 2024)",
                            "NDMA Situation Reports (September 2-3, 2024)"
                        ]
                    },
                    "provenance": "news_reports",
                    "live": False,
                    "note": "Event data documented from news reports. No real-time event API available."
                }
            },
            "limitations": [
                "Live traffic data not available via free APIs (paid subscription required)",
                "Government traffic sources provide manual dashboard access only (no API)",
                "Historical traffic data limited to research datasets (comprehensive time series not available)",
                "OSM road network is static geometry only (no traffic speed or congestion)",
                "Event-related traffic data is documented from reports (not real-time)",
                "No live vehicle count, speed, or congestion data available without paid subscription",
                "No real-time incident or accident data available via API"
            ],
            "flood_traffic_relationship": {
                "status": "documented_from_reports",
                "description": "Flood-traffic relationship documented from September 2024 event",
                "mechanism": "River overflow causes highway closure",
                "affected_infrastructure": "National Highway 65, bridges",
                "recovery_time": "30 hours for highway reopening",
                "data_gaps": [
                    "No spatial layer of flood-affected roads available",
                    "No real-time flood-traffic impact monitoring",
                    "No neighborhood-level flood-traffic impact data for Ajit Singh Nagar"
                ]
            }
        }

    def _get_osm_statistics(self) -> Dict:
        """
        Get OSM road network statistics

        Returns:
            Dictionary with road network statistics
        """
        try:
            with open(self.osm_data_path, 'r', encoding='utf-8') as f:
                geojson = json.load(f)

            features = geojson.get('features', [])

            # Count by highway type
            highway_counts = {}
            railway_count = 0
            total_length_km = 0.0

            for feature in features:
                props = feature.get('properties', {})

                # Count road types
                highway = props.get('highway')
                if highway:
                    highway_counts[highway] = highway_counts.get(highway, 0) + 1

                # Count railways
                railway = props.get('railway')
                if railway:
                    railway_count += 1

                # Calculate length (simplified)
                coords = feature.get('geometry', {}).get('coordinates', [])
                if len(coords) >= 2:
                    for i in range(len(coords) - 1):
                        lon1, lat1 = coords[i]
                        lon2, lat2 = coords[i + 1]
                        # Haversine formula approximation
                        import math
                        R = 6371  # Earth radius in km
                        dlat = math.radians(lat2 - lat1)
                        dlon = math.radians(lon2 - lon1)
                        a = (math.sin(dlat/2)**2 +
                             math.cos(math.radians(lat1)) * math.cos(math.radians(lat2)) *
                             math.sin(dlon/2)**2)
                        c = 2 * math.atan2(math.sqrt(a), math.sqrt(1-a))
                        total_length_km += R * c

            return {
                "total_features": len(features),
                "road_segments": sum(highway_counts.values()),
                "railway_segments": railway_count,
                "total_length_km": round(total_length_km, 2),
                "highway_types": highway_counts,
                "named_roads": sum(1 for f in features if f.get('properties', {}).get('name'))
            }
        except Exception as e:
            return {
                "error": f"Failed to load OSM data: {str(e)}",
                "total_features": 0,
                "road_segments": 0,
                "railway_segments": 0,
                "total_length_km": 0,
                "highway_types": {},
                "named_roads": 0
            }

    def get_road_network(self) -> Dict:
        """
        Get OSM road network information

        Returns:
            Road network statistics and sample data
        """
        osm_stats = self._get_osm_statistics()

        return {
            "success": True,
            "source": "OpenStreetMap",
            "data_type": "road_network",
            "provenance": "static_osm",
            "timestamp": datetime.utcnow().isoformat(),
            "statistics": osm_stats,
            "data_availability": {
                "road_geometry": "Available",
                "road_classification": "Available (tertiary, residential, service, track, etc.)",
                "road_names": "Partial (some roads named)",
                "traffic_speed": "Not available in OSM",
                "traffic_congestion": "Not available in OSM",
                "traffic_volume": "Not available in OSM",
                "real_time_updates": "Not available (static data)"
            },
            "limitations": [
                "OSM is static geometry only (no traffic data)",
                "No traffic speed or congestion information",
                "No vehicle count or volume data",
                "No real-time updates",
                "Road names are incomplete (many unnamed roads)",
                "Data quality depends on OSM contributors"
            ]
        }

    def get_rainfall_for_traffic(self) -> Dict:
        """
        Get rainfall data relevant for traffic analysis

        Returns:
            Current and forecast rainfall data
        """
        # Reuse weather service
        current = self.weather_service.get_current_weather()
        forecast = self.weather_service.get_forecast()

        return {
            "success": True,
            "source": "Open-Meteo API",
            "data_type": "rainfall_for_traffic",
            "provenance": "live_api",
            "timestamp": datetime.utcnow().isoformat(),
            "current": {
                "precipitation_mm": current.get("data", {}).get("current", {}).get("precipitation", 0),
                "rain_mm": current.get("data", {}).get("current", {}).get("rain", 0),
                "timestamp": current.get("data", {}).get("current", {}).get("time", "")
            },
            "forecast": {
                "daily_precipitation_sum": forecast.get("data", {}).get("daily", {}).get("precipitation_sum", [])[:7],
                "days": 7
            },
            "traffic_relevance": {
                "note": "Heavy rainfall can cause traffic congestion and road closures",
                "historical_context": "September 2024: 334.2 mm rainfall caused NH-65 closure for 30 hours",
                "disclaimer": "Rainfall alone does not establish traffic impact. Requires local observations."
            },
            "limitations": [
                "Weather data is model-based reanalysis, not direct ground measurements",
                "Single coordinate does not represent rainfall variation across 4.8 km²",
                "Rainfall-traffic relationship requires local observations",
                "No direct traffic impact prediction from rainfall alone"
            ]
        }

    def get_historical_flood_traffic_events(self) -> Dict:
        """
        Get historical flood-related traffic events

        Returns:
            Documented flood-traffic events from news reports
        """
        return {
            "success": True,
            "data_type": "historical_flood_traffic_events",
            "provenance": "news_reports",
            "timestamp": datetime.utcnow().isoformat(),
            "september_2024_event": {
                "date_range": "2024-08-31 to 2024-09-03",
                "rainfall": {
                    "vijayawada_city": "334.2 mm (957.6% excess)",
                    "prakasam_barrage_peak": "177.2 mm on 2024-08-31"
                },
                "river_conditions": {
                    "krishna_river": "Water level 19.512 m (above danger level 19.332 m)",
                    "munneru_river": "Overflow at Itavaram village",
                    "paleru_stream": "Overflow at Paleru Bridge"
                },
                "traffic_impact": {
                    "nh65_vijayawada_hyderabad": {
                        "status": "Closed for 30 hours",
                        "closure_start": "September 1, 2024",
                        "closure_end": "September 3, 2024",
                        "reason": "Munneru river overflow at Itavaram",
                        "recovery": "Traffic resumed after flood receded"
                    },
                    "nh_vijayawada_khammam": {
                        "status": "Suspended",
                        "reason": "Rivers and streams overflowing on main roads"
                    },
                    "nh_eluru_vijayawada": {
                        "status": "Suspended",
                        "reason": "Rivers and streams overflowing on main roads"
                    },
                    "bridge_damage": {
                        "location": "Garikapadu Paleti bridge on national highway",
                        "damage": "One side collapsed due to Paleru stream force",
                        "impact": "Vehicle movements towards Hyderabad halted for assessment"
                    }
                },
                "infrastructure_impact": {
                    "roads_blocked_statewide": "916 roads (NH: 2, SH: 66, Panchayat: 758, Other: 88)",
                    "affected_districts": ["NTR", "Krishna", "Guntur", "Bapatla"],
                    "population_affected": "8,007,150 (statewide)"
                },
                "sources": [
                    "The Hindu (September 1, 2024)",
                    "Times of India (September 3, 2024)",
                    "Hindu BusinessLine (September 3, 2024)",
                    "NDMA Situation Reports (September 2-3, 2024)"
                ]
            },
            "data_gaps": [
                "No spatial layer of flood-affected roads available",
                "No traffic volume or congestion data during flood",
                "No neighborhood-level impact data for Ajit Singh Nagar",
                "No alternative route analysis data"
            ],
            "limitations": [
                "Data documented from news reports (not verified traffic sensors)",
                "No quantitative traffic impact metrics",
                "No Ajit Singh Nagar-specific data"
            ]
        }

    def close(self):
        """Cleanup resources"""
        if self.weather_service:
            self.weather_service.close()

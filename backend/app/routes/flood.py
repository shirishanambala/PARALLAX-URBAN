"""
Flood API Routes for PARALLAX-URBAN
Provides endpoints for flood data from multiple sources
"""

from fastapi import APIRouter, HTTPException, Query
from datetime import datetime
from typing import Optional

from ..services.flood_service import FloodService

router = APIRouter(prefix="/api/flood", tags=["Flood"])

# Initialize flood service
flood_service = FloodService()


@router.get("/overview")
async def get_flood_overview():
    """
    Get overview of all available flood data sources

    Returns:
        Status of all flood data sources including:
        - Weather rainfall (Open-Meteo)
        - APSDMA static layers
        - CWC river levels
        - NRSC flood maps
        - Budameru monitoring
    """
    result = flood_service.get_flood_overview()
    return result


@router.get("/rainfall")
async def get_rainfall():
    """
    Get current and forecast rainfall data

    Returns:
        - Current precipitation and rain
        - 7-day forecast precipitation
        - Data provenance and limitations
    """
    result = flood_service.get_rainfall_data()

    if not result["success"]:
        raise HTTPException(
            status_code=503,
            detail=f"Rainfall service unavailable: {result.get('error', 'Unknown error')}"
        )

    return result


@router.get("/rainfall/historical")
async def get_historical_rainfall(
    start_date: str = Query(..., description="Start date in YYYY-MM-DD format"),
    end_date: str = Query(..., description="End date in YYYY-MM-DD format")
):
    """
    Get historical rainfall data

    Parameters:
        - start_date: Start date in YYYY-MM-DD format
        - end_date: End date in YYYY-MM-DD format

    Returns:
        Historical daily precipitation data with provenance
    """
    # Validate date format
    try:
        start_dt = datetime.strptime(start_date, "%Y-%m-%d")
        end_dt = datetime.strptime(end_date, "%Y-%m-%d")
    except ValueError:
        raise HTTPException(
            status_code=400,
            detail="Invalid date format. Use YYYY-MM-DD format."
        )

    # Validate date range
    if start_dt >= end_dt:
        raise HTTPException(
            status_code=400,
            detail="Start date must be before end date."
        )

    result = flood_service.get_historical_rainfall(start_date, end_date)

    if not result["success"]:
        raise HTTPException(
            status_code=503,
            detail=f"Historical rainfall service unavailable: {result.get('error', 'Unknown error')}"
        )

    return result


@router.get("/apsdma/layer/{layer_id}")
async def get_apsdma_layer(layer_id: int):
    """
    Query APSDMA FeatureServer for a specific layer

    Parameters:
        - layer_id: Layer ID
            - 0: budameru_breaches_2024
            - 18: krishna_flood_areas
            - 19: krishna_flood_village_lc
            - 22: reservoir_flood_zones

    Returns:
        Layer data with spatial filter for Ajit Singh Nagar study area
    """
    result = flood_service.get_apsdma_layer(layer_id)

    if not result["success"]:
        raise HTTPException(
            status_code=503,
            detail=f"APSDMA service unavailable: {result.get('error', 'Unknown error')}"
        )

    return result


@router.get("/river-levels")
async def get_river_levels():
    """
    Get river level information

    Returns:
        Status of river level data sources
        Note: Live data not available via API (manual dashboard only)
    """
    return {
        "success": True,
        "source": "CWC",
        "data_type": "river_levels",
        "live_data": {
            "status": "manual_access_only",
            "description": "Live water levels and 7-day forecast available via manual dashboard",
            "url": "https://aff.india-water.gov.in/table.php",
            "update_frequency": "Every 3 hours",
            "note": "No public API available for programmatic access"
        },
        "historical_data": {
            "status": "available_via_download",
            "description": "Historical water levels available via NWDP CSV download",
            "url": "https://nwdp.nwic.gov.in/dataset/river-water-level-telemetry-hourly-central-water-commission-cwc",
            "coverage": "Krishna basin (1961-2025)",
            "note": "Requires manual download, station codes not yet identified"
        },
        "krishna_basin_stations": {
            "vijayawada": {
                "status": "level_monitoring",
                "river": "Krishna",
                "district": "Krishna",
                "hfl_m": 19.332,
                "source": "CWC Flood Forecasting Sites 2019"
            },
            "prakasam_barrage": {
                "status": "mentioned_in_documentation",
                "river": "Krishna",
                "note": "Station code not identified, requires CSV download"
            }
        },
        "budameru_monitoring": {
            "status": "unavailable",
            "description": "No dedicated Budameru water level gauge identified",
            "note": "Budameru breaches documented in APSDMA static layer (budameru_breaches_2024)"
        },
        "retrieved_at": datetime.utcnow().isoformat()
    }


@router.get("/alerts")
async def get_flood_alerts():
    """
    Get flood alert information

    Returns:
        Status of flood alert sources
        Note: Live alerts not available via API
    """
    return {
        "success": True,
        "source": "APSDMA",
        "data_type": "flood_alerts",
        "live_alerts": {
            "status": "manual_access_only",
            "description": "Live flood alerts available via APSDMA dashboards",
            "urls": [
                "https://apsdmagis.ap.gov.in/weather-watch/portal-home.html",
                "https://apsdmagis.ap.gov.in/reservoirs/cwc-forecast.html"
            ],
            "note": "No public API available for programmatic access"
        },
        "apsdma_static_layers": {
            "status": "available",
            "description": "Static historical flood zones available via ArcGIS FeatureServer",
            "url": "https://apsdmagis.ap.gov.in/gisserver/rest/services/Hosted/NP_Hazard/FeatureServer",
            "layers": [
                "budameru_breaches_2024 (21 points)",
                "krishna_flood_areas (884 polygons)",
                "krishna_flood_village_lc (village classification)"
            ],
            "note": "These are static historical layers, not live alerts"
        },
        "retrieved_at": datetime.utcnow().isoformat()
    }


@router.get("/extent")
async def get_flood_extent():
    """
    Get flood extent information

    Returns:
        Status of flood extent data sources
        Note: Satellite flood maps are PDF only (not georeferenced)
    """
    return {
        "success": True,
        "source": "NRSC/ISRO",
        "data_type": "flood_extent",
        "satellite_maps": {
            "status": "pdf_only",
            "description": "September 2024 Vijayawada flood maps available as PDF",
            "provider": "NRSC/ISRO",
            "dates": [
                "2024-09-01 (CAS500-1)",
                "2024-09-06 (TerraSAR X)",
                "2024-09-11 (Resourcesat-2 AWiFS)",
                "2024-09-12 (Sentinel-1A SAR)",
                "2024-09-13 (Sentinel-1A SAR)"
            ],
            "urls": [
                "https://ndem.nrsc.gov.in/documents/Disaster_Document/2024/AP/",
                "https://apsac.ap.gov.in/?page_id=7308"
            ],
            "format": "PDF",
            "note": "Not georeferenced, no programmatic access, neighbourhood-level overlap not verified"
        },
        "neighbourhood_overlap": {
            "status": "unverified",
            "description": "Ajit Singh Nagar neighbourhood-level flood overlap not verified",
            "reason": "PDF maps require georeferencing with GIS tools (not available)",
            "note": "Narrative reports mention Ajit Singh Nagar affected, but spatial overlap not confirmed"
        },
        "retrieved_at": datetime.utcnow().isoformat()
    }


@router.get("/history")
async def get_flood_history():
    """
    Get historical flood information

    Returns:
        Historical flood event information for Vijayawada
    """
    return {
        "success": True,
        "data_type": "historical_floods",
        "september_2024_event": {
            "date_range": "2024-08-27 to 2024-09-04",
            "rainfall": {
                "prakasam_barrage_peak": "177.2 mm on 2024-08-31",
                "vijayawada_peak": "122 mm",
                "ntr_district": "345.6 mm (836.6% excess)",
                "vijayawada_city": "334.2 mm (957.6% excess)"
            },
            "river_conditions": {
                "krishna_river": "Highest inflow 11.43 lakh cusecs",
                "prakasam_barrage": "Water level crossed 12 feet FRL"
            },
            "budameru": {
                "peak_discharge": "1,550 m³/s",
                "breach_location": "Velagaleru Head Regulator",
                "breach_description": "Budameru breach documented in APSDMA static layer"
            },
            "satellite_maps": {
                "provider": "NRSC/ISRO",
                "dates": ["2024-09-01", "2024-09-06", "2024-09-11", "2024-09-12", "2024-09-13"],
                "satellites": ["CAS500-1", "TerraSAR X", "Resourcesat-2 AWiFS", "Sentinel-1A SAR"]
            },
            "sources": [
                "IMD rain gauge data",
                "CWC water level data",
                "NRSC satellite imagery",
                "APSAC Budameru modelling report"
            ]
        },
        "historical_context": {
            "cwc_krishna_data": "Available 1961-2025 via NWDP CSV download",
            "weather_rainfall": "Available 2022-2024 via Open-Meteo Historical API",
            "note": "Historical time series data requires manual download and processing"
        },
        "retrieved_at": datetime.utcnow().isoformat()
    }


@router.get("/local/layer/{layer_name}")
async def get_local_apsdma_layer(layer_name: str):
    """
    Get locally validated APSDMA layer from processed data directory

    Parameters:
        - layer_name: Name of the layer
            - krishna_flood_areas
            - budameru_breaches_2024
            - floodforecast_points
            - reservoir_flood_zones

    Returns:
        GeoJSON data for the layer with features intersecting Ajit Singh Nagar boundary
    """
    # Validate layer name
    valid_layers = ["krishna_flood_areas", "budameru_breaches_2024", "floodforecast_points", "reservoir_flood_zones"]
    if layer_name not in valid_layers:
        raise HTTPException(
            status_code=400,
            detail=f"Invalid layer name. Valid layers: {', '.join(valid_layers)}"
        )
    
    result = flood_service.get_local_apsdma_layer(layer_name)
    
    if not result["success"]:
        raise HTTPException(
            status_code=404,
            detail=f"Layer not available: {result.get('error', 'Unknown error')}"
        )
    
    return result


@router.get("/local/summary")
async def get_local_apsdma_summary():
    """
    Get summary of all locally validated APSDMA layers

    Returns:
        Summary of all processed APSDMA datasets with feature counts and intersection percentages
    """
    result = flood_service.get_local_apsdma_summary()
    
    if not result["success"]:
        raise HTTPException(
            status_code=503,
            detail=f"Unable to retrieve summary: {result.get('error', 'Unknown error')}"
        )
    
    return result

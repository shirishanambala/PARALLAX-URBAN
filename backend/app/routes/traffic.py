"""
Traffic API Routes for PARALLAX-URBAN
Provides endpoints for traffic data sources and road network information
"""

from fastapi import APIRouter, HTTPException
from datetime import datetime
from typing import Optional

from ..services.traffic_service import TrafficService

router = APIRouter(prefix="/api/traffic", tags=["Traffic"])

# Initialize traffic service
traffic_service = TrafficService()


@router.get("/overview")
async def get_traffic_overview():
    """
    Get overview of all available traffic data sources

    Returns:
        Status of all traffic data sources including:
        - Live traffic APIs (paid/manual access only)
        - Historical traffic data (limited)
        - Event-related traffic (documented from reports)
        - OSM road network (available)
    """
    result = traffic_service.get_traffic_overview()
    return result


@router.get("/road-network")
async def get_road_network():
    """
    Get OSM road network information

    Returns:
        Road network statistics and sample data
    """
    result = traffic_service.get_road_network()
    return result


@router.get("/rainfall")
async def get_rainfall_for_traffic():
    """
    Get rainfall data relevant for traffic analysis

    Returns:
        Current and forecast rainfall data
    """
    result = traffic_service.get_rainfall_for_traffic()

    if not result["success"]:
        raise HTTPException(
            status_code=503,
            detail=f"Rainfall service unavailable: {result.get('error', 'Unknown error')}"
        )

    return result


@router.get("/flood-events")
async def get_historical_flood_traffic_events():
    """
    Get historical flood-related traffic events

    Returns:
        Documented flood-traffic events from news reports
    """
    result = traffic_service.get_historical_flood_traffic_events()
    return result


@router.get("/live-status")
async def get_live_traffic_status():
    """
    Get status of live traffic data availability

    Returns:
        Information about live traffic data sources and access requirements
    """
    return {
        "success": True,
        "data_type": "live_traffic_status",
        "live_data": {
            "status": "paid_subscription_required",
            "description": "Live traffic data available via paid APIs only",
            "commercial_apis": [
                {
                    "provider": "Google Maps Platform",
                    "status": "Available with paid subscription",
                    "free_tier": "70,000 calls/month (India)",
                    "paid_tier": "$1.50 per 1,000 calls after free tier",
                    "historical_data": "Available via paid historical traffic API",
                    "requires_approval": "Yes - paid subscription required"
                },
                {
                    "provider": "Mappls (MapmyIndia)",
                    "status": "Available with paid subscription",
                    "free_tier": "Contact for pricing",
                    "paid_tier": "Paid subscription",
                    "historical_data": "Available via Traffic APIs",
                    "requires_approval": "Yes - paid subscription required"
                },
                {
                    "provider": "TomTom Traffic API",
                    "status": "Available with paid subscription",
                    "free_tier": "None",
                    "paid_tier": "Paid subscription",
                    "historical_data": "Available via Traffic Stats API",
                    "requires_approval": "Yes - paid subscription required"
                },
                {
                    "provider": "HERE Traffic API",
                    "status": "Available with paid subscription",
                    "free_tier": "None",
                    "paid_tier": "Paid subscription",
                    "historical_data": "Available",
                    "requires_approval": "Yes - paid subscription required"
                }
            ],
            "government_sources": [
                {
                    "provider": "NTR Police Commissionerate",
                    "status": "Manual dashboard access only",
                    "url": "https://ntr-police-traffic-updates.pages.dev",
                    "api_access": "No public API available",
                    "requires_approval": "No - public access but manual only"
                },
                {
                    "provider": "ASTraM Citizen App",
                    "status": "Mobile app access only",
                    "api_access": "No public API available",
                    "requires_approval": "No - citizen app but no API"
                }
            ]
        },
        "recommendation": "For academic research without budget, use historical research datasets and documented event reports. For real-time traffic, paid subscription is required.",
        "retrieved_at": datetime.utcnow().isoformat()
    }

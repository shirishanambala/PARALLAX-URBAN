"""
Weather API Routes for PARALLAX-URBAN
Provides endpoints for current weather, forecast, and historical weather data
"""

from fastapi import APIRouter, HTTPException, Query
from datetime import datetime, timedelta
from typing import Optional

from ..services.weather_service import WeatherService

router = APIRouter(prefix="/api/weather", tags=["Weather"])

# Initialize weather service
weather_service = WeatherService()


@router.get("/current")
async def get_current_weather():
    """
    Get current weather for Ajit Singh Nagar, Vijayawada
    
    Returns:
        - Temperature at 2 metres (°C)
        - Relative humidity at 2 metres (%)
        - Precipitation (mm)
        - Rain (mm)
        - Wind speed at 10 metres (km/h)
        - Wind direction at 10 metres (degrees)
        - Weather code (WMO code)
    """
    result = weather_service.get_current_weather()
    
    if not result["success"]:
        raise HTTPException(
            status_code=503,
            detail=f"Weather service unavailable: {result.get('error', 'Unknown error')}"
        )
    
    return {
        "success": True,
        "source": "Open-Meteo API",
        "coordinates": {
            "latitude": weather_service.LATITUDE,
            "longitude": weather_service.LONGITUDE,
            "place_name": "Ajit Singh Nagar, Vijayawada, Andhra Pradesh, India"
        },
        "timezone": weather_service.TIMEZONE,
        "retrieved_at": result["retrieved_at"],
        "data": result["data"],
        "metadata": {
            "raw_file": result["raw_file"],
            "provenance": "live_api",
            "attribution": "Data from Open-Meteo (https://open-meteo.com/)"
        }
    }


@router.get("/forecast")
async def get_forecast(
    days: int = Query(default=7, ge=1, le=16, description="Number of forecast days (1-16)")
):
    """
    Get weather forecast for Ajit Singh Nagar, Vijayawada
    
    Parameters:
        - days: Number of forecast days (default: 7, max: 16)
    
    Returns:
        - Hourly precipitation (mm)
        - Hourly rain (mm)
        - Hourly temperature at 2 metres (°C)
        - Hourly relative humidity at 2 metres (%)
        - Daily precipitation sum (mm)
        - Daily maximum temperature (°C)
        - Daily minimum temperature (°C)
    """
    result = weather_service.get_forecast(days)
    
    if not result["success"]:
        raise HTTPException(
            status_code=503,
            detail=f"Weather service unavailable: {result.get('error', 'Unknown error')}"
        )
    
    return {
        "success": True,
        "source": "Open-Meteo API",
        "coordinates": {
            "latitude": weather_service.LATITUDE,
            "longitude": weather_service.LONGITUDE,
            "place_name": "Ajit Singh Nagar, Vijayawada, Andhra Pradesh, India"
        },
        "timezone": weather_service.TIMEZONE,
        "forecast_days": days,
        "retrieved_at": result["retrieved_at"],
        "data": result["data"],
        "metadata": {
            "raw_file": result["raw_file"],
            "provenance": "live_api",
            "attribution": "Data from Open-Meteo (https://open-meteo.com/)"
        }
    }


@router.get("/historical")
async def get_historical(
    start_date: str = Query(..., description="Start date in YYYY-MM-DD format"),
    end_date: str = Query(..., description="End date in YYYY-MM-DD format"),
    hourly: bool = Query(default=False, description="Return hourly data instead of daily")
):
    """
    Get historical weather data for Ajit Singh Nagar, Vijayawada
    
    Parameters:
        - start_date: Start date in YYYY-MM-DD format
        - end_date: End date in YYYY-MM-DD format
        - hourly: Return hourly data instead of daily (default: False)
    
    Returns:
        - Daily: precipitation sum, max/min/mean temperature
        - Hourly: precipitation, rain, temperature
    
    Validation:
        - Maximum date range: 365 days
        - Start date must be before end date
        - Dates must be valid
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
    
    # Validate maximum range (365 days)
    if (end_dt - start_dt).days > 365:
        raise HTTPException(
            status_code=400,
            detail="Maximum date range is 365 days. Please use a shorter range."
        )
    
    # Validate dates are not in the future
    if start_dt > datetime.now():
        raise HTTPException(
            status_code=400,
            detail="Start date cannot be in the future."
        )
    
    result = weather_service.get_historical(start_date, end_date, hourly)
    
    if not result["success"]:
        raise HTTPException(
            status_code=503,
            detail=f"Weather service unavailable: {result.get('error', 'Unknown error')}"
        )
    
    return {
        "success": True,
        "source": "Open-Meteo Historical API",
        "coordinates": {
            "latitude": weather_service.LATITUDE,
            "longitude": weather_service.LONGITUDE,
            "place_name": "Ajit Singh Nagar, Vijayawada, Andhra Pradesh, India"
        },
        "timezone": weather_service.TIMEZONE,
        "date_range": {
            "start_date": start_date,
            "end_date": end_date
        },
        "resolution": "hourly" if hourly else "daily",
        "retrieved_at": result["retrieved_at"],
        "data": result["data"],
        "metadata": {
            "raw_file": result["raw_file"],
            "provenance": "historical_api",
            "attribution": "Data from Open-Meteo (https://open-meteo.com/)"
        }
    }
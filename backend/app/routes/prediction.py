"""
Prediction Routes for PARALLAX-URBAN
Phase 6B: Rainfall Baseline Prediction

API endpoints for rainfall prediction and flood concern indicators
"""

from fastapi import APIRouter, HTTPException, Query
from datetime import datetime
from typing import Optional
from ..services.prediction_service import PredictionService

router = APIRouter(prefix="/api/prediction", tags=["prediction"])

# Initialize prediction service
prediction_service = PredictionService()


@router.get("/rainfall/persistence")
async def get_rainfall_persistence(date: Optional[str] = Query(None, description="Target date (YYYY-MM-DD)")):
    """
    Get persistence baseline prediction (tomorrow = today)
    
    Args:
        date: Target date (YYYY-MM-DD). If None, uses last available date.
    
    Returns:
        Prediction with metadata
    """
    try:
        result = prediction_service.get_persistence_baseline(date)
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/rainfall/moving-average")
async def get_rainfall_moving_average(
    date: Optional[str] = Query(None, description="Target date (YYYY-MM-DD)"),
    window_days: int = Query(7, ge=1, le=30, description="Moving average window in days")
):
    """
    Get moving average prediction (tomorrow = N-day moving average)
    
    Args:
        date: Target date (YYYY-MM-DD). If None, uses last available date.
        window_days: Number of days for moving average (default: 7, max: 30)
    
    Returns:
        Prediction with metadata
    """
    try:
        result = prediction_service.get_moving_average_prediction(date, window_days)
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/rainfall/concern")
async def get_flood_concern(rainfall_mm: float = Query(..., ge=0, description="Current or forecasted rainfall in mm")):
    """
    Get flood concern indicator based on rainfall thresholds
    
    Note: This is a rule-based indicator, NOT a flood prediction.
    It does not predict flooding, only indicates rainfall concern levels.
    
    Args:
        rainfall_mm: Current or forecasted daily rainfall in mm
    
    Returns:
        Concern level with metadata
    """
    try:
        result = prediction_service.get_flood_concern_indicator(rainfall_mm)
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/evaluation/persistence")
async def evaluate_persistence():
    """
    Evaluate persistence baseline on test set (2024)
    
    Returns:
        Evaluation metrics (MAE, RMSE)
    """
    try:
        result = prediction_service.evaluate_persistence_baseline()
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/evaluation/moving-average")
async def evaluate_moving_average(window_days: int = Query(7, ge=1, le=30, description="Moving average window in days")):
    """
    Evaluate moving average on test set (2024)
    
    Args:
        window_days: Number of days for moving average (default: 7, max: 30)
    
    Returns:
        Evaluation metrics (MAE, RMSE)
    """
    try:
        result = prediction_service.evaluate_moving_average(window_days)
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/evaluation/comparison")
async def get_model_comparison():
    """
    Compare both models on test set
    
    Returns:
        Comparison of persistence vs moving average
    """
    try:
        result = prediction_service.get_model_comparison()
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/models")
async def get_prediction_info():
    """
    Get information about available prediction models
    
    Returns:
        Model metadata and capabilities
    """
    try:
        result = prediction_service.get_prediction_info()
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

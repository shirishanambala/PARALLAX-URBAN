"""
Prediction Service for PARALLAX-URBAN
Phase 6B: Rainfall Baseline Prediction

Provides:
- Persistence baseline prediction (tomorrow = today)
- Moving average prediction (7-day window)
- Flood concern indicator (rule-based)
- Model evaluation metrics (MAE, RMSE)
"""

import pandas as pd
import numpy as np
from datetime import datetime, timedelta
from pathlib import Path
from typing import Dict, Any, Optional, List


class PredictionService:
    """
    Prediction service for rainfall forecasting and flood concern indicators
    
    Note: This implements statistical baselines and rule-based indicators.
    No ML models are used. No flood labels are available for supervised learning.
    """

    def __init__(self):
        self.project_root = Path(__file__).parent.parent.parent.parent
        weather_dir = self.project_root / "data" / "processed" / "weather"
        original_path = weather_dir / "ajit_singh_nagar_precipitation_daily.csv"
        # PARALLAX-URBAN: prefer the extended series (a separate file built by
        # scripts/build_extended_rainfall_series.py). The original CSV is never modified.
        extended_path = weather_dir / "ajit_singh_nagar_precipitation_daily_extended.csv"
        self.rainfall_data_path = extended_path if extended_path.exists() else original_path
        
        # Load rainfall data
        self.rainfall_df = self._load_rainfall_data()
        
        # Train/test split (chronological)
        self.train_end_date = "2023-12-31"
        self.test_start_date = "2024-01-01"
        self.test_end_date = "2024-12-31"
        
        # Flood concern thresholds (based on September 2024 event: 334.2 mm rainfall)
        self.concern_thresholds = {
            "HIGH": 200.0,  # mm daily rainfall
            "MEDIUM": 100.0,  # mm daily rainfall
            "LOW": 50.0  # mm daily rainfall
        }

    def _load_rainfall_data(self) -> pd.DataFrame:
        """Load historical rainfall data"""
        try:
            df = pd.read_csv(self.rainfall_data_path)
            df['date'] = pd.to_datetime(df['date'])
            df = df.sort_values('date')
            return df
        except Exception as e:
            raise ValueError(f"Failed to load rainfall data: {str(e)}")

    def get_persistence_baseline(self, date: Optional[str] = None) -> Dict[str, Any]:
        """
        Persistence baseline: tomorrow's rainfall = today's rainfall
        
        Args:
            date: Target date (YYYY-MM-DD). If None, uses last available date.
        
        Returns:
            Prediction with metadata
        """
        if date:
            target_date = pd.to_datetime(date)
        else:
            target_date = self.rainfall_df['date'].max()
        
        # Find previous day's rainfall
        prev_date = target_date - timedelta(days=1)
        prev_row = self.rainfall_df[self.rainfall_df['date'] == prev_date]
        
        if prev_row.empty:
            return {
                "success": False,
                "error": f"No data available for {prev_date.strftime('%Y-%m-%d')}",
                "model": "persistence_baseline",
                "target_date": target_date.strftime('%Y-%m-%d')
            }
        
        prediction_mm = float(prev_row['precipitation_sum_mm'].iloc[0])
        
        return {
            "success": True,
            "model": "persistence_baseline",
            "model_type": "statistical",
            "target_date": target_date.strftime('%Y-%m-%d'),
            "prediction_mm": prediction_mm,
            "input_date": prev_date.strftime('%Y-%m-%d'),
            "input_rainfall_mm": prediction_mm,
            "units": "mm",
            "timestamp": datetime.utcnow().isoformat(),
            "data_provenance": {
                "source": "Open-Meteo Historical Weather API (ERA5/ERA5-Land reanalysis)",
                "data_file": str(self.rainfall_data_path),
                "coordinate_offset": "~1.6 km from requested Ajit Singh Nagar center"
            },
            "limitations": [
                "Simple persistence model (tomorrow = today)",
                "No weather pattern recognition",
                "No external forecast inputs",
                "Reanalysis data (not ground measurements)",
                "Single coordinate does not represent 4.8 km² area"
            ]
        }

    def get_moving_average_prediction(self, date: Optional[str] = None, window_days: int = 7) -> Dict[str, Any]:
        """
        Moving average prediction: tomorrow's rainfall = 7-day moving average
        
        Args:
            date: Target date (YYYY-MM-DD). If None, uses last available date.
            window_days: Number of days for moving average (default: 7)
        
        Returns:
            Prediction with metadata
        """
        if date:
            target_date = pd.to_datetime(date)
        else:
            target_date = self.rainfall_df['date'].max()
        
        # Get last N days of rainfall
        start_date = target_date - timedelta(days=window_days)
        window_df = self.rainfall_df[
            (self.rainfall_df['date'] >= start_date) & 
            (self.rainfall_df['date'] < target_date)
        ]
        
        if window_df.empty or len(window_df) < window_days:
            return {
                "success": False,
                "error": f"Insufficient data for {window_days}-day moving average",
                "model": "moving_average",
                "target_date": target_date.strftime('%Y-%m-%d'),
                "available_days": len(window_df) if not window_df.empty else 0
            }
        
        prediction_mm = float(window_df['precipitation_sum_mm'].mean())
        
        return {
            "success": True,
            "model": "moving_average",
            "model_type": "statistical",
            "target_date": target_date.strftime('%Y-%m-%d'),
            "prediction_mm": round(prediction_mm, 2),
            "window_days": window_days,
            "input_date_range": {
                "start": window_df['date'].min().strftime('%Y-%m-%d'),
                "end": window_df['date'].max().strftime('%Y-%m-%d')
            },
            "average_rainfall_mm": round(prediction_mm, 2),
            "units": "mm",
            "timestamp": datetime.utcnow().isoformat(),
            "data_provenance": {
                "source": "Open-Meteo Historical Weather API (ERA5/ERA5-Land reanalysis)",
                "data_file": str(self.rainfall_data_path),
                "coordinate_offset": "~1.6 km from requested Ajit Singh Nagar center"
            },
            "limitations": [
                f"{window_days}-day moving average (simple smoothing)",
                "No seasonal pattern recognition",
                "No external forecast inputs",
                "Reanalysis data (not ground measurements)",
                "Single coordinate does not represent 4.8 km² area"
            ]
        }

    def get_flood_concern_indicator(self, rainfall_mm: float) -> Dict[str, Any]:
        """
        Flood concern indicator based on rainfall thresholds
        
        Note: This is a rule-based indicator, NOT a flood prediction.
        It does not predict flooding, only indicates rainfall concern levels.
        
        Args:
            rainfall_mm: Current or forecasted daily rainfall in mm
        
        Returns:
            Concern level with metadata
        """
        # Determine concern level
        if rainfall_mm >= self.concern_thresholds["HIGH"]:
            concern_level = "HIGH"
            concern_description = "Heavy rainfall - potential flood concern based on historical event (September 2024: 334.2 mm)"
        elif rainfall_mm >= self.concern_thresholds["MEDIUM"]:
            concern_level = "MEDIUM"
            concern_description = "Moderate rainfall - monitor for increasing rainfall"
        elif rainfall_mm >= self.concern_thresholds["LOW"]:
            concern_level = "LOW"
            concern_description = "Light rainfall - minimal concern"
        else:
            concern_level = "NONE"
            concern_description = "No significant rainfall"
        
        return {
            "success": True,
            "model": "flood_concern_indicator",
            "model_type": "rule_based",
            "concern_level": concern_level,
            "concern_description": concern_description,
            "rainfall_mm": rainfall_mm,
            "thresholds": self.concern_thresholds,
            "units": "mm",
            "timestamp": datetime.utcnow().isoformat(),
            "data_provenance": {
                "source": "Rule-based thresholds derived from September 2024 flood event",
                "reference_event": "September 2024: 334.2 mm rainfall caused NH-65 closure for 30 hours",
                "reference_source": "The Hindu, Times of India, Hindu BusinessLine, NDMA Situation Reports"
            },
            "limitations": [
                "Rule-based indicator (NOT a flood prediction)",
                "Based on single historical event (September 2024)",
                "Does not account for river levels, soil saturation, or drainage",
                "Does not predict flooding (only rainfall concern)",
                "Reanalysis rainfall data (not ground measurements)",
                "No validated flood-rainfall relationship model"
            ],
            "disclaimer": "This is a rainfall concern indicator, not a flood prediction. Do not use for emergency decision-making without local validation."
        }

    def evaluate_persistence_baseline(self) -> Dict[str, Any]:
        """
        Evaluate persistence baseline on test set (2024)
        
        Returns:
            Evaluation metrics (MAE, RMSE)
        """
        # Split data
        train_df = self.rainfall_df[self.rainfall_df['date'] <= self.train_end_date]
        test_df = self.rainfall_df[
            (self.rainfall_df['date'] >= self.test_start_date) & 
            (self.rainfall_df['date'] <= self.test_end_date)
        ]
        
        if test_df.empty:
            return {
                "success": False,
                "error": "No test data available"
            }
        
        # Generate predictions: tomorrow = today
        test_df = test_df.copy()
        test_df['prediction'] = test_df['precipitation_sum_mm'].shift(1)
        test_df = test_df.dropna()
        
        # Calculate metrics
        actual = test_df['precipitation_sum_mm'].values
        predicted = test_df['prediction'].values
        
        mae = float(np.mean(np.abs(actual - predicted)))
        rmse = float(np.sqrt(np.mean((actual - predicted) ** 2)))
        
        return {
            "success": True,
            "model": "persistence_baseline",
            "evaluation_period": {
                "start": self.test_start_date,
                "end": self.test_end_date,
                "test_days": len(test_df)
            },
            "metrics": {
                "mae_mm": round(mae, 3),
                "rmse_mm": round(rmse, 3),
                "mean_actual_mm": round(float(np.mean(actual)), 3),
                "mean_predicted_mm": round(float(np.mean(predicted)), 3)
            },
            "interpretation": {
                "mae": f"On average, predictions are off by {mae:.2f} mm",
                "rmse": f"Root mean squared error is {rmse:.2f} mm"
            },
            "timestamp": datetime.utcnow().isoformat(),
            "limitations": [
                "Simple baseline model",
                "Test period: 2024 only (single year)",
                "No cross-validation",
                "Reanalysis data (not ground measurements)"
            ]
        }

    def evaluate_moving_average(self, window_days: int = 7) -> Dict[str, Any]:
        """
        Evaluate moving average on test set (2024)
        
        Returns:
            Evaluation metrics (MAE, RMSE)
        """
        # Split data
        train_df = self.rainfall_df[self.rainfall_df['date'] <= self.train_end_date]
        test_df = self.rainfall_df[
            (self.rainfall_df['date'] >= self.test_start_date) & 
            (self.rainfall_df['date'] <= self.test_end_date)
        ]
        
        if test_df.empty:
            return {
                "success": False,
                "error": "No test data available"
            }
        
        # Generate predictions: tomorrow = 7-day moving average
        test_df = test_df.copy()
        test_df['prediction'] = test_df['precipitation_sum_mm'].rolling(window=window_days).mean().shift(1)
        test_df = test_df.dropna()
        
        if test_df.empty:
            return {
                "success": False,
                "error": f"Insufficient data for {window_days}-day moving average evaluation"
            }
        
        # Calculate metrics
        actual = test_df['precipitation_sum_mm'].values
        predicted = test_df['prediction'].values
        
        mae = float(np.mean(np.abs(actual - predicted)))
        rmse = float(np.sqrt(np.mean((actual - predicted) ** 2)))
        
        return {
            "success": True,
            "model": "moving_average",
            "window_days": window_days,
            "evaluation_period": {
                "start": self.test_start_date,
                "end": self.test_end_date,
                "test_days": len(test_df)
            },
            "metrics": {
                "mae_mm": round(mae, 3),
                "rmse_mm": round(rmse, 3),
                "mean_actual_mm": round(float(np.mean(actual)), 3),
                "mean_predicted_mm": round(float(np.mean(predicted)), 3)
            },
            "interpretation": {
                "mae": f"On average, predictions are off by {mae:.2f} mm",
                "rmse": f"Root mean squared error is {rmse:.2f} mm"
            },
            "timestamp": datetime.utcnow().isoformat(),
            "limitations": [
                f"{window_days}-day moving average model",
                "Test period: 2024 only (single year)",
                "No cross-validation",
                "Reanalysis data (not ground measurements)"
            ]
        }

    def get_model_comparison(self) -> Dict[str, Any]:
        """
        Compare both models on test set
        
        Returns:
            Comparison of persistence vs moving average
        """
        persistence_eval = self.evaluate_persistence_baseline()
        moving_avg_eval = self.evaluate_moving_average(window_days=7)
        
        if not persistence_eval.get("success") or not moving_avg_eval.get("success"):
            return {
                "success": False,
                "error": "Could not evaluate one or both models"
            }
        
        # Determine which model performed better (lower MAE)
        better_model = "moving_average" if moving_avg_eval["metrics"]["mae_mm"] < persistence_eval["metrics"]["mae_mm"] else "persistence_baseline"
        
        return {
            "success": True,
            "comparison": {
                "persistence_baseline": {
                    "mae_mm": persistence_eval["metrics"]["mae_mm"],
                    "rmse_mm": persistence_eval["metrics"]["rmse_mm"]
                },
                "moving_average_7day": {
                    "mae_mm": moving_avg_eval["metrics"]["mae_mm"],
                    "rmse_mm": moving_avg_eval["metrics"]["rmse_mm"]
                }
            },
            "better_model": better_model,
            "improvement": {
                "mae_reduction_mm": round(
                    persistence_eval["metrics"]["mae_mm"] - moving_avg_eval["metrics"]["mae_mm"],
                    3
                ),
                "mae_reduction_percent": round(
                    (persistence_eval["metrics"]["mae_mm"] - moving_avg_eval["metrics"]["mae_mm"]) / persistence_eval["metrics"]["mae_mm"] * 100,
                    2
                )
            },
            "evaluation_period": {
                "start": self.test_start_date,
                "end": self.test_end_date
            },
            "timestamp": datetime.utcnow().isoformat(),
            "limitations": [
                "Comparison on single test year (2024)",
                "No statistical significance testing",
                "Reanalysis data (not ground measurements)"
            ]
        }

    def get_prediction_info(self) -> Dict[str, Any]:
        """
        Get information about available prediction models
        
        Returns:
            Model metadata and capabilities
        """
        return {
            "success": True,
            "available_models": [
                {
                    "name": "persistence_baseline",
                    "type": "statistical",
                    "description": "Tomorrow's rainfall = today's rainfall",
                    "complexity": "minimal",
                    "requires_training": False
                },
                {
                    "name": "moving_average",
                    "type": "statistical",
                    "description": "Tomorrow's rainfall = N-day moving average",
                    "complexity": "low",
                    "requires_training": False,
                    "default_window_days": 7
                },
                {
                    "name": "flood_concern_indicator",
                    "type": "rule_based",
                    "description": "Rainfall concern level based on thresholds",
                    "complexity": "minimal",
                    "requires_training": False,
                    "note": "NOT a flood prediction - rainfall concern indicator only"
                }
            ],
            "data_used": {
                "dataset": self.rainfall_data_path.name,
                "time_range": f"{self.rainfall_df['date'].min():%Y-%m-%d} to {self.rainfall_df['date'].max():%Y-%m-%d} (days absent from the file are missing, not zero)",
                "total_days": len(self.rainfall_df),
                "variables": [str(c) for c in self.rainfall_df.columns]
            },
            "train_test_split": {
                "train_end": self.train_end_date,
                "test_start": self.test_start_date,
                "test_end": self.test_end_date
            },
            "flood_concern_thresholds": self.concern_thresholds,
            "limitations": [
                "No ML models implemented (statistical baselines only)",
                "No flood labels available for supervised learning",
                "No river level data integrated",
                "Reanalysis data (not ground measurements)",
                "Single coordinate does not represent 4.8 km² area",
                "No spatial prediction capabilities"
            ],
            "scientific_integrity": {
                "provider_forecast_distinction": "Open-Meteo forecast is provider forecast, not our model",
                "rainfall_vs_flood": "Rainfall prediction is NOT flood prediction",
                "no_flood_probability": "No flood probability without flood-labeled data",
                "no_fabricated_data": "No fabricated observations or training records"
            },
            "timestamp": datetime.utcnow().isoformat()
        }

"""
Fetch and save weather data for PARALLAX URBAN
This script fetches current weather, forecast, and historical data from Open-Meteo
"""

import sys
import os
from pathlib import Path

# Add backend to path
backend_dir = Path(__file__).parent / "backend"
sys.path.insert(0, str(backend_dir))

from app.services.weather_service import WeatherService
from datetime import datetime, timedelta

def main():
    service = WeatherService()
    
    print("=" * 60)
    print("PARALLAX-URBAN Weather Data Fetcher")
    print("=" * 60)
    
    # 1. Fetch current weather
    print("\n[1/4] Fetching current weather...")
    current_result = service.get_current_weather()
    if current_result["success"]:
        print(f"SUCCESS: Current weather retrieved")
        print(f"Raw file: {current_result['raw_file']}")
        print(f"Metadata: {current_result['metadata_file']}")
    else:
        print(f"FAILED: {current_result.get('error', 'Unknown error')}")
    
    # 2. Fetch forecast (7 days)
    print("\n[2/4] Fetching 7-day forecast...")
    forecast_result = service.get_forecast(days=7)
    if forecast_result["success"]:
        print(f"SUCCESS: Forecast retrieved")
        print(f"Raw file: {forecast_result['raw_file']}")
        print(f"Metadata: {forecast_result['metadata_file']}")
    else:
        print(f"FAILED: {forecast_result.get('error', 'Unknown error')}")
    
    # 3. Fetch September 2024 historical data (hourly)
    print("\n[3/4] Fetching September 2024 historical data (hourly)...")
    sep_start = "2024-09-01"
    sep_end = "2024-09-15"
    sep_result = service.get_historical(sep_start, sep_end, hourly=True)
    if sep_result["success"]:
        print(f"SUCCESS: September 2024 hourly data retrieved")
        print(f"Raw file: {sep_result['raw_file']}")
        print(f"Metadata: {sep_result['metadata_file']}")
    else:
        print(f"FAILED: {sep_result.get('error', 'Unknown error')}")
    
    # 4. Fetch 12-month historical context data (daily)
    print("\n[4/4] Fetching 12-month historical context data (daily)...")
    # Calculate 12 months back from today
    end_date = datetime.now()
    start_date = end_date - timedelta(days=365)
    context_result = service.get_historical(
        start_date.strftime("%Y-%m-%d"),
        end_date.strftime("%Y-%m-%d"),
        hourly=False
    )
    if context_result["success"]:
        print(f"SUCCESS: 12-month historical data retrieved")
        print(f"Raw file: {context_result['raw_file']}")
        print(f"Metadata: {context_result['metadata_file']}")
    else:
        print(f"FAILED: {context_result.get('error', 'Unknown error')}")
    
    print("\n" + "=" * 60)
    print("Weather data fetch complete")
    print("=" * 60)

if __name__ == "__main__":
    main()
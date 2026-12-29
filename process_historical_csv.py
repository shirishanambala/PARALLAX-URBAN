"""
Process historical weather data to CSV format for PARALLAX-URBAN
"""

import json
import pandas as pd
from pathlib import Path
from datetime import datetime
import hashlib

def compute_sha256(file_path):
    """Compute SHA-256 checksum of a file"""
    sha256_hash = hashlib.sha256()
    with open(file_path, "rb") as f:
        for byte_block in iter(lambda: f.read(4096), b""):
            sha256_hash.update(byte_block)
    return sha256_hash.hexdigest()

def process_historical_to_csv(json_file, output_csv, metadata_file):
    """Process historical JSON data to CSV"""

    # Read raw JSON
    with open(json_file, 'r', encoding='utf-8') as f:
        data = json.load(f)

    # Extract data based on structure - handle nested response
    api_data = data.get('response', data) if 'response' in data else data

    # Extract data based on structure - use only variables actually present
    if 'hourly' in api_data:
        # Hourly data
        hourly = api_data['hourly']
        # Build DataFrame with only the variables that exist
        df_dict = {'datetime': hourly.get('time', [])}

        # Add variables that are present
        if 'precipitation' in hourly:
            df_dict['precipitation_mm'] = hourly['precipitation']
        if 'rain' in hourly:
            df_dict['rain_mm'] = hourly['rain']
        if 'temperature_2m' in hourly:
            df_dict['temperature_2m_c'] = hourly['temperature_2m']
        if 'relative_humidity_2m' in hourly:
            df_dict['relative_humidity_2m_percent'] = hourly['relative_humidity_2m']

        df = pd.DataFrame(df_dict)

    elif 'daily' in api_data:
        # Daily data
        daily = api_data['daily']
        # Build DataFrame with only the variables that exist
        df_dict = {'date': daily.get('time', [])}

        # Add variables that are present
        if 'precipitation_sum' in daily:
            df_dict['precipitation_sum_mm'] = daily['precipitation_sum']
        if 'rain_sum' in daily:
            df_dict['rain_sum_mm'] = daily['rain_sum']
        if 'precipitation_hours' in daily:
            df_dict['precipitation_hours'] = daily['precipitation_hours']
        if 'temperature_2m_max' in daily:
            df_dict['temperature_2m_max_c'] = daily['temperature_2m_max']
        if 'temperature_2m_min' in daily:
            df_dict['temperature_2m_min_c'] = daily['temperature_2m_min']
        if 'temperature_2m_mean' in daily:
            df_dict['temperature_2m_mean_c'] = daily['temperature_2m_mean']

        df = pd.DataFrame(df_dict)
    else:
        raise ValueError("No hourly or daily data found in JSON")

    # Ensure output directory exists
    output_csv.parent.mkdir(parents=True, exist_ok=True)

    # Save CSV
    df.to_csv(output_csv, index=False)

    # Create/update metadata
    metadata = {
        "source": "Open-Meteo Historical Weather API",
        "api_endpoint": "https://archive-api.open-meteo.com/v1/archive",
        "processing_timestamp": datetime.now().isoformat(),
        "input_json_file": str(json_file),
        "output_csv_file": str(output_csv),
        "input_checksum": compute_sha256(json_file),
        "output_checksum": compute_sha256(output_csv),
        "row_count": len(df),
        "columns": list(df.columns),
        "original_api_coordinates": {
            "latitude": api_data.get('latitude'),
            "longitude": api_data.get('longitude'),
            "elevation": api_data.get('elevation'),
            "timezone": api_data.get('timezone')
        },
        "requested_coordinates": data.get('coordinates', {}),
        "provenance": "Processed API data",
        "underlying_dataset": "ERA5/ERA5-Land reanalysis (European Centre for Medium-Range Weather Forecasts)",
        "license": "Attribution 4.0 International (CC BY 4.0)",
        "attribution": "Data from Open-Meteo, based on ERA5/ERA5-Land by ECMWF",
        "limitations": [
            "Model-based reanalysis data, not direct ground measurements",
            "Spatial resolution ~11 km grid (ERA5-Land)",
            "Single point does not represent variation across entire study area",
            "Accuracy for specific locations unknown"
        ]
    }

    with open(metadata_file, 'w', encoding='utf-8') as f:
        json.dump(metadata, f, indent=2)

    return {
        "success": True,
        "csv_file": str(output_csv),
        "metadata_file": str(metadata_file),
        "row_count": len(df),
        "columns": list(df.columns)
    }

def main():
    base_dir = Path(__file__).parent / "data"
    raw_historical_dir = base_dir / "raw" / "weather" / "historical"
    processed_dir = base_dir / "processed" / "weather"

    processed_dir.mkdir(parents=True, exist_ok=True)

    print("=" * 60)
    print("PARALLAX-URBAN Historical Weather Data Processor")
    print("=" * 60)

    # Find historical JSON files (exclude metadata files)
    json_files = [f for f in raw_historical_dir.glob("historical_*.json")
                  if "metadata" not in f.name]

    print(f"\nFound {len(json_files)} historical JSON files")

    for json_file in json_files:
        print(f"\nProcessing: {json_file.name}")

        # Determine output names
        if "hourly" in json_file.name:
            csv_name = "historical_hourly.csv"
            metadata_name = "historical_hourly_metadata.json"
        elif "daily" in json_file.name:
            csv_name = "historical_daily.csv"
            metadata_name = "historical_daily_metadata.json"
        else:
            print(f"  SKIPPED: Unrecognized file pattern")
            continue

        output_csv = processed_dir / csv_name
        metadata_file = processed_dir / metadata_name

        try:
            result = process_historical_to_csv(json_file, output_csv, metadata_file)
            print(f"  SUCCESS: {result['row_count']} rows saved to {csv_name}")
            print(f"  Metadata: {metadata_name}")
        except Exception as e:
            print(f"  FAILED: {e}")

    print("\n" + "=" * 60)
    print("Processing complete")
    print("=" * 60)

if __name__ == "__main__":
    main()
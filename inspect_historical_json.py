"""
Inspect historical weather JSON structures to diagnose array-length errors
"""

import json
from pathlib import Path

def inspect_json_structure(json_file):
    """Inspect JSON structure and print diagnostic information"""

    print(f"\n{'='*60}")
    print(f"Inspecting: {json_file.name}")
    print(f"{'='*60}")

    with open(json_file, 'r', encoding='utf-8') as f:
        data = json.load(f)

    # Top-level keys
    print(f"\nTop-level keys: {list(data.keys())}")

    # Extract response if nested
    api_data = data.get('response', data) if 'response' in data else data

    print(f"\nAPI data keys: {list(api_data.keys())}")

    # Check for hourly data
    if 'hourly' in api_data:
        hourly = api_data['hourly']
        print(f"\n--- HOURLY DATA ---")
        print(f"Hourly keys: {list(hourly.keys())}")
        for key, value in hourly.items():
            if isinstance(value, list):
                print(f"  {key}: length={len(value)}, type={type(value[0]).__name__ if value else 'empty'}")
                if value and key == 'time':
                    print(f"    First: {value[0]}")
                    print(f"    Last: {value[-1]}")
                # Check for null values
                null_count = sum(1 for v in value if v is None)
                if null_count > 0:
                    print(f"    Null values: {null_count}")

    # Check for daily data
    if 'daily' in api_data:
        daily = api_data['daily']
        print(f"\n--- DAILY DATA ---")
        print(f"Daily keys: {list(daily.keys())}")
        for key, value in daily.items():
            if isinstance(value, list):
                print(f"  {key}: length={len(value)}, type={type(value[0]).__name__ if value else 'empty'}")
                if value and key == 'time':
                    print(f"    First: {value[0]}")
                    print(f"    Last: {value[-1]}")
                # Check for null values
                null_count = sum(1 for v in value if v is None)
                if null_count > 0:
                    print(f"    Null values: {null_count}")

    # Check for error
    if 'error' in api_data or 'error' in data:
        print(f"\n--- ERROR DETECTED ---")
        print(f"Error: {api_data.get('error', data.get('error'))}")

    return data

def main():
    historical_dir = Path(__file__).parent / "data" / "raw" / "weather" / "historical"

    # Find non-metadata JSON files
    json_files = [f for f in historical_dir.glob("historical_*.json")
                  if "metadata" not in f.name]

    print("="*60)
    print("HISTORICAL WEATHER JSON STRUCTURE INSPECTION")
    print("="*60)
    print(f"\nFound {len(json_files)} files to inspect")

    for json_file in sorted(json_files):
        inspect_json_structure(json_file)

    print("\n" + "="*60)
    print("Inspection complete")
    print("="*60)

if __name__ == "__main__":
    main()
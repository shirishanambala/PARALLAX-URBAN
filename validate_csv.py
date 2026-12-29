"""
Validate weather CSV files using pandas
"""

import pandas as pd
from pathlib import Path

def validate_csv(csv_file):
    """Validate a CSV file"""
    print(f"\nValidating: {csv_file.name}")
    print("-" * 60)

    try:
        df = pd.read_csv(csv_file)
        print(f"Rows: {len(df)}")
        print(f"Columns: {list(df.columns)}")
        print(f"First row: {df.iloc[0].to_dict()}")
        print(f"Last row: {df.iloc[-1].to_dict()}")

        # Check for missing values
        missing = df.isnull().sum()
        if missing.sum() > 0:
            print(f"Missing values: {missing.to_dict()}")
        else:
            print("Missing values: None")

        print("Status: VALID")
        return True
    except Exception as e:
        print(f"Status: INVALID - {e}")
        return False

def main():
    processed_dir = Path(__file__).parent / "data" / "processed" / "weather"

    print("="*60)
    print("WEATHER CSV VALIDATION")
    print("="*60)

    csv_files = list(processed_dir.glob("*.csv"))
    print(f"\nFound {len(csv_files)} CSV files")

    for csv_file in sorted(csv_files):
        validate_csv(csv_file)

    print("\n" + "="*60)
    print("Validation complete")
    print("="*60)

if __name__ == "__main__":
    main()
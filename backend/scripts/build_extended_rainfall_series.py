"""Build the EXTENDED daily rainfall series as a NEW file (originals are never modified).

Inputs (read-only):
  data/processed/weather/ajit_singh_nagar_precipitation_daily.csv   (2022-2024, original)
  data/processed/weather/historical_daily.csv                       (2025-11-16 onward)
  data/processed/weather/historical_daily_metadata.json             (coordinates, source)

Outputs (new files; refuses to overwrite unless --force):
  data/processed/weather/ajit_singh_nagar_precipitation_daily_extended.csv
  data/processed/weather/ajit_singh_nagar_precipitation_daily_extended_metadata.json

Rules:
  * Every input is validated first (columns, dates, duplicates, missing values, negative
    or implausible values, contiguity). Any failure aborts without writing anything.
  * Days that no source covers stay MISSING. Nothing is interpolated or filled in.
  * Optional --fetch-gap downloads the missing period from the Open-Meteo archive (needs
    internet), checks that the returned grid point matches the existing 2025-2026 file,
    stores the raw response as a new file, and only then merges it.

Usage (from the backend folder):
  python scripts/build_extended_rainfall_series.py
  python scripts/build_extended_rainfall_series.py --fetch-gap     # needs internet access
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import sys
import urllib.parse
import urllib.request
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
WEATHER = ROOT / "data" / "processed" / "weather"
RAW_HISTORICAL = ROOT / "data" / "raw" / "weather" / "historical"
ORIGINAL = WEATHER / "ajit_singh_nagar_precipitation_daily.csv"
RECENT = WEATHER / "historical_daily.csv"
RECENT_META = WEATHER / "historical_daily_metadata.json"
OUT_CSV = WEATHER / "ajit_singh_nagar_precipitation_daily_extended.csv"
OUT_META = WEATHER / "ajit_singh_nagar_precipitation_daily_extended_metadata.json"
MAX_PLAUSIBLE_DAILY_MM = 600.0  # a daily value above this is treated as a data error


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def read_segment(path: Path, label: str):
    """Return (values dict, report dict). Raises ValueError on structural problems."""
    values, problems, nulls = {}, [], 0
    with open(path, newline="", encoding="utf-8") as handle:
        reader = csv.DictReader(handle)
        if not reader.fieldnames or "date" not in reader.fieldnames or "precipitation_sum_mm" not in reader.fieldnames:
            raise ValueError(f"{path.name}: columns 'date' and 'precipitation_sum_mm' are required.")
        for line_no, row in enumerate(reader, start=2):
            try:
                d = date.fromisoformat(row["date"].strip()[:10])
            except ValueError:
                problems.append(f"line {line_no}: invalid date '{row['date']}'")
                continue
            raw = (row["precipitation_sum_mm"] or "").strip()
            if raw == "":
                nulls += 1
                continue
            try:
                mm = float(raw)
            except ValueError:
                problems.append(f"line {line_no}: non-numeric rainfall '{raw}'")
                continue
            if mm < 0 or mm > MAX_PLAUSIBLE_DAILY_MM:
                problems.append(f"line {line_no}: implausible rainfall {mm} mm")
                continue
            if d in values:
                problems.append(f"line {line_no}: duplicate date {d}")
                continue
            values[d] = mm
    if problems:
        raise ValueError(f"{path.name} failed validation:\n  " + "\n  ".join(problems[:10]))
    if not values:
        raise ValueError(f"{path.name} contains no usable rows.")
    days = sorted(values)
    expected = (days[-1] - days[0]).days + 1
    report = {"label": label, "file": path.name, "sha256": sha256(path), "rows": len(values),
              "first_date": days[0].isoformat(), "last_date": days[-1].isoformat(), "missing_values_in_file": nulls,
              "days_missing_inside_range": expected - len(values), "min_mm": min(values.values()), "max_mm": max(values.values())}
    return values, report


def fetch_gap(start: date, end: date, lat: float, lon: float, expected_grid: dict):
    params = {"latitude": lat, "longitude": lon, "start_date": start.isoformat(), "end_date": end.isoformat(),
              "daily": "precipitation_sum", "timezone": "Asia/Kolkata"}
    url = "https://archive-api.open-meteo.com/v1/archive?" + urllib.parse.urlencode(params)
    with urllib.request.urlopen(url, timeout=60) as response:  # noqa: S310 - fixed https URL
        payload = json.loads(response.read().decode("utf-8"))
    if abs(payload.get("latitude", 0) - expected_grid["latitude"]) > 0.01 or abs(payload.get("longitude", 0) - expected_grid["longitude"]) > 0.01:
        raise ValueError(f"Archive grid point ({payload.get('latitude')}, {payload.get('longitude')}) does not match the "
                         f"existing 2025-2026 file ({expected_grid['latitude']}, {expected_grid['longitude']}). Aborting.")
    RAW_HISTORICAL.mkdir(parents=True, exist_ok=True)
    raw_path = RAW_HISTORICAL / f"gap_fill_{start}_{end}_{datetime.now(timezone.utc):%Y%m%d_%H%M%S}.json"
    raw_path.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    daily = payload["daily"]
    values = {}
    for t, v in zip(daily["time"], daily["precipitation_sum"]):
        if v is not None:
            values[date.fromisoformat(t)] = float(v)
    return values, raw_path


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--fetch-gap", action="store_true", help="download the missing period from Open-Meteo (needs internet)")
    parser.add_argument("--force", action="store_true", help="overwrite a previous extended file")
    args = parser.parse_args()

    if OUT_CSV.exists() and not args.force:
        print(f"{OUT_CSV.name} already exists. Use --force to rebuild it. Originals are never modified.")
        return 1

    before = {p: sha256(p) for p in (ORIGINAL, RECENT, RECENT_META)}
    try:
        original, rep_a = read_segment(ORIGINAL, "original_2022_2024")
        recent, rep_b = read_segment(RECENT, "recent_2025_2026")
        meta = json.loads(RECENT_META.read_text(encoding="utf-8"))
    except (ValueError, OSError) as exc:
        print(f"Validation failed: {exc}")
        return 1

    grid = meta.get("original_api_coordinates", {})
    sources = [("original_2022_2024", original), ("recent_2025_2026", recent)]
    notes = ["Original and recent files were produced from the same Open-Meteo archive (ERA5/ERA5-Land); "
             "grid point of the recent file: lat %s, lon %s." % (grid.get("latitude"), grid.get("longitude")),
             "The original file's grid point is documented in the project (about 1.6 km offset from the requested centre); "
             "the two files have no overlapping dates, so they could not be cross-checked numerically."]
    gap_fill_info = None
    if args.fetch_gap:
        start, end = max(original) + timedelta(days=1), min(recent) - timedelta(days=1)
        if start <= end:
            try:
                fetched, raw_path = fetch_gap(start, end, meta["requested_coordinates"]["latitude"],
                                              meta["requested_coordinates"]["longitude"], grid)
            except Exception as exc:
                print(f"Gap download failed ({type(exc).__name__}: {exc}). Nothing was written.")
                return 1
            tmp = {d: v for d, v in fetched.items() if start <= d <= end}
            sources.insert(1, (f"open_meteo_archive_gap_fill_{datetime.now(timezone.utc):%Y-%m-%d}", tmp))
            gap_fill_info = {"requested": f"{start} to {end}", "received_days": len(tmp), "raw_file": str(raw_path.relative_to(ROOT))}

    merged, segment_of = {}, {}
    for label, values in sources:
        for d, mm in values.items():
            if d in merged:
                print(f"Overlap on {d} between sources; aborting to avoid silently choosing one.")
                return 1
            merged[d], segment_of[d] = mm, label

    days = sorted(merged)
    gaps, prev = [], days[0]
    for d in days[1:]:
        if (d - prev).days > 1:
            gaps.append({"start": (prev + timedelta(days=1)).isoformat(), "end": (d - timedelta(days=1)).isoformat(),
                         "missing_days": (d - prev).days - 1})
        prev = d

    with open(OUT_CSV, "w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle)
        writer.writerow(["date", "precipitation_sum_mm", "source_segment"])
        for d in days:
            writer.writerow([d.isoformat(), merged[d], segment_of[d]])

    after = {p: sha256(p) for p in before}
    assert before == after, "An input file changed while building the extended series."
    metadata = {
        "created_at": datetime.now(timezone.utc).isoformat(),
        "purpose": "Extended daily rainfall series for PARALLAX-URBAN. NEW file; originals untouched.",
        "output_csv": OUT_CSV.name, "output_sha256": sha256(OUT_CSV), "rows": len(days),
        "first_date": days[0].isoformat(), "last_date": days[-1].isoformat(),
        "segments": [rep_a, rep_b], "gap_fill": gap_fill_info, "remaining_gaps": gaps,
        "source": meta.get("source"), "underlying_dataset": meta.get("underlying_dataset"),
        "license": meta.get("license"), "attribution": meta.get("attribution"),
        "grid_point_of_recent_file": grid, "notes": notes,
        "validation": {"inputs_unchanged_after_build": True, "interpolated_values": 0, "filled_days": 0,
                       "max_plausible_daily_mm": MAX_PLAUSIBLE_DAILY_MM},
        "limitations": ["Reanalysis data (ERA5/ERA5-Land), not ground gauge measurements.",
                        "Single grid point (~11 km resolution) represents the whole study area.",
                        "Days not covered by any source are missing, not zero."],
    }
    OUT_META.write_text(json.dumps(metadata, indent=2), encoding="utf-8")
    print(f"Wrote {OUT_CSV.name}: {len(days)} days, {days[0]} to {days[-1]}.")
    for g in gaps:
        print(f"  GAP kept as missing: {g['start']} to {g['end']} ({g['missing_days']} days)")
    print("Inputs verified unchanged by checksum.")
    return 0


if __name__ == "__main__":
    sys.exit(main())

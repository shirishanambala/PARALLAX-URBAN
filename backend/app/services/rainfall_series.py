"""Daily rainfall series loader with explicit coverage and gap reporting.

Prefers the extended series (a NEW file built by scripts/build_extended_rainfall_series.py,
which never modifies the original CSV) and falls back to the original 2022-2024 file.
Missing days are never filled in: gaps are reported as gaps.
"""

from __future__ import annotations

import csv
import functools
from dataclasses import dataclass
from datetime import date, timedelta
from pathlib import Path
from typing import Dict, List, Optional, Tuple

from ..core.config import PROJECT_ROOT

WEATHER_DIR = PROJECT_ROOT / "data" / "processed" / "weather"
ORIGINAL_FILE = "ajit_singh_nagar_precipitation_daily.csv"
EXTENDED_FILE = "ajit_singh_nagar_precipitation_daily_extended.csv"


@dataclass(frozen=True)
class RainfallSeries:
    values: Dict[date, float]
    source_file: str

    @property
    def data_from(self) -> date:
        return min(self.values)

    @property
    def data_through(self) -> date:
        return max(self.values)

    def __len__(self) -> int:
        return len(self.values)

    def latest(self) -> Tuple[date, float]:
        d = self.data_through
        return d, self.values[d]

    def maximum(self) -> Tuple[date, float]:
        d = max(self.values, key=lambda k: self.values[k])
        return d, self.values[d]

    def count_at_least(self, mm: float) -> int:
        return sum(1 for v in self.values.values() if v >= mm)

    def sum_between(self, start: date, end: date) -> Tuple[float, int, int]:
        """(sum of available days, days present, days expected) for start..end inclusive."""
        expected = (end - start).days + 1
        present = [self.values[d] for d in (start + timedelta(days=i) for i in range(expected)) if d in self.values]
        return round(sum(present), 1), len(present), expected

    def segments(self) -> List[Tuple[date, date]]:
        days = sorted(self.values)
        out: List[Tuple[date, date]] = []
        start = prev = days[0]
        for d in days[1:]:
            if (d - prev).days != 1:
                out.append((start, prev))
                start = d
            prev = d
        out.append((start, prev))
        return out

    def gaps(self) -> List[Tuple[date, date, int]]:
        segs = self.segments()
        return [(segs[i][1] + timedelta(days=1), segs[i + 1][0] - timedelta(days=1),
                 (segs[i + 1][0] - segs[i][1]).days - 1) for i in range(len(segs) - 1)]

    def info(self, today: Optional[date] = None) -> dict:
        today = today or date.today()
        return {
            "source_file": self.source_file,
            "data_from": self.data_from.isoformat(),
            "data_through": self.data_through.isoformat(),
            "days_present": len(self),
            "days_behind_today": (today - self.data_through).days,
            "segments": [{"start": a.isoformat(), "end": b.isoformat()} for a, b in self.segments()],
            "gaps": [{"start": a.isoformat(), "end": b.isoformat(), "missing_days": n} for a, b, n in self.gaps()],
            "max_daily_mm": self.maximum()[1],
            "max_daily_date": self.maximum()[0].isoformat(),
        }


def _read(path: Path) -> Dict[date, float]:
    values: Dict[date, float] = {}
    with open(path, newline="", encoding="utf-8") as handle:
        for row in csv.DictReader(handle):
            raw = (row.get("precipitation_sum_mm") or "").strip()
            if not raw:
                continue  # a missing value stays missing
            try:
                values[date.fromisoformat(row["date"].strip()[:10])] = float(raw)
            except (ValueError, KeyError):
                continue
    return values


@functools.lru_cache(maxsize=4)
def _load_cached(path_str: str, mtime: float) -> RainfallSeries:
    path = Path(path_str)
    return RainfallSeries(_read(path), path.name)


def load_rainfall_series(weather_dir: Path = WEATHER_DIR) -> Optional[RainfallSeries]:
    for name in (EXTENDED_FILE, ORIGINAL_FILE):
        path = weather_dir / name
        if path.exists():
            series = _load_cached(str(path), path.stat().st_mtime)
            if len(series):
                return series
    return None

"""Download the catalogued flood-evidence PDFs into data/raw/flood/evidence/ (NEW folder).

Needs internet access. Safe by design:
  * never overwrites a file that already exists,
  * checks that each download really is a PDF (%PDF header),
  * records SHA-256, size, HTTP status and retrieval time in download_log.json,
  * touches nothing else in the project.

Usage (from the backend folder):
  python scripts/fetch_flood_evidence.py --dry-run
  python scripts/fetch_flood_evidence.py
After downloading, follow docs/FLOOD_EVIDENCE_INVESTIGATION.md to georeference and validate.
The Flood Manager's Evidence tab shows the downloaded status automatically.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
REGISTER = ROOT / "data" / "processed" / "flood" / "evidence" / "flood_evidence_register.json"
RAW_DIR = ROOT / "data" / "raw" / "flood" / "evidence"
LOG = RAW_DIR / "download_log.json"


def download(entry_id: str, url: str, dest_dir: Path, opener=urllib.request.urlopen) -> dict:
    """Download one file. Returns a log record. Never overwrites."""
    dest_dir.mkdir(parents=True, exist_ok=True)
    dest = dest_dir / f"{entry_id}.pdf"
    record = {"id": entry_id, "url": url, "file": dest.name, "retrieved_at": datetime.now(timezone.utc).isoformat()}
    if dest.exists():
        record.update({"result": "skipped_exists", "sha256": hashlib.sha256(dest.read_bytes()).hexdigest()})
        return record
    try:
        with opener(url, timeout=120) as response:
            data = response.read()
            record["http_status"] = getattr(response, "status", None)
    except Exception as exc:
        record.update({"result": "failed", "error": f"{type(exc).__name__}: {exc}"})
        return record
    if not data.startswith(b"%PDF"):
        record.update({"result": "rejected_not_pdf", "size_bytes": len(data)})
        return record
    dest.write_bytes(data)
    record.update({"result": "downloaded", "size_bytes": len(data), "sha256": hashlib.sha256(data).hexdigest()})
    return record


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()
    register = json.loads(REGISTER.read_text(encoding="utf-8"))
    todo = [s for s in register["sources"] if s.get("download") and s.get("url")]
    if args.dry_run:
        for s in todo:
            print(f"would download {s['id']}: {s['url']}")
        return 0
    log = json.loads(LOG.read_text(encoding="utf-8")) if LOG.exists() else []
    for s in todo:
        rec = download(s["id"], s["url"], RAW_DIR)
        print(f"{rec['result']:<16} {s['id']}")
        log.append(rec)
    RAW_DIR.mkdir(parents=True, exist_ok=True)
    LOG.write_text(json.dumps(log, indent=2), encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())

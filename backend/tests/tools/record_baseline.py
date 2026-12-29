"""Record the regression baseline from an UNMODIFIED copy of the original backend.

Provenance note: tests/fixtures/existing_api_baseline.json was produced by running this
script against the original project (before any PARALLAX-URBAN change). Re-run it only
against an untouched original; running it on the modified project would defeat its purpose.

    python tests/tools/record_baseline.py <path-to-original-backend-folder>
"""
import json, sys
from pathlib import Path

backend = Path(sys.argv[1]).resolve()
sys.path.insert(0, str(backend))
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import main  # noqa: E402  (original main.py)
from fastapi.testclient import TestClient  # noqa: E402
from regression_utils import URLS, normalize_and_hash  # noqa: E402

client = TestClient(main.app)
root = str(backend.parent)
out = {}
for url in URLS:
    response = client.get(url)
    keys, digest = normalize_and_hash(url, response.json(), root)
    out[url] = {"status": response.status_code, "top_level_keys": keys, "normalized_body_sha256": digest}
target = Path(__file__).resolve().parents[1] / "fixtures" / "existing_api_baseline.json"
target.write_text(json.dumps({"description": "Baseline recorded from the ORIGINAL unmodified backend (file-based endpoints only).",
                              "endpoints": out}, indent=1, sort_keys=True), encoding="utf-8")
print(f"Recorded {len(out)} endpoints to {target}")

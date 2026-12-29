import hashlib
import os
import json
from datetime import datetime, timezone

def compute_sha256(filepath):
    """Compute SHA-256 checksum of a file."""
    sha256_hash = hashlib.sha256()
    with open(filepath, "rb") as f:
        for byte_block in iter(lambda: f.read(4096), b""):
            sha256_hash.update(byte_block)
    return sha256_hash.hexdigest()

# Existing datasets to inventory
datasets = [
    {
        "name": "Andhra Pradesh OSM PBF (Source)",
        "path": r"C:\Users\namba\OneDrive\Desktop\Parallax major\data\raw\osm\andhra_pradesh-latest.osm.pbf",
        "type": "OSM PBF",
        "provenance": "OpenStreetMap via download.openstreetmap.fr",
        "description": "Original Andhra Pradesh OSM extract - source file for clipping"
    },
    {
        "name": "Ajit Singh Nagar Points GeoJSON",
        "path": r"C:\Users\namba\OneDrive\Desktop\Parallax major\data\processed\osm\ajit_singh_nagar_points.geojson",
        "type": "GeoJSON",
        "provenance": "Processed from OSM PBF (Module 2.2.3C)",
        "description": "Ajit Singh Nagar points of interest (116 features)"
    },
    {
        "name": "Ajit Singh Nagar Roads GeoJSON",
        "path": r"C:\Users\namba\OneDrive\Desktop\Parallax major\data\processed\osm\ajit_singh_nagar_lines.geojson",
        "type": "GeoJSON",
        "provenance": "Processed from OSM PBF (Module 2.2.3C)",
        "description": "Ajit Singh Nagar road network (900 features)"
    },
    {
        "name": "Ajit Singh Nagar Buildings GeoJSON",
        "path": r"C:\Users\namba\OneDrive\Desktop\Parallax major\data\processed\osm\ajit_singh_nagar_multipolygons.geojson",
        "type": "GeoJSON",
        "provenance": "Processed from OSM PBF (Module 2.2.3C)",
        "description": "Ajit Singh Nagar building footprints (9,731 features)"
    },
    {
        "name": "OSM Metadata",
        "path": r"C:\Users\namba\OneDrive\Desktop\Parallax major\data\raw\osm\metadata.json",
        "type": "JSON",
        "provenance": "Created during Module 2.2.3C",
        "description": "OSM source provenance and processing metadata"
    },
    {
        "name": "Historical Precipitation CSV",
        "path": r"C:\Users\namba\OneDrive\Desktop\Parallax major\data\processed\weather\ajit_singh_nagar_precipitation_daily.csv",
        "type": "CSV",
        "provenance": "Open-Meteo Historical Weather API (Module 2.2.4)",
        "description": "Daily precipitation 2022-2024 (1,096 days)"
    },
    {
        "name": "Weather Raw API Response",
        "path": r"C:\Users\namba\OneDrive\Desktop\Parallax major\data\raw\weather\raw_openmeto_api_response.json",
        "type": "JSON",
        "provenance": "Open-Meteo Historical Weather API (Module 2.2.4)",
        "description": "Raw API response for historical precipitation"
    },
    {
        "name": "Weather Metadata",
        "path": r"C:\Users\namba\OneDrive\Desktop\Parallax major\data\raw\weather\metadata.json",
        "type": "JSON",
        "provenance": "Created during Module 2.2.4",
        "description": "Weather dataset metadata"
    }
]

inventory = {
    "inventory_date": datetime.now(timezone.utc).isoformat(),
    "inventory_type": "Existing Dataset Preservation Check",
    "module": "2.2.4 - Weather API Integration",
    "datasets": []
}

for ds in datasets:
    if os.path.exists(ds["path"]):
        size = os.path.getsize(ds["path"])
        checksum = compute_sha256(ds["path"])
        modified = datetime.fromtimestamp(os.path.getmtime(ds["path"])).isoformat()
        
        inventory["datasets"].append({
            "name": ds["name"],
            "path": ds["path"],
            "type": ds["type"],
            "size_bytes": size,
            "size_mb": round(size / (1024 * 1024), 2),
            "sha256": checksum,
            "last_modified": modified,
            "provenance": ds["provenance"],
            "description": ds["description"],
            "status": "present"
        })
        print(f"[OK] {ds['name']}: {size} bytes, SHA256: {checksum[:16]}...")
    else:
        inventory["datasets"].append({
            "name": ds["name"],
            "path": ds["path"],
            "type": ds["type"],
            "size_bytes": None,
            "size_mb": None,
            "sha256": None,
            "last_modified": None,
            "provenance": ds["provenance"],
            "description": ds["description"],
            "status": "missing"
        })
        print(f"[MISSING] {ds['name']}: FILE NOT FOUND")

# Save inventory
inventory_path = r"C:\Users\namba\OneDrive\Desktop\Parallax major\data\DATASET_PRESERVATION_INVENTORY.json"
with open(inventory_path, "w", encoding="utf-8") as f:
    json.dump(inventory, f, ensure_ascii=False, indent=2)

print(f"\nPreservation inventory saved to: {inventory_path}")
print(f"Total datasets: {len(inventory['datasets'])}")
print(f"Present: {sum(1 for ds in inventory['datasets'] if ds['status'] == 'present')}")
print(f"Missing: {sum(1 for ds in inventory['datasets'] if ds['status'] == 'missing')}")
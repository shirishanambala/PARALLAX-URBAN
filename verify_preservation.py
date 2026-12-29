"""
Verify preservation of existing datasets by comparing SHA-256 checksums
"""

import json
import hashlib
from pathlib import Path

def compute_sha256(file_path):
    """Compute SHA-256 checksum of a file"""
    sha256_hash = hashlib.sha256()
    with open(file_path, "rb") as f:
        for byte_block in iter(lambda: f.read(4096), b""):
            sha256_hash.update(byte_block)
    return sha256_hash.hexdigest()

def verify_preservation():
    """Verify existing datasets against preservation inventory"""

    inventory_file = Path(__file__).parent / "data" / "DATASET_PRESERVATION_INVENTORY.json"

    print("="*60)
    print("DATASET PRESERVATION VERIFICATION")
    print("="*60)

    if not inventory_file.exists():
        print(f"\nERROR: Preservation inventory not found at {inventory_file}")
        return

    with open(inventory_file, 'r', encoding='utf-8') as f:
        inventory = json.load(f)

    print(f"\nInventory contains {len(inventory['datasets'])} datasets")

    unchanged_count = 0
    modified_count = 0
    missing_count = 0

    for dataset in inventory['datasets']:
        file_path = Path(dataset['path'])
        print(f"\n{dataset['name']}")
        print(f"  File: {file_path.name}")
        print(f"  Path: {file_path}")

        if not file_path.exists():
            print(f"  Status: MISSING")
            missing_count += 1
            continue

        current_checksum = compute_sha256(file_path)
        original_checksum = dataset.get('sha256', 'N/A')

        print(f"  Original checksum: {original_checksum[:16]}...")
        print(f"  Current checksum:  {current_checksum[:16]}...")

        if original_checksum == 'N/A':
            print(f"  Status: NO BASELINE (cannot verify)")
        elif current_checksum == original_checksum:
            print(f"  Status: UNCHANGED")
            unchanged_count += 1
        else:
            print(f"  Status: MODIFIED")
            modified_count += 1

    print("\n" + "="*60)
    print("VERIFICATION SUMMARY")
    print("="*60)
    print(f"Unchanged: {unchanged_count}")
    print(f"Modified: {modified_count}")
    print(f"Missing: {missing_count}")
    print(f"Total: {len(inventory['datasets'])}")

    if modified_count == 0 and missing_count == 0:
        print("\nAll existing datasets preserved successfully.")
    else:
        print("\nWARNING: Some datasets were modified or are missing!")

if __name__ == "__main__":
    verify_preservation()
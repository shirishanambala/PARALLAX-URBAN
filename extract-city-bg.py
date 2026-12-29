
# Usage: python extract-city-bg.py frontend/city.html

import base64
import pathlib
import re
import sys

# Check command-line argument
if len(sys.argv) < 2:
    sys.exit("Usage: python extract-city-bg.py path/to/your.html")

html_file = pathlib.Path(sys.argv[1])

# Check whether HTML file exists
if not html_file.is_file():
    sys.exit(f"HTML file not found: {html_file}")

# Read HTML content
html = html_file.read_text(encoding="utf-8")

# Find embedded JPEG image
match = re.search(
    r'data:image/jpeg;base64,([A-Za-z0-9+/=\s]+)',
    html
)

if not match:
    sys.exit("No embedded JPEG image found in the HTML file.")

# Remove whitespace from Base64 data
image_data = re.sub(r'\s+', '', match.group(1))

try:
    image_bytes = base64.b64decode(image_data, validate=True)
except Exception:
    sys.exit("Invalid Base64 image data.")

# Output location
output_file = (
    pathlib.Path(__file__).resolve().parent
    / "frontend"
    / "public"
    / "city-bg.jpg"
)

# Create public folder if missing
output_file.parent.mkdir(parents=True, exist_ok=True)

# Save image
output_file.write_bytes(image_bytes)

print(f"Success! City background saved to: {output_file}")
print(f"Image size: {len(image_bytes) / 1024:.2f} KB")


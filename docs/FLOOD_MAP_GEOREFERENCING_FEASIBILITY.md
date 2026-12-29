# Flood Map Georeferencing Feasibility

**Module 2.2.3D: Flood Map Georeferencing Feasibility & Validation**

---

## Feasibility Assessment Information

**Assessment Date/Time:** 2026-10-16 (IST, UTC+5:30)

**Assessment Type:** Feasibility and validation for flood map georeferencing

**Study Area:** Ajit Singh Nagar, Vijayawada, Andhra Pradesh, India

**Project Context:** PARALLAX-URBAN urban digital twin prototype focused on flood-risk analysis and parking prediction

---

## Existing Evidence Inventory

### Local Files Inspected

**Status:** NO FLOOD MAP FILES FOUND LOCALLY

**Inspection Results:**
- `data/raw/osm/` - Contains only OSM PBF file and metadata.json (no PDF maps)
- `data/raw/weather/` - Contains only metadata.json (no flood maps)
- `data/raw/benchmarks/` - Empty (only README.md)
- `data/processed/` - Contains only OSM GeoJSON files from Module 2.2.3C
- `data/synthetic/` - Empty (only README.md files)
- `data/sqlite/` - Empty

**File Search Results:**
- No .pdf files found in project directory
- No .tif files found in project directory
- No .tiff files found in project directory

**Assessment:** No flood map PDFs or geospatial flood layers have been downloaded to the local project directory.

---

### Software/Tools Inventory

**Available Tools:**
- Python 3.13.3 with geopandas 1.2.0, pyogrio 0.13.0, shapely 2.2.0
- GDAL/OGR (via pyogrio - supports OSM, GeoJSON, Shapefile formats)
- No rasterio installed
- No QGIS installed
- No GDAL command-line tools (gdal_translate, gdalwarp) available in PATH

**Georeferencing Capability:**
- **PDF Georeferencing:** NOT AVAILABLE - No PDF processing libraries (e.g., pdf2image, pypdf) installed
- **Raster Georeferencing:** NOT AVAILABLE - No QGIS, no GDAL command-line tools, no rasterio
- **Vector Georeferencing:** LIMITED - Can work with vector data (GeoJSON, Shapefile) but cannot georeference from scratch

**Assessment:** Current environment does not have the tools required for PDF georeferencing. Georeferencing would require:
- GIS software (QGIS) OR
- PDF-to-image conversion + raster georeferencing tools OR
- Installation of additional Python packages (which is outside the approved scope for this module)

---

## Authoritative Sources (from Previous Modules)

### NRSC/ISRO Flood Maps

**Source 1: NRSC NDEM**
- **URL:** https://ndem.nrsc.gov.in/documents/Disaster_Document/2024/AP/apflood50dsc11092024/apflood50dsc11092024_vap1.pdf
- **Event Date:** 11 September 2024
- **Satellite Source:** Pleiades Satellite Image, 11-Sep-2024
- **Map Number:** 2024/FL/AP/21c/11092024
- **Format:** PDF map
- **Projection:** WGS 1984 UTM Zone 43N (from metadata)
- **Scale:** 1:19,649
- **Geographic Coverage:** City-level (Vijayawada and surrounding areas)
- **Status:** NOT DOWNLOADED - URL verified in Module 2.2.3A/2.2.3B but not downloaded

**Source 2: APSAC**
- **URL:** https://apsac.ap.gov.in/wp-content/uploads/2024/09/ap_2024_11_09_map1.pdf
- **Event Date:** 11 September 2024
- **Satellite Source:** Pleiades Satellite Image, 11-Sep-2024
- **Map Number:** 2024/FL/AP/21c/11092024
- **Format:** PDF map
- **Projection:** WGS 1984 UTM Zone 43N (from metadata)
- **Scale:** 1:19,649
- **Geographic Coverage:** City-level (Vijayawada and surrounding areas)
- **Status:** NOT DOWNLOADED - URL verified in Module 2.2.3A/2.2.3B but not downloaded

**Source 3: APSAC (TerraSAR X)**
- **URL:** https://apsac.ap.gov.in/wp-content/uploads/2024/09/AP_TERRASARX_6_sep_2024_sat_map.pdf
- **Event Date:** 6 September 2024
- **Satellite Source:** TerraSAR X Satellite Image, 06-Sep-2024 (0600 Hrs IST)
- **Pre-Event Image:** Sentinel-1A, 20-Aug-2024
- **Map Number:** 2024/FL/AP/15/06092024
- **Format:** PDF map
- **Projection:** WGS 1984 UTM Zone 43N (from metadata)
- **Scale:** 1:40,000
- **Geographic Coverage:** City-level (Vijayawada and surrounding areas)
- **Specific Note:** "Due to limitations of High resolution satellite data availability, analysis of flood inundation in Urban areas is not part of this map."
- **Status:** NOT DOWNLOADED - URL verified in Module 2.2.3A/2.2.3B but not downloaded

---

### Academic Sources

**Source 4: Budameru Flood Modelling (NRSC/ISRO)**
- **URL:** https://apsac.ap.gov.in/wp-content/uploads/2024/09/Budameru_Flood%20Modelling_NRSC.pdf
- **Publisher:** NRSC/ISRO
- **Format:** PDF report
- **Content:** Hydrological and hydrodynamic modelling of Budameru River flash floods
- **Key Finding:** "The results reveal that low-lying localities such as Arjith Singh Nagar, Vombay Colony, Bhavani Puram, Rajarajeswaripeta, Payakapuram, Ramakrishna Puram, and Kandrika were most severely affected, with flood depths reaching up to 14.67ft."
- **Status:** NOT DOWNLOADED - URL verified in Module 2.2.3B but not downloaded
- **Evidence Type:** Secondary-source evidence (narrative, not geospatial)

**Source 5: HEC-RAS Budameru Study (Zenodo)**
- **URL:** https://doi.org/10.5281/zenodo.17132156
- **Content:** Academic study of Budameru catchment flood modeling using HEC-RAS
- **Key Finding:** States that "low-lying localities such as Arjith Singh Nagar, Vombay Nagar, Bhavani Puram, Rajarajeswaripeta, Payakapuram, Ramakrishna Puram, and Kandrika were most severely affected, with flood depths reaching up to 14.67ft."
- **Status:** NOT DOWNLOADED - URL verified in Module 2.2.3B but not downloaded
- **Evidence Type:** Secondary-source evidence (narrative, not geospatial)
- **Note:** May have supplementary geospatial data, but not verified in this assessment

---

## Georeferencing Feasibility Assessment

### Current Limitations

**Limitation 1: No Local Files**
- No flood map PDFs have been downloaded to the project directory
- Cannot inspect actual map content, control points, or embedded geospatial information
- Feasibility assessment must rely on metadata from Module 2.2.3A/2.2.3B

**Limitation 2: No Georeferencing Tools**
- No QGIS installed
- No GDAL command-line tools available
- No PDF processing libraries installed
- Current Python stack (geopandas, pyogrio) can read vector data but cannot georeference from scratch

**Limitation 3: Tool Installation Outside Scope**
- Installing QGIS would require system-level software installation (outside approved scope)
- Installing additional Python packages (rasterio, pdf2image, etc.) would require dependency changes (outside approved scope for this module)

**Limitation 4: Control Point Verification Not Possible**
- Cannot verify whether the PDF maps contain sufficient identifiable geographic control points
- Cannot verify coordinate ticks, graticules, or landmarks for georeferencing
- Cannot test projection metadata against actual map content

---

### Projection Metadata Assessment

**Stated Projection:** WGS 1984 UTM Zone 43N

**Analysis:**
- UTM Zone 43N covers longitude 72°E to 78°E (approximately)
- Vijayawada is at approximately 80.64°E longitude
- This is **outside** the standard UTM Zone 43N range
- Vijayawada should be in UTM Zone 44N (78°E to 84°E)

**Potential Explanations:**
1. **Metadata Error:** The stated projection may be incorrect
2. **Non-Standard Zone:** Some regions use extended UTM zones or custom projections
3. **Documented Error:** The PDF metadata may have a typo (43N vs 44N)
4. **Different Datum:** May be using a different coordinate system entirely

**Implication:** The stated projection metadata alone is not sufficient for reliable georeferencing. Verification against actual map content is required.

---

### Evidence Type Classification

**Verified from Local Files:** NONE

**Verified from Authoritative Source:**
- NRSC/ISRO PDF maps exist at documented URLs (Module 2.2.3A/2.2.3B)
- PDFs contain projection metadata (WGS 1984 UTM Zone 43N) and scale information (1:19,649, 1:40,000)
- Academic sources mention "Arjith Singh Nagar" as severely affected (Module 2.2.3B)

**Secondary-Source Evidence:**
- Budameru flood modelling documents mention "Arjith Singh Nagar" with flood depths up to 14.67ft
- This is narrative evidence, not geospatial verification

**Inference:**
- The stated projection (UTM Zone 43N) may be incorrect for Vijayawada's longitude (80.64°E)
- Georeferencing may be feasible with proper tools, but accuracy is uncertain without inspection

**Unresolved:**
- Whether PDF maps contain sufficient control points for georeferencing
- Whether the projection metadata is correct
- Whether Ajit Singh Nagar is within the documented flood inundation areas
- Whether academic study includes downloadable geospatial data

---

## Spatial Alignment Validation

### Current Status

**No Georeferenced Flood Layer Exists:** No flood map has been downloaded or georeferenced.

**OSM Data Available:** Clipped OSM data for Ajit Singh Nagar bounding box (4.8 km²) exists in `data/processed/osm/`

**Comparison Possible:** NOT POSSIBLE - Cannot compare flood extent against OSM data without a georeferenced flood layer

---

## Georeferencing Workflow (Theoretical)

### Required Steps (if tools were available)

**Step 1: Download PDF Maps**
- Download NRSC/ISRO PDF maps from documented URLs
- Store in `data/raw/flood/` directory

**Step 2: Convert PDF to Raster**
- Use PDF-to-image conversion (e.g., pdf2image, QGIS PDF import)
- Extract map image at sufficient resolution
- Save as GeoTIFF or similar raster format

**Step 3: Identify Control Points**
- Identify identifiable geographic features on the map:
  - Vijayawada Railway Station (known coordinates)
  - Krishna River bridge locations
  - Major road intersections
  - Known landmarks from OSM data
- Match map features to real-world coordinates from OSM or reference data

**Step 4: Georeference Raster**
- Use GDAL gdal_translate or QGIS georeferencer
- Apply transformation using control points
- Set correct projection (likely UTM Zone 44N, not 43N as stated)
- Validate residual error (should be < 10-20 meters for acceptable accuracy)

**Step 5: Digitize Flood Extent**
- If georeferencing is successful, digitize flood inundation polygons
- Save as GeoJSON or Shapefile
- Validate against OSM features

**Step 6: Extract Neighbourhood-Level Data**
- Clip flood extent to Ajit Singh Nagar bounding box
- Calculate flood depth within study area (if depth information is available)
- Validate against academic study findings

---

### Validation Checks Required

**Check 1: Control Point Accuracy**
- Identify at least 5-10 control points distributed across the map
- Calculate residual error (RMSE) for georeferencing transformation
- Acceptable threshold: < 20 meters for academic prototype

**Check 2: Projection Consistency**
- Verify correct UTM zone (likely 44N, not 43N as stated)
- Test different projections if initial attempt fails
- Validate against known coordinates

**Check 3: Visual Alignment**
- Overlay georeferenced flood layer on OSM basemap
- Verify that labeled features (Vijayawada Railway Station, etc.) align correctly
- Check for systematic offsets or distortions

**Check 4: Flood Extent Plausibility**
- Verify that flood extent follows expected patterns (along rivers, low-lying areas)
- Check for logical consistency with topography
- Validate against academic study findings

---

## Data Quality and Academic Honesty

### Evidence Labels Used

**Verified from Local Files:** NONE (no flood maps downloaded)

**Verified from Authoritative Source:**
- NRSC/ISRO PDF maps exist at documented URLs
- PDFs contain projection and scale metadata
- Academic sources mention Ajit Singh Nagar flood impact

**Secondary-Source Evidence:**
- Budameru modelling documents mention "Arjith Singh Nagar" with flood depths up to 14.67ft
- This is narrative evidence, not geospatial verification

**Inference:**
- Stated projection (UTM Zone 43N) may be incorrect for Vijayawada
- Georeferencing may be feasible with proper tools

**Unresolved:**
- Neighbourhood-level flood overlap not verified
- Control point availability not verified
- Projection correctness not verified

### What Is NOT Claimed

**NOT Claimed:**
- Verified flood polygon for Ajit Singh Nagar
- Neighbourhood-level flood depth
- Georeferencing accuracy
- Control point coordinates
- Spatial overlap between flood maps and study area
- Flood extent within Ajit Singh Nagar bounding box

**Source of Claims:**
- All claims are based on metadata from Module 2.2.3A/2.2.3B
- No new geospatial analysis performed in this module
- No flood data downloaded or processed

---

## Licensing and Attribution

### NRSC/ISRO Flood Maps

**License:** Government data (likely public domain or government license)

**Attribution Required:** Yes

**Attribution Text:** "NRSC (2024) - Flood Inundated areas in Part of Andhra Pradesh State (as on 11.09.2024), Map no: 2024/FL/AP/21c/11092024, NRSC/ISRO, Hyderabad. E-mail: flood@nrsc.gov.in"

**Disclaimer:** "All geographic information has limitations due to scale, resolution, date and interpretation of the original source materials. No ground verification is done."

---

## Feasibility Assessment

### Overall Feasibility: CONDITIONAL

**Current Status:** NOT FEASIBLE with current environment

**Barriers:**
1. No flood map PDFs downloaded locally
2. No georeferencing tools available (QGIS, GDAL command-line, PDF processing libraries)
3. Tool installation would require system-level changes or dependency modifications (outside approved scope)

**Feasibility with Approved Changes:**
- **IF** PDF maps are downloaded AND
- **IF** QGIS is installed OR appropriate Python packages are installed AND
- **IF** control points can be identified AND
- **IF** projection issues can be resolved

THEN georeferencing may be feasible.

**Estimated Effort:** 2-4 hours for georeferencing, validation, and digitization (assuming tools are available)

**Uncertainty:** HIGH - Cannot verify control point availability or projection correctness without downloading and inspecting the PDFs

---

## Recommended Next Action

### Option 1: Download and Georeference (Requires Approval)

**Required Actions:**
1. Download NRSC/ISRO PDF maps to `data/raw/flood/`
2. Install QGIS or appropriate Python packages (requires approval)
3. Perform georeferencing workflow described above
4. Validate and digitize flood extent
5. Clip to Ajit Singh Nagar study area

**Approval Required For:**
- Dataset download
- Software installation (QGIS or Python packages)
- Georeferencing and digitization workflow

---

### Option 2: Use Academic Study Data (Requires Investigation)

**Required Actions:**
1. Download HEC-RAS study from Zenodo
2. Investigate whether supplementary geospatial data is included
3. If geospatial data is available, assess quality and compatibility
4. If no geospatial data, use narrative findings as qualitative context

**Approval Required For:**
- Dataset download from Zenodo
- Investigation of supplementary data

---

### Option 3: Proceed Without Georeferenced Flood Data (Recommended for Prototype)

**Rationale:**
- Georeferencing requires significant effort and tool installation
- Academic prototype can proceed with synthetic flood scenarios based on:
  - Rainfall data (from Open-Meteo, Module 2.2.4)
  - Topography (from OSM or DEM data)
  - Academic study findings (qualitative context)
- Focus on parking prediction (which has OSM road/building coverage but no parking data)
- Return to flood data integration if time permits or after core infrastructure is built

**Advantages:**
- No additional tool installation required
- Can proceed immediately to weather data acquisition
- Synthetic flood scenarios can be reproducible and documented
- Academic study provides qualitative context for validation

**Disadvantages:**
- No verified neighbourhood-level flood extent
- Synthetic scenarios may not match actual 2024 flood patterns
- Qualitative context only, not quantitative validation

---

## Go/No-Go Recommendation

### Recommendation: NO-GO for Georeferencing in Current Module

**Rationale:**
1. **No Local Files:** Flood maps not downloaded to project directory
2. **No Tools Available:** Georeferencing requires QGIS or additional Python packages (not installed)
3. **Installation Outside Scope:** Tool installation would require dependency changes (outside approved scope for this module)
4. **High Uncertainty:** Cannot verify control point availability or projection correctness without downloading PDFs
5. **Alternative Path Exists:** Prototype can proceed with synthetic flood scenarios and focus on parking prediction

**Recommended Path:** Option 3 - Proceed to Module 2.2.4 (Weather Data Acquisition) and use synthetic flood scenarios with academic study context

**Condition for Revisiting:** If flood data becomes critical for validation, revisit georeferencing after core infrastructure is built and with explicit approval for tool installation.

---

## Files Inspected/Created

### Files Inspected

1. `data/raw/osm/andhra_pradesh-latest.osm.pbf` - Verified OSM data exists
2. `data/raw/osm/metadata.json` - Verified OSM metadata exists
3. `data/processed/osm/` - Verified clipped OSM GeoJSON files exist
4. `data/raw/weather/` - Verified empty (only metadata.json)
5. `data/raw/benchmarks/` - Verified empty
6. `data/synthetic/` - Verified empty
7. `data/sqlite/` - Verified empty
8. Project directory - Verified no PDF, TIF, or TIFF files exist

### Files Created

1. `docs/FLOOD_MAP_GEOREFERENCING_FEASIBILITY.md` - This document

### Files Modified

None

---

## Key Evidence

**Evidence Type: Verified from Authoritative Source**
- NRSC/ISRO PDF maps exist at documented URLs (Module 2.2.3A/2.2.3B)
- PDFs contain projection metadata (WGS 1984 UTM Zone 43N) and scale information
- Academic sources mention "Arjith Singh Nagar" as severely affected

**Evidence Type: Secondary-Source Evidence**
- Budameru flood modelling documents mention "Arjith Singh Nagar" with flood depths up to 14.67ft
- This is narrative evidence, not geospatial verification

**Evidence Type: Inference**
- Stated projection (UTM Zone 43N) may be incorrect for Vijayawada (80.64°E should be UTM Zone 44N)
- Georeferencing may be feasible with proper tools and control points

**Evidence Type: Unresolved**
- Neighbourhood-level flood overlap not verified
- Control point availability not verified
- Projection correctness not verified
- Academic study supplementary data not verified

---

## Remaining Blockers

1. **No Local Flood Maps:** NRSC/ISRO PDF maps not downloaded to project directory
2. **No Georeferencing Tools:** QGIS, GDAL command-line tools, PDF processing libraries not installed
3. **Tool Installation Approval:** Installing tools would require system-level changes or dependency modifications (outside approved scope)
4. **Projection Uncertainty:** Stated projection (UTM Zone 43N) may be incorrect for Vijayawada's longitude
5. **Control Point Verification:** Cannot verify sufficient control points exist without downloading and inspecting PDFs

---

## Recommended Next Module

### Module 2.2.4: Weather Data Acquisition

**Rationale:**
- Georeferencing requires tool installation (outside approved scope)
- Prototype can proceed with synthetic flood scenarios based on rainfall data
- Weather data (Open-Meteo API) does not require additional tool installation
- Rainfall data can support synthetic flood scenario generation
- Academic study provides qualitative context for flood impact in Ajit Singh Nagar

**Proposed Actions:**
1. Query Open-Meteo Historical Weather API for Vijayawada coordinates (16.5394512°N, 80.6404977°E)
2. Download 3-5 years of historical rainfall data
3. Store in CSV format in `data/raw/weather/`
4. Populate metadata.json with actual dataset information
5. Document rainfall patterns and extreme events
6. Plan synthetic flood scenario generation based on rainfall data

**Alternative:** If flood data is deemed critical, revisit georeferencing after Module 2.2.4 with explicit approval for tool installation.

---

## Feasibility Summary

| Factor | Status | Evidence |
|--------|--------|----------|
| Local flood maps available | NO | No PDF/TIF/TIFF files found in project directory |
| Georeferencing tools available | NO | No QGIS, GDAL, or PDF processing libraries installed |
| Projection metadata available | YES | WGS 1984 UTM Zone 43N stated in PDF metadata |
| Projection correctness | UNCERTAIN | Vijayawada (80.64°E) should be UTM Zone 44N, not 43N |
| Control point availability | UNKNOWN | Cannot verify without downloading PDFs |
| Academic study context | YES | Budameru modelling mentions Ajit Singh Nagar as severely affected |
| Neighbourhood-level flood overlap | NOT VERIFIED | No georeferenced flood layer exists |

---

**Feasibility Status:** NO-GO for georeferencing in current module. Recommended to proceed to Module 2.2.4 (Weather Data Acquisition) and use synthetic flood scenarios with academic context.

**Next Step:** Wait for user approval to proceed to Module 2.2.4 or alternative flood data acquisition approach.

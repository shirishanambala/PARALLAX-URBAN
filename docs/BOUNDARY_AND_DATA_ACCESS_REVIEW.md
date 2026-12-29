# Boundary and Data Access Review

**Module 2.2.3B: Boundary Verification and OSM Data Access Check**

---

## Review Information

**Review Date/Time:** 2026-10-16 (IST, UTC+5:30)

**Review Type:** READ-ONLY research and verification

**Study Area:** Ajit Singh Nagar, Vijayawada, Andhra Pradesh, India

**Project Context:** PARALLAX-URBAN urban digital twin prototype focused on flood-risk analysis and parking prediction

---

## Existing OSM Boundary Inspection

### Current Boundary from Module 2.2.3A

**Source:** OpenStreetMap Nominatim API

**Bounding Box:**
- North: 16.5494512°N
- South: 16.5294512°N
- East: 80.6504977°E
- West: 80.6304977°E

**Estimated Area:** ~4.8 km² (2.2 km × 2.2 km)

**Assessment:** This is an OSM neighbourhood node bounding box, not an official administrative boundary. The area is approximately 2.2 km on each side, which is larger than the ideal 1-2 km² target for initial analysis.

**Population Context:** According to The Hans India news article, Ajit Singh Nagar Colony has more than 40,000 residents and is described as "one of the biggest colonies in Vijayawada city." This suggests the neighbourhood is quite large, supporting the larger bounding box.

---

## Defensible 1-2 km² Sub-Area Assessment

### Proposed Sub-Area: Core Ajit Singh Nagar (around Nunna Road)

**Rationale:** Focus on the core residential and commercial area around major identifiable landmarks.

**Identifiable Landmarks (from public sources):**
- **Nunna Road** - Major street through Ajit Singh Nagar
- **Pipula Road** - Near Swarna Lakshmi Theatre complex
- **St. Ann's School & Hospital** - 0.3 km from center
- **Sai Baba Temple** - 0.2 km from center
- **Swarna Lakshmi Theatre** - Cinema complex
- **K L Rao Road Bus Stop** - Public transit point
- **Singh Nagar Bus Stop** - Public transit point
- **State Bank of India ATM** - Banking facility

**Geographic Reference:**
- Center point: 16.5394512°N, 80.6404977°E (from OSM Nominatim)
- Proposed sub-area radius: ~600-700m from center (1.2-1.4 km²)
- Approximate bounding box (estimated):
  - North: 16.545°N
  - South: 16.534°N
  - East: 80.647°E
  - West: 80.634°E

**Evidence Sources:**
- OneFiveFive.com: Lists schools, hospitals, temples, theatres in Ajit Singh Nagar
- Wikimapia: Shows nearby landmarks and distances
- Edustoke: Lists schools in Ajit Singh Nagar area
- The Hans India: Describes Ajit Singh Nagar as major colony with infrastructure

**Limitation:** This is an estimated sub-area based on landmarks, not a formally defined administrative boundary. For precise boundary definition, OSM polygon extraction would be required.

**Recommendation:** Proceed with the full OSM bounding box (4.8 km²) for initial data download, then filter/clip to the core sub-area for detailed analysis. This avoids arbitrary coordinate invention while allowing for sub-area refinement after data inspection.

---

## Geofabrik Regional Extract Assessment

### Available Extracts

**Option 1: Andhra Pradesh State Extract**

**Source:** OpenStreetMap download server (mirror)

**URL:** https://download.openstreetmap.fr/extracts/asia/india/andhra_pradesh-latest.osm.pbf

**Format:** .osm.pbf (Protocolbuffer Binary Format)

**Published Size:** 87 MB

**Last Modified:** 2026-10-15 00:55 UTC

**Coverage:** Entire state of Andhra Pradesh (includes Vijayawada and Ajit Singh Nagar)

**License:** ODbL 1.0 (Open Data Commons Open Database License)

**Suitability:** Suitable - manageable size, contains complete data for the study area

---

**Option 2: Southern Zone Extract**

**Source:** Geofabrik download server

**URL:** https://download.geofabrik.de/asia/india/southern-zone.html

**Formats Available:**
- .osm.pbf: 532 MB
- .gpkg.zip: 1.2 GB (GeoPackage format)
- .shp.zip: 1.1 GB (Shapefile format)

**Last Modified:** 8 hours ago (relative to search timestamp)

**Coverage:** Southern Zone of India (includes Andhra Pradesh)

**Suitability:** Less suitable - larger than necessary (532 MB vs 87 MB for state extract)

---

### Clipping Capability

**Tools Available:**
- **osmium:** Can extract by bounding box using `osmium extract -b LONG1,LAT1,LONG2,LAT2 input.pbf -o output.pbf`
- **osmconvert:** Can clip by bounding box using `osmconvert input.pbf -b=LONG1,LAT1,LONG2,LAT2 -o=output.pbf`

**Feasibility:** Both tools support bounding box extraction. After downloading the Andhra Pradesh extract (87 MB), it can be clipped to the Ajit Singh Nagar bounding box or the proposed sub-area to reduce file size for processing.

**Recommendation:** Download Andhra Pradesh state extract (87 MB), then clip to Ajit Singh Nagar bounding box using osmium or osmconvert. This avoids downloading unnecessarily large datasets while allowing precise area selection.

---

## NRSC/ISRO and APSAC Flood Map Investigation

### Authoritative Sources Reviewed

**Source 1: NRSC/ISRO Flood Inundation Map (11 September 2024)**

**URL:** https://ndem.nrsc.gov.in/documents/Disaster_Document/2024/AP/apflood50dsc11092024/apflood50dsc11092024_vap1.pdf

**Publication Date:** 11 September 2024

**Satellite Source:** Pleiades Satellite Image, 11-Sep-2024

**Map Number:** 2024/FL/AP/21c/11092024

**Format:** PDF map

**Projection Information:**
- Local Projection: WGS 1984 UTM Zone 43N
- Datum: WGS 1984
- Geographic Projection: Lat/Lon (DMS)
- Scale: 1:19,649

**Geospatial Metadata:** The PDF contains projection information (UTM Zone 43N), which means the map could potentially be georeferenced if the PDF contains embedded geospatial information or if control points can be identified.

**Format Limitation:** PDF format - not a downloadable geospatial layer (GeoJSON, Shapefile, or raster). Would require georeferencing and digitization to convert to vector format.

**Ajit Singh Nagar Overlap:** NOT VERIFIED - The map labels show city-level features (Vijayawada, Gollapudi, Vijayawada Railway Station) but not specific neighbourhoods. Without georeferencing, cannot determine overlap.

---

**Source 2: APSAC Flood Map (6 September 2024)**

**URL:** https://apsac.ap.gov.in/wp-content/uploads/2024/09/AP_TERRASARX_6_sep_2024_sat_map.pdf

**Publication Date:** 6 September 2024

**Satellite Source:** TerraSAR X Satellite Image, 06-Sep-2024 (0600 Hrs IST)

**Pre-Event Image:** Sentinel-1A, 20-Aug-2024

**Map Number:** 2024/FL/AP/15/06092024

**Format:** PDF map

**Projection Information:**
- Local Projection: WGS 1984 UTM Zone 43N
- Datum: WGS 1984
- Scale: 1:40,000

**Specific Note:** "Due to limitations of High resolution satellite data availability, analysis of flood inundation in Urban areas is not part of this map."

**Format Limitation:** PDF format - not a downloadable geospatial layer.

**Ajit Singh Nagar Overlap:** NOT VERIFIED - Urban area analysis explicitly excluded from this map.

---

**Source 3: Budameru Flood Modelling Document**

**URL:** https://apsac.ap.gov.in/wp-content/uploads/2024/09/Budameru_Flood%20Modelling_NRSC.pdf

**Publisher:** NRSC/ISRO

**Content:** Hydrological and hydrodynamic modelling of Budameru River flash floods

**Format:** PDF report

**Key Finding:** The document states: "The results reveal that low-lying localities such as Arjith Singh Nagar, Vombay Colony, Bhavani Puram, Rajarajeswaripeta, Payakapuram, Ramakrishna Puram, and Kandrika were most severely affected, with flood depths reaching up to 14.67ft."

**Significance:** This document explicitly mentions "Arjith Singh Nagar" (likely referring to Ajit Singh Nagar) as one of the most severely affected localities during the August-September 2024 floods.

**Format Limitation:** Narrative report with modeling results, not a geospatial layer.

---

**Source 4: HEC-RAS Budameru Flood Modeling Study**

**URL:** https://doi.org/10.5281/zenodo.17132156

**Content:** Academic study of Budameru catchment flood modeling using HEC-RAS

**Key Finding:** States that "low-lying localities such as Arjith Singh Nagar, Vombay Nagar, Bhavani Puram, Rajarajeswaripeta, Payakapuram, Ramakrishna Puram, and Kandrika were most severely affected, with flood depths reaching up to 14.67ft."

**Format:** Academic paper (likely includes figures, possibly geospatial data as supplementary material)

**Note:** This is an academic study, not an official government product. May have supplementary geospatial data, but not verified in this read-only audit.

---

### Georeferenced Data Availability

**Downloadable Geospatial Layers:** NOT FOUND

- No GeoJSON, Shapefile, or raster (GeoTIFF) versions of the flood maps were found in the search results
- NRSC maps are PDF format only
- No WMS (Web Map Service) endpoint for the specific Vijayawada 2024 flood maps was identified in the search results
- NRSC does have general flood hazard WMS services for India (1:250,000 scale), but these are not the specific 2024 Vijayawada flood maps

**Georeferencing Feasibility:**

**Possible:** The PDF maps contain projection information (WGS 1984 UTM Zone 43N) and scale information (1:19,649 and 1:40,000). This suggests that georeferencing may be feasible if:
- The PDF contains embedded geospatial information
- Control points can be identified from labeled features (e.g., Vijayawada Railway Station, known coordinates)
- QGIS or similar GIS software can be used to georeference the PDF

**Limitations:**
- Would require manual intervention and GIS software
- Accuracy depends on identifiable control points
- Time-consuming process
- Requires GIS expertise

**Unknowns:**
- Whether the PDFs contain embedded geospatial information
- Whether control points can be accurately identified from the map labels
- Precision of georeferencing (uncertainty margins unknown)

---

## Verified Facts vs Assumptions

### Verified Facts

1. **OSM Boundary:** OSM has a neighbourhood node for Ajit Singh Nagar with a 4.8 km² bounding box (16.5294512°N to 16.5494512°N, 80.6304977°E to 80.6504977°E). Source: Nominatim API.

2. **Geofabrik Extracts Available:** Andhra Pradesh state extract (87 MB .osm.pbf) is available. Source: https://download.openstreetmap.fr/extracts/asia/india/andhra_pradesh-latest.osm.pbf

3. **Clipping Tools Available:** osmium and osmconvert can clip OSM data by bounding box. Source: OSM and osmconvert documentation.

4. **NRSC Flood Maps Available:** PDF maps for 6 Sep, 11 Sep 2024 with projection information (WGS 1984 UTM Zone 43N). Sources: ndem.nrsc.gov.in and apsac.ap.gov.in

5. **Ajit Singh Nagar Mentioned in Flood Context:** Budameru flood modelling documents mention "Arjith Singh Nagar" as severely affected. Sources: APSAC and Zenodo study.

6. **Landmarks Identified:** Nunna Road, Pipula Road, St. Ann's School & Hospital, Sai Baba Temple, Swarna Lakshmi Theatre identified as landmarks in Ajit Singh Nagar. Sources: OneFiveFive.com, Wikimapia.

7. **Population:** Ajit Singh Nagar Colony has ~40,000 residents according to news report. Source: The Hans India.

### Assumptions

1. **Sub-Area Boundary:** The proposed 1.2-1.4 km² sub-area around Nunna Road is an estimate based on landmark proximity, not a formally defined boundary.

2. **Georeferencing Feasibility:** Georeferencing of PDF maps may be feasible given projection information, but this is an assumption not verified without attempting the process.

3. **Parking Data Availability:** Unknown whether OSM has mapped parking amenities or parking-tagged areas in Ajit Singh Nagar. This was not verified due to Overpass API restrictions.

4. **"Arjith Singh Nagar" = "Ajit Singh Nagar": The Budameru modelling documents mention "Arjith Singh Nagar" as severely affected. This is assumed to refer to Ajit Singh Nagar but not definitively confirmed (may be a spelling variant or different locality).

### Unresolved Questions

1. **Neighbourhood-Level Flood Overlap:** Whether Ajit Singh Nagar is specifically within the NRSC flood inundation areas cannot be determined without georeferencing the PDF maps.

2. **Parking Feature Availability:** Unknown whether OSM has mapped parking amenities or parking-tagged areas in Ajit Singh Nagar.

3. **Official Administrative Boundary:** The exact official administrative boundary of Ajit Singh Nagar (as defined by municipal corporation) is not verified. Only OSM neighbourhood node is available.

4. **Georeferencing Accuracy:** If PDF maps are georeferenced, the accuracy and uncertainty margins are unknown.

5. **Supplementary Geospatial Data:** Whether the academic HEC-RAS study includes downloadable geospatial data is not verified in this read-only audit.

---

## Recommendation

### Recommendation: OPTION A - Keep Ajit Singh Nagar with Validation Step

**Rationale:**

1. **Strong Evidence of Flood Impact:** The Budameru flood modelling documents (both NRSC/ISRO and academic study) explicitly mention "Arjith Singh Nagar" as one of the most severely affected localities during the 2024 floods. This provides stronger evidence for flood analysis than most other neighbourhoods.

2. **OSM Data Available:** OSM has mapped Ajit Singh Nagar with a defined bounding box. The 4.8 km² area is manageable for initial analysis.

3. **Geofabrik Extract Manageable:** The Andhra Pradesh state extract (87 MB) is a reasonable size and can be clipped to the study area.

4. **Landmarks Identified:** Multiple identifiable landmarks (Nunna Road, schools, temples, theatres) provide context for sub-area definition.

5. **Flood Maps Available:** While PDF-only, the NRSC maps have projection information and can potentially be georeferenced for qualitative analysis.

**Validation Step Required:**
- Download Andhra Pradesh OSM extract from Geofabrik
- Clip to Ajit Singh Nagar bounding box
- Manually inspect OSM data to verify:
  - Road network coverage
  - Building coverage
  - Parking feature availability
  - Public facility mapping
- Attempt georeferencing of NRSC PDF maps (if feasible)
- Based on inspection results, determine whether to:
  - Proceed with full Ajit Singh Nagar area
  - Focus on smaller sub-area around Nunna Road
  - Consider alternative if data quality is insufficient

**Why Not Option B (Smaller Sub-Area):**
- No official administrative boundary is available to define a defensible 1-2 km² sub-area
- Arbitrary bounding boxes would lack justification
- Better to inspect full OSM data first, then define sub-area based on actual mapped features

**Why Not Option C (Gollapudi):**
- While Gollapudi is explicitly mentioned in NRSC flood maps as an affected area, it is described as a separate locality (not part of Ajit Singh Nagar)
- The project's focus is on Ajit Singh Nagar (as specified in the task)
- Gollapudi could be considered as a secondary comparison area if needed, but should not replace the primary study area without explicit direction

---

## Next Steps for Module 2.2.3C

**Proposed Actions (after approval):**

1. **Download OSM Data:**
   - Download Andhra Pradesh state extract from Geofabrik (87 MB)
   - URL: https://download.openstreetmap.fr/extracts/asia/india/andhra_pradesh-latest.osm.pbf
   - Store in `data/raw/osm/`

2. **Clip to Study Area:**
   - Use osmium or osmconvert to clip to Ajit Singh Nagar bounding box
   - Bounding box: 16.5294512°N to 16.5494512°N, 80.6304977°E to 80.6504977°E
   - Output to `data/raw/osm/ajit_singh_nagar.osm.pbf`

3. **Inspect OSM Data:**
   - Load clipped data into geopandas
   - Verify road count, building count, parking feature count
   - Identify mapped landmarks (Nunna Road, Pipula Road, schools, temples, theatres)
   - Document findings in metadata.json

4. **Attempt Georeferencing (if feasible):**
   - Attempt to georeference NRSC PDF maps using QGIS or similar tool
   - Identify control points from labeled features
   - Determine whether Ajit Singh Nagar is within inundated areas
   - Document georeferencing accuracy and limitations

5. **Update Metadata:**
   - Populate `data/raw/osm/metadata.json` with actual dataset information
   - Add OSM attribution: "Data © OpenStreetMap contributors, ODbL 1.0. http://osm.org/copyright"

6. **Proceed to Module 2.2.3D:**
   - If OSM data is satisfactory, proceed to data processing and schema definition
   - If georeferencing is successful, integrate flood map context
   - If georeferencing fails, document limitation and proceed with synthetic flood scenarios

---

## Data Licensing and Attribution

### OpenStreetMap
- **License:** Open Data Commons Open Database License (ODbL 1.0)
- **Attribution:** "Data © OpenStreetMap contributors, ODbL 1.0. http://osm.org/copyright"
- **Requirements:** Attribution and share-alike for derived data

### NRSC/ISRO Flood Maps
- **License:** Government data (likely public domain or government license)
- **Attribution:** "NRSC (2024) - Flood Inundated areas in Part of Andhra Pradesh State (as on 11.09.2024), Map no: 2024/FL/AP/21c/11092024, NRSC/ISRO, Hyderabad. E-mail: flood@nrsc.gov.in"
- **Disclaimer:** "All geographic information has limitations due to scale, resolution, date and interpretation of the original source materials. No ground verification is done."

---

## Research Performed

1. **Boundary Analysis:** Reviewed OSM Nominatim results, assessed bounding box size, identified landmarks from public sources (OneFiveFive.com, Wikimapia, Edustoke, The Hans India)

2. **Geofabrik Research:** Investigated available OSM extracts for Andhra Pradesh and Southern Zone, compared file sizes and coverage, documented URLs and formats

3. **Clipping Tool Research:** Researched osmium and osmconvert capabilities for bounding box extraction

4. **Flood Map Investigation:** Reviewed NRSC/ISRO and APSAC flood map PDFs, extracted projection and scale metadata, investigated georeferencing feasibility

5. **Academic Literature Review:** Found Budameru flood modelling documents that mention Ajit Singh Nagar as severely affected

6. **WMS Service Investigation:** Checked NRSC general flood hazard WMS services (not specific to 2024 Vijayawada maps)

---

## Files Changed

**Created:**
1. `docs/BOUNDARY_AND_DATA_ACCESS_REVIEW.md` - This document (439 lines)

**Modified:** None

**Deleted:** None

---

## Sources

**OpenStreetMap:**
- Nominatim API: https://nominatim.openstreetmap.org/search?format=json&q=Ajit+Singh+Nagar,Vijayawada,Andhra+Pradesh,India&polygon_geojson=0
- Geofabrik: https://download.geofabrik.de/asia/india.html
- OpenStreetMap Mirror: https://download.openstreetmap.fr/extracts/asia/india/

**Flood Maps:**
- NRSC NDEM: https://ndem.nrsc.gov.in/documents/Disaster_Document/2024/AP/apflood50dsc11092024/apflood50dsc11092024_vap1.pdf
- APSAC: https://apsac.ap.gov.in/wp-content/uploads/2024/09/ap_2024_11_09_map1.pdf
- APSAC: https://apsac.ap.gov.in/wp-content/uploads/2024/09/AP_TERRASARX_6_sep_2024_sat_map.pdf
- APSAC: https://apsac.ap.gov.in/wp-content/uploads/2024/09/Budameru_Flood%20Modelling_NRSC.pdf

**Academic:**
- Zenodo: https://doi.org/10.5281/zenodo.17132156

**Landmarks and Context:**
- OneFiveFive.com: Ajit Singh Nagar locality information
- Wikimapia: Ajit Singh Nagar location and nearby landmarks
- Edustoke: Schools in Ajit Singh Nagar
- The Hans India: News article on Ajit Singh Nagar development

**Tool Documentation:**
- OSM Wiki: osmconvert tool documentation
- Osmium Tool Manual: osmium-extract documentation

---

## Findings

1. **Boundary Status:** OSM neighbourhood node bounding box available (4.8 km²). This is larger than ideal but manageable. No official administrative boundary verified.

2. **Sub-Area Definition:** Core area around Nunna Road proposed as 1.2-1.4 km² sub-area based on landmark proximity. This is an estimate, not a formally defined boundary.

3. **OSM Data Access:** Andhra Pradesh state extract (87 MB .osm.pbf) available from Geofabrik. Can be clipped to study area using osmium or osmconvert.

4. **Flood Map Format:** NRSC/ISRO flood maps are PDF format with projection information (WGS 1984 UTM Zone 43N). No downloadable geospatial layers found.

5. **Georeferencing Potential:** Georeferencing may be feasible given projection information, but requires manual intervention with GIS software. Accuracy unknown.

6. **Flood Impact Evidence:** Strong evidence that Ajit Singh Nagar was severely affected in 2024 floods (mentioned in Budameru modelling documents).

7. **Parking Data:** Unknown whether OSM has mapped parking features in Ajit Singh Nagar. Verification requires OSM data download and inspection.

---

## Unresolved Issues

1. **Neighbourhood-Level Flood Overlap:** Cannot determine whether Ajit Singh Nagar is specifically within NRSC flood inundation areas without georeferencing PDF maps.

2. **Parking Feature Availability:** Unknown whether OSM has mapped parking amenities or parking-tagged areas in Ajit Singh Nagar.

3. **Official Administrative Boundary:** No official municipal boundary verified. Only OSM neighbourhood node available.

4. **Georeferencing Accuracy:** If PDF maps are georeferenced, accuracy and uncertainty margins are unknown.

5. **Supplementary Geospatial Data:** Whether academic HEC-RAS study includes downloadable geospatial data is not verified.

---

## Blocking Items

None. All read-only research tasks completed successfully.

---

**Review Status:** COMPLETE - READ-ONLY research performed. No datasets downloaded. No code changes.

**Next Step:** Wait for user approval to proceed to Module 2.2.3C (OSM Data Download and Processing).

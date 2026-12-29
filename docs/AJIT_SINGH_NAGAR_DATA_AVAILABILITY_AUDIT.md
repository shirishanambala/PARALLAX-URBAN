# Ajit Singh Nagar Data Availability Audit

**Module 2.2.3A: Ajit Singh Nagar Data Availability Audit**

---

## Audit Information

**Audit Date/Time:** 2026-10-16 (Timezone: IST, UTC+5:30)

**Audit Type:** READ-ONLY data availability audit

**Study Area:** Ajit Singh Nagar, Vijayawada, Andhra Pradesh, India

**Project Context:** PARALLAX-URBAN urban digital twin prototype focused on flood-risk analysis and parking prediction

---

## Candidate Boundary and Evidence

### Primary Candidate Boundary

**Source:** OpenStreetMap Nominatim API

**Query URL:** https://nominatim.openstreetmap.org/search?format=json&q=Ajit+Singh+Nagar,Vijayawada,Andhra+Pradesh,India&polygon_geojson=0

**Query Timestamp:** 2026-10-16

**Results:**
- **OSM Node ID:** 11601717406
- **OSM Type:** Node (neighbourhood)
- **Center Coordinates:** 16.5394512°N, 80.6404977°E
- **Bounding Box:**
  - North: 16.5494512°N
  - South: 16.5294512°N
  - East: 80.6504977°E
  - West: 80.6304977°E
- **Display Name:** Ajit Singh Nagar, Devi Nagar, Vijayawada, Vijayawada Urban Mandal, NTR District, Andhra Pradesh, 520001, India

**Estimated Area:** Approximately 2.2 km × 2.2 km ≈ 4.8 km² (based on bounding box)

**Verification:** The bounding box is derived from OpenStreetMap, which is a community-mapped source. This is not an official government boundary but represents the neighbourhood as mapped in OSM.

**Alternative Sources Considered:**
- Wikimapia: Coordinates 16°32'19"N 80°38'25"E (16.5386°N, 80.6403°E)
- DistancesFrom.com: Coordinates 16.5378°N, 80.6396°E
- Bharatpedia: Coordinates 16°32′18″N 80°38′24″E (16.538391°N, 80.640042°E)

**Consistency:** All sources report coordinates within approximately 0.002° (~200m) of each other, confirming the general location.

**Recommendation:** Use the OSM bounding box (16.5294512°N to 16.5494512°N, 80.6304977°E to 80.6504977°E) as the candidate boundary. This area is slightly larger than the ideal 1-2 km² target but manageable for initial analysis.

---

## OpenStreetMap Availability Audit

### OSM Data Source

**Source:** OpenStreetMap (via Nominatim API)

**License:** Open Data Commons Open Database License (ODbL 1.0) - Requires attribution and share-alike

**Attribution Required:** "Data © OpenStreetMap contributors, ODbL 1.0. http://osm.org/copyright"

### OSM Query Attempts

**Attempt 1: Overpass API**
- **Query URL:** https://overpass-api.de/api/interpreter?data=[out:json];(way["highway"](around:500,16.538391,80.640042););out count;
- **Result:** HTTP 406 (Not Acceptable) - Overpass API requires specific content-type headers or format specification
- **Status:** FAILED - Could not execute feature count query via Overpass API due to API policy restrictions

**Attempt 2: Overpass API (direct access)**
- **Query URL:** https://overpass-api.de/api/interpreter
- **Result:** HTTP 406 (Not Acceptable)
- **Status:** FAILED - Same restriction

**Note:** The Overpass API requires proper HTTP headers (Content-Type: application/json) and cannot be accessed via simple GET requests from the webfetch tool. To obtain actual feature counts, a direct API call with proper headers would be required (not possible in this read-only audit).

### OSM Data Availability Assessment

**Inferred Availability:**
Based on the successful Nominatim query returning a neighbourhood node with a bounding box, OpenStreetMap has mapped Ajit Singh Nagar. The presence of an OSM node for the neighbourhood indicates that at least some features (roads, buildings, or points of interest) have been mapped in the area.

**Feature Counts:** NOT VERIFIED - Could not query actual counts due to Overpass API restrictions.

**Expected Features (based on OSM presence):**
- Roads and streets: LIKELY present (OSM typically maps road networks in urban areas)
- Buildings: LIKELY present (OSM typically has building footprints in Indian cities)
- Parking-related features: UNKNOWN (requires specific query to verify)
- Public facilities and amenities: UNKNOWN (requires specific query to verify)

**Verification Required:** To obtain actual feature counts, a direct Overpass API query with proper HTTP headers would be needed, or download of the Vijayawada OSM extract from Geofabrik and manual inspection of the Ajit Singh Nagar area.

---

## 2024 Flood Map Availability Audit

### Authoritative Sources Identified

**Source 1: NRSC/ISRO (National Remote Sensing Centre, Indian Space Research Organisation)**

**Document:** "Flood Inundation Areas Surrounding Vijayawada, Andhra Pradesh"

**URL:** https://ndem.nrsc.gov.in/documents/Disaster_Document/2024/AP/apflood50dsc11092024/apflood50dsc11092024_vap1.pdf

**Publication Date:** 11 September 2024

**Satellite Source:** Pleiades Satellite Image, 11-Sep-2024

**Map Number:** 2024/FL/AP/21c/11092024

**Format:** PDF map

**Attribution Required:** "NRSC (2024) - Flood Inundated areas in Part of Andhra Pradesh State (as on 11.09.2024), Map no: 2024/FL/AP/21c/11092024, NRSC/ISRO, Hyderabad. E-mail: flood@nrsc.gov.in"

**Spatial Coverage:** City-level (Vijayawada and surrounding areas)

**Geographic Features Labeled:**
- Vijayawada (M)
- Gollapudi
- Vijayawada Railway Station
- Various other areas in NTR District

**Resolution:** Not explicitly documented in map metadata visible in web preview

**Format Limitation:** PDF map - Not a downloadable geospatial layer (GeoJSON, Shapefile, or raster). Would require georeferencing and digitization to convert to vector format.

**Ajit Singh Nagar Overlap:** NOT VERIFIED - The map is a city-level PDF. Without georeferencing, it is not possible to determine whether Ajit Singh Nagar is specifically within the inundated areas. The map labels show Vijayawada (M) and surrounding areas, but neighbourhood-level detail is not visible in the web preview.

---

**Source 2: Andhra Pradesh Space Applications Centre (APSAC)**

**Document:** "Flood Inundation Areas Surrounding Vijayawada, Andhra Pradesh"

**URL:** https://apsac.ap.gov.in/wp-content/uploads/2024/09/ap_2024_11_09_map1.pdf

**Publication Date:** 11 September 2024

**Satellite Source:** Pleiades Satellite Image, 11-Sep-2024

**Format:** PDF map

**Attribution Required:** Same as Source 1 (NRSC/ISRO)

**Spatial Coverage:** City-level (Vijayawada and surrounding areas)

**Format Limitation:** PDF map - Not a downloadable geospatial layer.

**Ajit Singh Nagar Overlap:** NOT VERIFIED - Same limitation as Source 1.

---

**Source 3: APSAC - Additional Satellite Maps**

**Document:** "Flood Inundation Areas Surrounding Vijayawada, Andhra Pradesh"

**URL:** https://apsac.ap.gov.in/wp-content/uploads/2024/09/AP_TERRASARX_6_sep_2024_sat_map.pdf

**Publication Date:** 6 September 2024

**Satellite Source:** TerraSAR X Satellite Image, 06-Sep-2024 (0600 Hrs IST)

**Pre-Event Image:** Sentinel-1A, 20-Aug-2024

**Map Number:** 2024/FL/AP/15/06092024

**Format:** PDF map

**Attribution Required:** "NRSC (2024) - Flood Inundated areas in Part of Andhra Pradesh State (as on 06.09.2024), Map no: 2024/FL/AP/15/06092024, NRSC/ISRO, Hyderabad"

**Spatial Coverage:** City-level (Vijayawada and surrounding areas)

**Specific Note:** "Due to limitations of High resolution satellite data availability, analysis of flood inundation in Urban areas is not part of this map."

**Ajit Singh Nagar Overlap:** NOT VERIFIED - Urban area analysis explicitly excluded from this map.

---

**Source 4: APSAC - NTR District Inundation Map**

**Document:** "Rain Induced Flood Inundation Areas in NTR District, Andhra Pradesh"

**URL:** https://apsac.ap.gov.in/wp-content/uploads/2024/09/NTR_Inundation%20Map.pdf

**Satellite Source:** Sentinel-1A Satellite Image, 01.09.2024 (06:00 Hrs IST)

**Format:** PDF map

**Spatial Coverage:** NTR District (includes Vijayawada Rural areas)

**Areas Labeled:** Vijayawada (Rural), Vijayawada West, Vijayawada Central, Vijayawada North, Vijayawada East

**Scale:** 0, 0.5, 1 Km legend visible

**Ajit Singh Nagar Overlap:** NOT VERIFIED - The map shows Vijayawada divisions but not specific neighbourhoods like Ajit Singh Nagar.

---

**Source 5: Andhra Pradesh State Disaster Management Authority (APSDMA)**

**Document:** Flood situation report

**URL:** https://apsdma.ap.gov.in/files/06104de92b01f273eead196a654d65dc.pdf

**Publication Date:** September 2024

**Format:** PDF report

**Content:** Narrative description of flood situation, rainfall statistics, affected areas

**Specific Mention of Affected Areas:**
- "Flood Affected area due to heavy rains on 01 September 2024 based on Satellite data (source: NRSC)"
- "enroute low lying areas along the Budameru course such as Elaprolu, Rayanapadu, Gollapudi, Jakkampudi Colony, Singh Nagar, Gunadala and Ramavarappadu of NTR Districts were inundated"

**Note:** Mentions "Singh Nagar" (potentially referring to Ajit Singh Nagar) as an affected area.

**Format Limitation:** Narrative report, not a geospatial map or layer.

---

### Flood Map Summary

**Available Products:**
- 4 PDF maps from NRSC/ISRO via APSAC
- 1 narrative report from APSDMA

**Formats:**
- All maps are PDF format (not downloadable geospatial layers)
- One narrative report (text document)

**Spatial Resolution:**
- Not explicitly documented in map metadata
- Scale bars visible (0, 0.5, 1 Km on NTR District map)

**Geographic Overlap with Ajit Singh Nagar:**
- NOT VERIFIED - All maps are city-level or district-level PDFs
- Neighbourhood-level inundation not visible in web previews
- Would require georeferencing and digitization to determine overlap

**Additional Note:** APSDMA report mentions "Singh Nagar" as an affected area, which may refer to Ajit Singh Nagar, but this is not definitively confirmed without geospatial analysis.

---

## Suitability Evaluation

### Comparison Table

| Factor | Assessment | Evidence |
|--------|------------|----------|
| **Flood Data Evidence** | PARTIAL | NRSC/ISRO PDF maps available for city-level flood inundation (11 Sep 2024, 6 Sep 2024, 1 Sep 2024). APSDMA report mentions "Singh Nagar" as affected. No neighbourhood-level geospatial layer available. |
| **OSM Road Coverage** | LIKELY | OSM has a neighbourhood node for Ajit Singh Nagar with bounding box, indicating road network has been mapped. Actual road count not verified due to Overpass API restrictions. |
| **OSM Building Coverage** | LIKELY | OSM typically has building footprints in Indian urban areas. Actual building count not verified. |
| **Mapped Parking Features** | UNKNOWN | Overpass API query failed. Cannot verify parking amenity count or parking-tagged areas. |
| **Potential for Validation** | LIMITED | Flood maps are PDF only (require georeferencing/digitization). OSM data available but feature counts not verified. Parking data unknown. |
| **Known Data Gaps** | MULTIPLE | (1) No actual OSM feature counts verified; (2) No downloadable geospatial flood layer; (3) Neighbourhood-level flood overlap not verified; (4) Parking feature availability unknown; (5) No ground-truth validation data. |

---

## Recommendation

### Recommendation: PROCEED WITH CAUTION

**Rationale:**

1. **OSM Data Available:** OpenStreetMap has mapped Ajit Singh Nagar (confirmed via Nominatim API). While actual feature counts could not be verified due to Overpass API restrictions, the presence of a neighbourhood node strongly suggests that roads and buildings are mapped.

2. **Flood Data Available at City Level:** NRSC/ISRO has published authoritative flood inundation maps for Vijayawada for September 2024. While these are PDF maps (not geospatial layers), they provide evidence of flooding in the city and can be georeferenced for analysis.

3. **Specific Mention in APSDMA Report:** The APSDMA report mentions "Singh Nagar" as an affected area, which may refer to Ajit Singh Nagar. This provides additional evidence of flood impact in the area.

4. **Limitations Acknowledged:** The primary limitations are:
   - PDF maps require georeferencing and digitization
   - Neighbourhood-level flood overlap not verified
   - Parking feature availability unknown
   - No ground-truth validation data

### Alternative Consideration

If precise neighbourhood-level flood inundation data is critical for the project, consider:
- **Alternative Candidate:** Gollapudi (explicitly mentioned in NRSC flood maps as an affected area)
- **Alternative Approach:** Use city-level flood maps as regional context and generate synthetic flood scenarios for Ajit Singh Nagar based on topography and rainfall data

### Recommended Next Step

**Option 1 (Recommended):** Proceed with Ajit Singh Nagar as the study area, with the understanding that:
- OSM data will be downloaded from Geofabrik (Vijayawada extract) and filtered to the Ajit Singh Nagar bounding box
- Flood maps will be georeferenced (if feasible) or used as qualitative context
- Synthetic flood scenarios may be required for detailed analysis

**Option 2:** Select Gollapudi as an alternative study area, given its explicit mention in NRSC flood maps as an affected area.

**Option 3:** Defer boundary finalization until georeferencing of NRSC flood maps can be performed to verify Ajit Singh Nagar overlap.

---

## Data Licensing and Attribution Notes

### OpenStreetMap
- **License:** Open Data Commons Open Database License (ODbL 1.0)
- **Attribution:** "Data © OpenStreetMap contributors, ODbL 1.0. http://osm.org/copyright"
- **Requirements:** Attribution and share-alike for derived data

### NRSC/ISRO Flood Maps
- **License:** Government data (likely public domain or government license)
- **Attribution:** "NRSC (2024) - Flood Inundated areas in Part of Andhra Pradesh State (as on 11.09.2024), Map no: 2024/FL/AP/21c/11092024, NRSC/ISRO, Hyderabad. E-mail: flood@nrsc.gov.in"
- **Disclaimer:** "All geographic information has limitations due to scale, resolution, date and interpretation of the original source materials. No ground verification is done."

---

## Unknowns and Limitations

### Unknowns
1. **Actual OSM Feature Counts:** Road count, building count, parking feature count not verified due to Overpass API restrictions.
2. **Parking Data Availability:** Unknown whether OSM has mapped parking amenities or parking-tagged areas in Ajit Singh Nagar.
3. **Neighbourhood-Level Flood Overlap:** Whether Ajit Singh Nagar is specifically within the NRSC flood inundation areas cannot be determined without georeferencing the PDF maps.
4. **"Singh Nagar" Reference:** Whether APSDMA report's mention of "Singh Nagar" refers to Ajit Singh Nagar is not definitively confirmed.

### Limitations
1. **PDF Format:** NRSC flood maps are PDF format, not downloadable geospatial layers. Georeferencing and digitization would be required.
2. **API Restrictions:** Overpass API could not be queried via available tools due to HTTP header requirements.
3. **No Ground Truth:** No ground-verified flood inundation data available for Ajit Singh Nagar.
4. **Temporal Resolution:** Flood maps are snapshots (6 Sep, 11 Sep 2024), not continuous time-series data.
5. **Spatial Resolution:** NRSC map resolution not explicitly documented.

---

## Recommended Next Step

**Immediate Next Step:** Boundary Finalization and Data Download

**Proposed Actions:**
1. **Finalize Boundary:** Confirm use of Ajit Singh Nagar bounding box (16.5294512°N to 16.5494512°N, 80.6304977°E to 80.6504977°E) or select alternative (Gollapudi).

2. **Download OSM Data:** Download Vijayawada OSM extract from Geofabrik and filter to the selected boundary.

3. **Verify OSM Features:** Manually inspect downloaded OSM data to verify road count, building count, and parking feature availability.

4. **Georeference Flood Maps (if feasible):** Attempt to georeference NRSC PDF maps to determine flood overlap with the selected study area.

5. **Proceed to Module 2.2.3B:** If boundary is confirmed and OSM data is satisfactory, proceed to OSM data ingestion and processing.

**Blocking Items:**
- User approval to proceed with Ajit Singh Nagar boundary
- User approval to download OSM data from Geofabrik
- Decision on whether to attempt georeferencing of NRSC PDF maps

---

**Audit Status:** COMPLETE - READ-ONLY audit performed. No datasets downloaded. No files created or modified.

**Audit Version:** 1.0
**Last Updated:** 2026-10-16

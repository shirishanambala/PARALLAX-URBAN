# Historical Flood Evidence Investigation (PARALLAX-URBAN, Part 8)

Study area: Ajit Singh Nagar, Vijayawada (single area). Event: the September 2024 Budameru floods.
Machine-readable register: `data/processed/flood/evidence/flood_evidence_register.json`
(served read-only to the Flood Manager at `GET /api/flood/evidence` and shown in the Flood dashboard).

## What was checked

The existing rainfall datasets, the project's September 2024 event records, the NRSC/ISRO and APSAC satellite flood
map catalogue, the Budameru and Krishna river-record options, the existing APSDMA GIS layers, and the project's
earlier flood audit documents (`docs/FLOOD_*.md`). Nothing outside the project could be downloaded from the build
environment (no internet access), so every external source below is **catalogued, not downloaded**.

## What is integrated now

| Source | Status | What it can and cannot show |
|---|---|---|
| Daily rainfall series (ERA5/ERA5-Land via Open-Meteo), extended as a **new file** | Integrated | Rainfall context. Series maximum 175.2 mm on 2024-08-31, within 2 mm of the documented 177.2 mm daily peak at Prakasam Barrage the same day. Gap 2025-01-01 to 2025-11-15 kept as missing |
| APSDMA hazard layers (processed) | Integrated | Verified geometry: only the documented Budameru breach point lies inside the study-area box. Krishna and reservoir polygons do **not** overlap it (nearest edge about 1.25 km). They cannot say which streets flooded |
| Event record (events.json) | Integrated | Occurrence evidence: window, NH-65 closure of about 30 hours. Not street-level |

## What is catalogued but not integrated

| Source | Date it depicts | Note |
|---|---|---|
| NRSC NDEM Pleiades map 2024/FL/AP/21c/11092024 | as on 11 Sep 2024 | City-level extent; not the peak |
| APSAC mirror of the same map | as on 11 Sep 2024 | Same map number; not independent confirmation |
| APSAC TerraSAR-X map 2024/FL/AP/15/06092024 | as on 6 Sep 2024 | The map states urban inundation analysis is not part of it |
| Sentinel-1A map 2024/FL/AP/08/01092024 | as on 1 Sep 2024 | Closest to the rainfall peak; download URL not recorded in the project |
| NRSC Budameru modelling report; Zenodo HEC-RAS study | modelled | Secondary, narrative. Quoted modelled depths (14.67 ft; max 3.6 m) are inconsistent and unverified, so **no depth is displayed anywhere** |
| CWC / APSDMA river levels | n/a | Manual web portals; no verified Budameru gauge or downloadable history |

## Evidence classes (kept strictly separate)

1. **Event occurrence** (it happened, when, documented rainfall and closure): available.
2. **Regional inundation extent** (satellite maps): catalogued only.
3. **Modelled estimates** (secondary reports): catalogued only, never presented as measurements.
4. **Street-level flood observations** (depth, duration, affected buildings, street inundation): **not available** and not shown.

## Date discipline

Event dates, observation ("as on") dates and publication dates are different things. The satellite maps depict
1, 6 and 11 September 2024. The Zenodo record's publication date was not verified; a record published in 2025
still describes the 2024 flood, and nothing here treats it as evidence of a 2025 flood.

## Georeferencing: not performed, and why

No map file exists locally and none could be downloaded here. PDF projection metadata alone (UTM 43N, flagged in the
project notes as possibly wrong for 80.64 E) is not sufficient. Procedure once the files are downloaded:

1. `python scripts/fetch_flood_evidence.py` (from `backend/`, needs internet). Files go to `data/raw/flood/evidence/`
   with SHA-256 checksums in `download_log.json`. Nothing is overwritten.
2. In QGIS, add the PDF page as a raster and georeference it with at least 6 well-spread control points taken from
   features visible on the map and located on OSM (road junctions, bridges, the river), transformation Thin Plate
   Spline or Polynomial 2, target CRS EPSG:4326. Record the residual error for each point.
3. Check that the study-area box (lon 80.6305 to 80.6505, lat 16.5295 to 16.5495) is actually covered and not
   masked (the SAR map excludes dense urban areas).
4. Save the georeferenced raster and any digitised inundation polygons as **new** files under
   `data/processed/flood/evidence/`, with a metadata file stating the map ID, "as on" date, control points,
   residual error and limitations. Never replace the original PDF.
5. Add the result to the register (status `georeferenced`) so it appears in the dashboard.

Even after georeferencing, a city-scale satellite map does not give street-level depth or duration.

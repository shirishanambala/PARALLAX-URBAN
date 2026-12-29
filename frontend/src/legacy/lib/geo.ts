import type { Feature, FeatureCollection, GeoJsonProperties } from 'geojson'

/** Parse GDAL/OGR `other_tags` hstore strings: "a"=>"b","c"=>"d" */
export function parseOtherTags(raw: unknown): Record<string, string> {
  const out: Record<string, string> = {}
  if (typeof raw !== 'string') return out
  const re = /"((?:[^"\\]|\\.)*)"=>"((?:[^"\\]|\\.)*)"/g
  let m: RegExpExecArray | null
  while ((m = re.exec(raw))) out[m[1]] = m[2].replace(/\\"/g, '"')
  return out
}

export function props(f: Feature): NonNullable<GeoJsonProperties> {
  return (f.properties ?? {}) as NonNullable<GeoJsonProperties>
}

/** Read a tag from a top-level property or from OGR's other_tags. */
export const tag = (f: Feature, key: string): string | undefined => {
  const v = props(f)[key]
  if (v !== null && v !== undefined && v !== '') return String(v)
  return parseOtherTags(props(f).other_tags)[key]
}

const has = (f: Feature, key: string) => tag(f, key) !== undefined

function subset(fc: FeatureCollection, pred: (f: Feature) => boolean): FeatureCollection {
  return { type: 'FeatureCollection', features: fc.features.filter(pred) }
}

const EMPTY: FeatureCollection = { type: 'FeatureCollection', features: [] }

export interface SplitLines {
  roads: FeatureCollection
  railways: FeatureCollection
  waterways: FeatureCollection
}

/** The "lines" file mixes roads, railways and waterways. Split by tag; never invent features. */
export function splitLines(fc: FeatureCollection | null): SplitLines {
  if (!fc) return { roads: EMPTY, railways: EMPTY, waterways: EMPTY }
  const roads = subset(fc, (f) => has(f, 'highway'))
  // If no feature carries a highway tag the file uses another schema: show everything as roads.
  if (!roads.features.length) return { roads: fc, railways: EMPTY, waterways: EMPTY }
  return {
    roads,
    railways: subset(fc, (f) => has(f, 'railway')),
    waterways: subset(fc, (f) => has(f, 'waterway')),
  }
}

export interface SplitPolygons {
  buildings: FeatureCollection
  areas: FeatureCollection
}

export function splitPolygons(fc: FeatureCollection | null): SplitPolygons {
  if (!fc) return { buildings: EMPTY, areas: EMPTY }
  const b = subset(fc, (f) => has(f, 'building'))
  if (!b.features.length) return { buildings: fc, areas: EMPTY }
  return { buildings: b, areas: subset(fc, (f) => !has(f, 'building')) }
}

export function featureTitle(f: Feature, fallback: string): string {
  return tag(f, 'name') ?? tag(f, 'amenity') ?? tag(f, 'highway') ?? tag(f, 'building') ?? fallback
}

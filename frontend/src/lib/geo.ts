import type { OsmCollection } from '../api/types'

export interface RoadGroup { id: string; label: string; classes: string[]; color: string; weight: number }

/** Road classes present in the OSM data, grouped for display. */
export const ROAD_GROUPS: RoadGroup[] = [
  { id: 'primary', label: 'Primary roads', classes: ['motorway', 'trunk', 'primary'], color: '#0B1530', weight: 4 },
  { id: 'secondary', label: 'Secondary and tertiary roads', classes: ['secondary', 'tertiary'], color: '#3C73BE', weight: 3 },
  { id: 'local', label: 'Residential and local roads', classes: ['residential', 'unclassified', 'living_street'], color: '#8E9BB8', weight: 1.6 },
  { id: 'service', label: 'Service roads and tracks', classes: ['service', 'track', 'path', 'footway'], color: '#B8C2D9', weight: 1.4 },
]

export function filterByHighway(data: OsmCollection, classes: string[]): OsmCollection {
  return {
    type: 'FeatureCollection',
    features: data.features.filter((f) => {
      const hw = f.properties?.highway
      return typeof hw === 'string' && classes.includes(hw) && f.geometry.type === 'LineString'
    }),
  }
}

export function onlyGeometry(data: OsmCollection, types: string[]): OsmCollection {
  return { type: 'FeatureCollection', features: data.features.filter((f) => types.includes(f.geometry.type)) }
}

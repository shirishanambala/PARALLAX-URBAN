import { useEffect, useMemo } from 'react'
import { CircleMarker, GeoJSON, MapContainer, TileLayer, Tooltip, useMap } from 'react-leaflet'
import L from 'leaflet'
import type { Feature, FeatureCollection } from 'geojson'
import 'leaflet/dist/leaflet.css'
import { STUDY_AREA } from '../config'
import { featureTitle, splitLines, splitPolygons, tag } from '../lib/geo'
import type { OsmState } from '../hooks/useOsmData'
import type { UrbanEvent } from '../types/api'

export type MapLayerKey =
  | 'roads'
  | 'railways'
  | 'waterways'
  | 'buildings'
  | 'areas'
  | 'points'
  | 'events'

export interface Selection {
  layer: MapLayerKey
  feature?: Feature
  event?: UrbanEvent
}

export const LAYER_META: Record<MapLayerKey, { label: string; color: string; kind: 'line' | 'fill' | 'point' }> = {
  roads: { label: 'Road network', color: '#475569', kind: 'line' },
  railways: { label: 'Railways', color: '#7c3aed', kind: 'line' },
  waterways: { label: 'Waterways & canals', color: '#0284c7', kind: 'line' },
  buildings: { label: 'Building footprints', color: '#d97706', kind: 'fill' },
  areas: { label: 'Land use & other areas', color: '#16a34a', kind: 'fill' },
  points: { label: 'Points of interest', color: '#0f766e', kind: 'point' },
  events: { label: 'Documented events', color: '#dc2626', kind: 'point' },
}

const ROAD_WEIGHT: Record<string, number> = {
  motorway: 5, trunk: 5, primary: 4.5, secondary: 3.5, tertiary: 3, residential: 2, service: 1.2, footway: 1, path: 1,
}

// One shared canvas renderer keeps thousands of building polygons responsive.
const canvas = L.canvas({ padding: 0.5 })

function FitToData({ data }: { data: FeatureCollection | null }) {
  const map = useMap()
  useEffect(() => {
    if (!data || !data.features.length) return
    try {
      const b = L.geoJSON(data).getBounds()
      if (b.isValid()) map.fitBounds(b, { padding: [24, 24] })
    } catch {
      /* malformed geometry: keep default view */
    }
  }, [data, map])
  return null
}

function Resize({ trigger }: { trigger?: string }) {
  const map = useMap()
  useEffect(() => {
    const t = setTimeout(() => map.invalidateSize(), 150)
    return () => clearTimeout(t)
  }, [map, trigger])
  return null
}

interface Props {
  osm: OsmState
  events: UrbanEvent[]
  visible: Record<MapLayerKey, boolean>
  onSelect?: (s: Selection) => void
  height?: string
}

export function MapView({ osm, events, visible, onSelect, height = '100%' }: Props) {
  const lines = useMemo(() => splitLines(osm.roads.data), [osm.roads.data])
  const polys = useMemo(() => splitPolygons(osm.buildings.data), [osm.buildings.data])
  const fitTarget = osm.roads.data ?? osm.buildings.data ?? osm.points.data

  const mappableEvents = events.filter(
    (e) => Number.isFinite(e.location?.latitude) && Number.isFinite(e.location?.longitude),
  )

  const bind = (layer: MapLayerKey) => (feature: Feature, l: L.Layer) => {
    l.on('click', () => onSelect?.({ layer, feature }))
    const name = tag(feature, 'name')
    if (name) l.bindTooltip(name, { sticky: true })
  }

  const lineStyle = (layer: 'roads' | 'railways' | 'waterways') => (f?: Feature) => {
    const hw = f ? tag(f, 'highway') : undefined
    return {
      color: LAYER_META[layer].color,
      weight: layer === 'roads' ? (hw ? ROAD_WEIGHT[hw] ?? 2 : 2) : 2.5,
      opacity: 0.9,
      dashArray: layer === 'railways' ? '6 4' : undefined,
      renderer: canvas,
    }
  }

  const fillStyle = (layer: 'buildings' | 'areas') => ({
    color: LAYER_META[layer].color,
    fillColor: LAYER_META[layer].color,
    weight: layer === 'buildings' ? 0.8 : 1,
    fillOpacity: layer === 'buildings' ? 0.45 : 0.18,
    renderer: canvas,
  })

  const geo = (key: string, layer: MapLayerKey, data: FeatureCollection, style: L.PathOptions | ((f?: Feature) => L.PathOptions)) =>
    visible[layer] && data.features.length > 0 ? (
      <GeoJSON key={`${key}-${data.features.length}`} data={data} style={style} onEachFeature={bind(layer)} />
    ) : null

  return (
    <MapContainer
      center={STUDY_AREA.center}
      zoom={14}
      preferCanvas
      style={{ height, width: '100%' }}
      scrollWheelZoom
    >
      <TileLayer
        attribution='&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a> contributors'
        url="https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png"
      />
      <FitToData data={fitTarget} />
      <Resize trigger={height} />

      {geo('areas', 'areas', polys.areas, fillStyle('areas'))}
      {geo('buildings', 'buildings', polys.buildings, fillStyle('buildings'))}
      {geo('waterways', 'waterways', lines.waterways, lineStyle('waterways'))}
      {geo('railways', 'railways', lines.railways, lineStyle('railways'))}
      {geo('roads', 'roads', lines.roads, lineStyle('roads'))}

      {visible.points && osm.points.data && osm.points.data.features.length > 0 && (
        <GeoJSON
          key={`points-${osm.points.data.features.length}`}
          data={osm.points.data}
          pointToLayer={(_f, latlng) =>
            L.circleMarker(latlng, {
              radius: 4.5,
              color: '#ffffff',
              weight: 1,
              fillColor: LAYER_META.points.color,
              fillOpacity: 0.95,
              renderer: canvas,
            })
          }
          onEachFeature={(f, l) => {
            l.on('click', () => onSelect?.({ layer: 'points', feature: f }))
            l.bindTooltip(featureTitle(f, 'Point of interest'), { sticky: true })
          }}
        />
      )}

      {visible.events &&
        mappableEvents.map((e) => (
          <CircleMarker
            key={e.id}
            center={[e.location.latitude, e.location.longitude]}
            radius={8}
            pathOptions={{ color: '#ffffff', weight: 2, fillColor: LAYER_META.events.color, fillOpacity: 0.95 }}
            eventHandlers={{ click: () => onSelect?.({ layer: 'events', event: e }) }}
          >
            <Tooltip>{e.name}</Tooltip>
          </CircleMarker>
        ))}
    </MapContainer>
  )
}

import { useEffect, useMemo } from 'react'
import type { ReactNode } from 'react'
import { CircleMarker, GeoJSON, MapContainer, Polygon, Rectangle, TileLayer, Tooltip, useMap, useMapEvents } from 'react-leaflet'
import L from 'leaflet'
import type { Feature, FeatureCollection } from 'geojson'
import { CONTEXT_MARGIN_KM, STUDY_AREA, TILE_ATTRIBUTION, TILE_URL } from '../../config/app'
import type { EvidenceType } from '../../api/types'
import { EvidenceBadge } from '../ui/kit'

export interface MapLayer {
  id: string
  label: string
  evidence: EvidenceType
  color: string
  kind: 'line' | 'polygon' | 'point'
  data?: FeatureCollection | { type: 'FeatureCollection'; features: unknown[] }
  visible: boolean
  weight?: number
  radius?: number
  dash?: string
  fillOpacity?: number
  note?: string
  status?: 'loading' | 'error'
  statusText?: string
}

export interface MapMarker {
  id: string
  lat: number
  lng: number
  label: string
  color?: string
  ring?: boolean
  radius?: number
}

const b = STUDY_AREA.bbox
const KM_LAT = 1 / 110.574
const KM_LON = 1 / (111.32 * Math.cos((STUDY_AREA.center[0] * Math.PI) / 180))
const margin = { lat: CONTEXT_MARGIN_KM * KM_LAT, lon: CONTEXT_MARGIN_KM * KM_LON }
const studyBounds: L.LatLngBoundsExpression = [[b.minLat, b.minLon], [b.maxLat, b.maxLon]]
const lockBounds: L.LatLngBoundsExpression = [[b.minLat - margin.lat, b.minLon - margin.lon], [b.maxLat + margin.lat, b.maxLon + margin.lon]]
const outer: [number, number][] = [
  [b.minLat - margin.lat - 1, b.minLon - margin.lon - 1], [b.minLat - margin.lat - 1, b.maxLon + margin.lon + 1],
  [b.maxLat + margin.lat + 1, b.maxLon + margin.lon + 1], [b.maxLat + margin.lat + 1, b.minLon - margin.lon - 1],
]
const hole: [number, number][] = [[b.minLat, b.minLon], [b.minLat, b.maxLon], [b.maxLat, b.maxLon], [b.maxLat, b.minLon]]

function Resize() {
  const map = useMap()
  useEffect(() => {
    const t = window.setTimeout(() => map.invalidateSize(), 120)
    return () => window.clearTimeout(t)
  }, [map])
  return null
}

function PickHandler({ onPick }: { onPick: (lat: number, lng: number) => void }) {
  useMapEvents({ click: (e) => onPick(e.latlng.lat, e.latlng.lng) })
  return null
}

function titleOf(f: Feature): string {
  const p = (f.properties ?? {}) as Record<string, unknown>
  const text = p.label ?? p.name ?? p.highway ?? p.snippet ?? p.layer
  return typeof text === 'string' && text ? text : 'Feature'
}

interface Props {
  layers: MapLayer[]
  onToggle?: (id: string) => void
  markers?: MapMarker[]
  height?: number
  caption?: ReactNode
  hideLayerPanel?: boolean
  label: string
  /** When set, clicking the map reports a coordinate (used to place a hypothetical event). */
  onPick?: (lat: number, lng: number) => void
}

/** Leaflet map locked to the study area (plus a labelled context margin). Layers carry their evidence type. */
export function MapCanvas({ layers, onToggle, markers = [], height = 420, caption, hideLayerPanel, label, onPick }: Props) {
  const shown = useMemo(() => layers.filter((l) => l.visible && l.data), [layers])
  return (
    <div className="mapbox" role="region" aria-label={label} style={{ position: 'relative' }}>
      <MapContainer bounds={studyBounds} maxBounds={CONTEXT_MARGIN_KM > 0 ? lockBounds : studyBounds} maxBoundsViscosity={1} minZoom={13} maxZoom={19} preferCanvas style={{ height, width: '100%' }}>
        <Resize />
        {onPick && <PickHandler onPick={onPick} />}
        <TileLayer url={TILE_URL} attribution={TILE_ATTRIBUTION} />
        {CONTEXT_MARGIN_KM > 0 && <Polygon positions={[outer, hole]} pathOptions={{ stroke: false, fillColor: '#0B1530', fillOpacity: 0.16 }} interactive={false} />}
        <Rectangle bounds={studyBounds} pathOptions={{ color: '#3C73BE', weight: 2, dashArray: '7 6', fill: false }} interactive={false} />
        {shown.map((layer) => (
          <GeoJSON
            key={`${layer.id}-${layer.data?.features.length}`}
            data={layer.data as FeatureCollection}
            style={() => ({ color: layer.color, weight: layer.weight ?? (layer.kind === 'line' ? 2 : 1.5), dashArray: layer.dash, fillColor: layer.color, fillOpacity: layer.kind === 'polygon' ? layer.fillOpacity ?? 0.25 : 0, opacity: 0.95 })}
            pointToLayer={(_f, latlng) => L.circleMarker(latlng, { radius: layer.radius ?? 6, color: '#0B1530', weight: 2, fillColor: layer.color, fillOpacity: 1 })}
            onEachFeature={(f, lyr) => lyr.bindTooltip(titleOf(f), { sticky: true })}
          />
        ))}
        {markers.map((m) => (
          <CircleMarker key={m.id} center={[m.lat, m.lng]} radius={m.radius ?? 8} pathOptions={{ color: m.ring ? '#F08AB8' : '#0B1530', weight: m.ring ? 4 : 2, fillColor: m.color ?? '#0B1530', fillOpacity: 1 }}>
            <Tooltip>{m.label}</Tooltip>
          </CircleMarker>
        ))}
      </MapContainer>
      {!hideLayerPanel && layers.length > 0 && (
        <div className="map-layers">
          <strong>Layers</strong>
          {layers.map((l) => (
            <label key={l.id}>
              <input type="checkbox" checked={l.visible} onChange={() => onToggle?.(l.id)} disabled={!onToggle} />
              <span className="swatch" style={{ background: l.color }} aria-hidden="true" />
              <span>
                {l.label} <EvidenceBadge type={l.evidence} />
                {l.visible && l.status === 'loading' && <span className="muted"> loading…</span>}
                {l.visible && l.status === 'error' && <span style={{ color: 'var(--sev-critical)' }}> {l.statusText ?? 'failed to load'}</span>}
                {l.note && <span className="small muted" style={{ display: 'block' }}>{l.note}</span>}
              </span>
            </label>
          ))}
        </div>
      )}
      <div className="map-caption">
        {caption ?? 'Dashed outline: the study area. Shaded margin: context only, not analysed.'}
      </div>
    </div>
  )
}

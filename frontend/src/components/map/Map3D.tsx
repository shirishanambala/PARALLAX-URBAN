import { useEffect, useRef, useState } from 'react'
import { api } from '../../api/endpoints'
import { STUDY_AREA, TILE_ATTRIBUTION, TILE_URL } from '../../config/app'
import { useQuery } from '../../data/query'

/* eslint-disable @typescript-eslint/no-explicit-any -- MapLibre is loaded from a CDN at runtime */
const CDN = 'https://cdn.jsdelivr.net/npm/maplibre-gl@4.7.1/dist/maplibre-gl'
let loading: Promise<any> | null = null
function loadMapLibre(): Promise<any> {
  loading ??= new Promise((resolve, reject) => {
    const css = document.createElement('link'); css.rel = 'stylesheet'; css.href = `${CDN}.css`
    const js = document.createElement('script'); js.src = `${CDN}.js`
    js.onload = () => resolve((window as any).maplibregl)
    js.onerror = () => { loading = null; js.remove(); reject(new Error('MapLibre could not be downloaded')) }
    document.head.append(css, js)
  })
  return loading
}

const b = STUDY_AREA.bbox
const CENTER: [number, number] = [STUDY_AREA.center[1], STUDY_AREA.center[0]]
const HOME = { center: CENTER, zoom: 15, pitch: 58, bearing: -20 }
const ring = [[b.minLon, b.minLat], [b.maxLon, b.minLat], [b.maxLon, b.maxLat], [b.minLon, b.maxLat], [b.minLon, b.minLat]]
const fc = (features: any[]) => ({ type: 'FeatureCollection', features })
const pt = (lon: number, lat: number, info: string, w = 1) => ({ type: 'Feature', properties: { info, w }, geometry: { type: 'Point', coordinates: [lon, lat] } })

const HEAT = {
  rain: { label: 'Rainfall', colour: '#2F6FE0', note: 'One current value for the whole pilot area. It does not show variation between streets, and it is not observed flooding.' },
  flood: { label: 'Flood evidence', colour: '#E4572E', note: 'Documented 2024 breach point only. Not a flood extent or a vulnerability model.' },
  traffic: { label: 'Road density', colour: '#F39A48', note: 'DERIVED from road class. No traffic counts or speeds: this is not congestion.' },
  parking: { label: 'Mapped parking', colour: '#8A4FD0', note: 'OpenStreetMap parking locations. Not capacity, occupancy or demand.' },
  events: { label: 'Events', colour: '#D9408A', note: 'Documented event locations. Heat shows closeness, not measured impact.' },
} as const
type HeatId = keyof typeof HEAT
const WEIGHT: Record<string, number> = { primary: 1, secondary: 0.75, tertiary: 0.55, residential: 0.2, service: 0.1 }

export function Map3D({ manager, height }: { manager: string; height: number }) {
  const box = useRef<HTMLDivElement>(null)
  const map = useRef<any>(null)
  const [ready, setReady] = useState(false)
  const [error, setError] = useState('')
  const [three, setThree] = useState(true)
  const [show, setShow] = useState<Record<string, boolean>>(() => ({
    buildings: true, roads: true, terrain: false,
    rain: manager === 'weather', flood: manager === 'flood', traffic: manager === 'traffic', parking: manager === 'parking', events: false,
  }))
  const [opacity, setOpacity] = useState(0.7)

  const roads = useQuery('osm:roads', (s) => api.osm.layer('roads', s), { staleMs: 3_600_000 })
  const buildings = useQuery('osm:buildings', (s) => api.osm.layer('buildings', s), { staleMs: 3_600_000 })
  const points = useQuery('osm:points', (s) => api.osm.layer('points', s), { staleMs: 3_600_000 })
  const events = useQuery('events', (s) => api.events.list(s), { staleMs: 300_000 })
  const breach = useQuery('flood:layer:breach', (s) => api.flood.localLayer('budameru_breaches_2024', s), { staleMs: 3_600_000, enabled: show.flood })
  const weather = useQuery('weather:current:map', (s) => api.weather.current(s), { staleMs: 600_000, enabled: show.rain })
  const rain = (weather.data?.data?.current as any)?.precipitation as number | undefined

  const centroid = (f: any): [number, number] => {
    const flat: number[] = (f.geometry.coordinates as any[]).flat(Infinity)
    let x = 0, y = 0
    for (let i = 0; i < flat.length; i += 2) { x += flat[i]; y += flat[i + 1] }
    return [x / (flat.length / 2), y / (flat.length / 2)]
  }
  const isParking = (f: any) => f.properties?.amenity === 'parking' || String(f.properties?.other_tags ?? '').includes('"amenity"=>"parking"')
  const heatData: Record<Exclude<HeatId, 'rain'>, any[]> = {
    flood: ((breach.data?.features ?? []) as any[]).map((f) => pt(...centroid(f), 'Documented 2024 Budameru breach point')),
    traffic: ((roads.data?.features ?? []) as any[]).filter((f) => WEIGHT[f.properties?.highway]).map((f) => pt(...centroid(f), `${f.properties.name ?? 'Unnamed road'} (${f.properties.highway})`, WEIGHT[f.properties.highway])),
    parking: [...((points.data?.features ?? []) as any[]), ...((buildings.data?.features ?? []) as any[])].filter(isParking).map((f) => pt(...centroid(f), `${f.properties.name ?? 'Parking'} (mapped location; occupancy unavailable)`)),
    events: (events.data?.events ?? []).filter((e) => e.location).map((e) => pt(e.location.longitude, e.location.latitude, `${e.name} (${e.event_status})`)),
  }

  useEffect(() => {
    let dead = false
    loadMapLibre().then((gl) => {
      if (dead || !box.current) return
      const m = new gl.Map({
        container: box.current, ...HOME, maxPitch: 75,
        style: { version: 8, sources: {
          base: { type: 'raster', tiles: [TILE_URL], tileSize: 256, maxzoom: 19, attribution: TILE_ATTRIBUTION },
          dem: { type: 'raster-dem', tiles: ['https://s3.amazonaws.com/elevation-tiles-prod/terrarium/{z}/{x}/{y}.png'], encoding: 'terrarium', tileSize: 256, maxzoom: 14, attribution: 'Elevation: Terrain Tiles (AWS Open Data)' },
        }, layers: [{ id: 'base', type: 'raster', source: 'base', paint: { 'raster-saturation': -0.35 } }] },
      })
      map.current = m
      m.addControl(new gl.NavigationControl({ visualizePitch: true }))
      m.addControl(new gl.FullscreenControl())
      m.on('load', () => {
        const src = (id: string, data: any) => m.addSource(id, { type: 'geojson', data })
        src('area', { type: 'Feature', properties: {}, geometry: { type: 'Polygon', coordinates: [ring] } })
        src('roads', fc([])); src('buildings', fc([]))
        m.addLayer({ id: 'rain', type: 'fill', source: 'area', paint: { 'fill-color': HEAT.rain.colour, 'fill-opacity': 0 } })
        m.addLayer({ id: 'pilot', type: 'line', source: 'area', paint: { 'line-color': '#D9408A', 'line-width': 3, 'line-dasharray': [3, 2] } })
        m.addLayer({ id: 'roads', type: 'line', source: 'roads', paint: {
          'line-color': ['match', ['get', 'highway'], 'primary', '#F39A48', 'secondary', '#F08AB8', 'tertiary', '#4B8FE8', 'residential', '#75CFF5', '#9AA6BF'],
          'line-width': ['match', ['get', 'highway'], 'primary', 6, 'secondary', 4.5, 'tertiary', 3.5, 'residential', 2, 1.2] } })
        for (const id of ['flood', 'traffic', 'parking', 'events'] as const) {
          src(id, fc([]))
          m.addLayer({ id, type: 'heatmap', source: id, paint: { 'heatmap-weight': ['get', 'w'], 'heatmap-radius': 38,
            'heatmap-color': ['interpolate', ['linear'], ['heatmap-density'], 0, 'rgba(255,255,255,0)', 0.3, '#FFE7A8', 1, HEAT[id].colour] } })
          m.addLayer({ id: `${id}-dot`, type: 'circle', source: id, minzoom: 14, paint: { 'circle-radius': id === 'traffic' ? 3 : 7, 'circle-color': HEAT[id].colour, 'circle-stroke-color': '#fff', 'circle-stroke-width': 1.5 } })
        }
        m.addLayer({ id: 'buildings', type: 'fill-extrusion', source: 'buildings', minzoom: 13, paint: {
          'fill-extrusion-color': ['case', ['get', 'est'], '#D6DEEC', '#4B8FE8'], 'fill-extrusion-height': ['get', 'h'], 'fill-extrusion-opacity': 0.85 } })
        m.on('click', (e: any) => {
          const hit = m.queryRenderedFeatures(e.point).find((f: any) => f.source !== 'base' && f.source !== 'area')
          if (!hit) return
          const p = hit.properties
          const text = p.info ?? (hit.source === 'buildings' ? `${p.name ?? 'Building'}: ${p.h} m (${p.est === true ? 'default height, not measured' : 'from OSM tags'})` : `${p.name ?? 'Unnamed road'} (${p.highway ?? 'road'})`)
          new gl.Popup().setLngLat(e.lngLat).setText(text).addTo(m)
        })
        setReady(true)
      })
    }).catch((e: Error) => setError(e.message))
    return () => { dead = true; map.current?.remove(); map.current = null }
  }, [])

  useEffect(() => {
    if (!ready) return
    const tall = (f: any) => {
      const p = f.properties ?? {}
      const h = parseFloat(p.height), levels = parseFloat(p['building:levels'])
      const real = h || levels * 3
      return { ...f, properties: { ...p, h: real || 6, est: !real } }
    }
    map.current.getSource('buildings').setData(fc(((buildings.data?.features ?? []) as any[]).filter((f) => f.properties?.building).map(tall)))
    map.current.getSource('roads').setData(fc(((roads.data?.features ?? []) as any[]).filter((f) => f.properties?.highway)))
  }, [ready, roads.data, buildings.data])

  useEffect(() => {
    if (!ready) return
    for (const id of ['flood', 'traffic', 'parking', 'events'] as const) map.current.getSource(id).setData(fc(heatData[id]))
  }, [ready, roads.data, buildings.data, points.data, events.data, breach.data])

  useEffect(() => {
    const m = map.current
    if (!ready || !m) return
    const vis = (id: string, on: boolean) => m.setLayoutProperty(id, 'visibility', on ? 'visible' : 'none')
    vis('roads', show.roads); vis('buildings', show.buildings && three); vis('rain', show.rain)
    for (const id of ['flood', 'traffic', 'parking', 'events']) { vis(id, show[id]); vis(`${id}-dot`, show[id]); m.setPaintProperty(id, 'heatmap-opacity', opacity) }
    m.setPaintProperty('rain', 'fill-opacity', rain === undefined ? 0 : opacity * Math.min(0.12 + rain / 20, 0.8))
    m.setTerrain(show.terrain && three ? { source: 'dem', exaggeration: 1.5 } : null)
  }, [ready, show, three, opacity, rain])

  const view = (on: boolean) => { setThree(on); map.current?.easeTo(on ? { pitch: HOME.pitch, bearing: HOME.bearing } : { pitch: 0, bearing: 0 }) }
  const box2 = (id: string, label: string, colour?: string) => (
    <label key={id} style={{ display: 'inline-flex', gap: 6, alignItems: 'center' }}>
      <input type="checkbox" checked={show[id]} onChange={() => setShow((s) => ({ ...s, [id]: !s[id] }))} />
      {colour && <span className="swatch" style={{ background: colour }} />}{label}
    </label>
  )
  const active = (Object.keys(HEAT) as HeatId[]).filter((id) => show[id])
  const count = (id: HeatId) => id === 'rain'
    ? (rain === undefined ? 'current rainfall unavailable' : `${rain} mm now`)
    : heatData[id].length ? `${heatData[id].length} points` : 'no data available'

  if (error) return <p role="alert">{error}. Check the internet connection, or use the 2D map.</p>
  return (
    <div>
      <div style={{ display: 'flex', flexWrap: 'wrap', gap: 12, marginBottom: 8, alignItems: 'center' }}>
        <button type="button" className="chip" aria-pressed={three} onClick={() => view(true)}>3D</button>
        <button type="button" className="chip" aria-pressed={!three} onClick={() => view(false)}>Flat</button>
        <button type="button" className="chip" onClick={() => { setThree(true); map.current?.easeTo(HOME) }}>Reset view</button>
        {box2('buildings', 'Buildings')}{box2('roads', 'Roads')}{box2('terrain', 'Terrain')}
        {(Object.keys(HEAT) as HeatId[]).map((id) => box2(id, HEAT[id].label, HEAT[id].colour))}
        <label>Heat opacity <input type="range" min="0.1" max="1" step="0.1" value={opacity} onChange={(e) => setOpacity(+e.target.value)} /></label>
      </div>
      <div ref={box} role="region" aria-label="3D map of the Ajit Singh Nagar pilot area" style={{ height: height + 80, borderRadius: 14 }} />
      <ul className="small" style={{ margin: '8px 0 0', paddingLeft: 18 }}>
        {active.map((id) => <li key={id}><strong>{HEAT[id].label}</strong> ({count(id)}): {HEAT[id].note}</li>)}
        <li>Dashed pink box: Ajit Singh Nagar pilot bounding box (not an official boundary). Blue buildings have OSM height tags; grey ones use a 6 m default.</li>
        {show.terrain && <li>Terrain is coarse global elevation, exaggerated 1.5×. It is not a local survey.</li>}
        {(roads.status === 'error' || buildings.status === 'error') && <li>Roads or buildings failed to load from the backend.</li>}
      </ul>
    </div>
  )
}

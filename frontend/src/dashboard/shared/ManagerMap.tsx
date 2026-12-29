import { useMemo, useState } from 'react'
import { api } from '../../api/endpoints'
import { Map3D } from '../../components/map/Map3D'
import { MapCanvas } from '../../components/map/MapCanvas'
import type { MapLayer, MapMarker } from '../../components/map/MapCanvas'
import { useQuery } from '../../data/query'
import { ROAD_GROUPS, filterByHighway } from '../../lib/geo'
import type { ManagerSlug } from '../../config/managers'

const HOUR = 3_600_000

type LayerState = { status: string; data?: unknown; error?: Error }
const loadState = (q: LayerState): Pick<MapLayer, 'status' | 'statusText'> =>
  q.data !== undefined ? {} : q.status === 'error' ? { status: 'error', statusText: q.error?.message } : { status: 'loading' }

/** The study-area map for a manager. Layers load only when switched on and carry their evidence type. */
export function ManagerMap({ manager, height = 440 }: { manager: ManagerSlug; height?: number }) {
  const isFlood = manager === 'flood'
  const isTraffic = manager === 'traffic'
  const wantsRoads = isFlood || isTraffic
  const [on, setOn] = useState<Record<string, boolean>>(() => ({
    'roads-primary': isTraffic, 'roads-secondary': isTraffic, 'roads-local': isTraffic, 'roads-service': isTraffic, 'roads-all': false,
    buildings: false, breach: isFlood, krishna: isFlood, reservoir: isFlood, events: true,
  }))
  const [mode, setMode] = useState<'3d' | '2d'>('3d')
  const toggle = (id: string) => setOn((s) => ({ ...s, [id]: !s[id] }))

  const anyRoad = ROAD_GROUPS.some((g) => on[`roads-${g.id}`]) || on['roads-all']
  const roads = useQuery('osm:roads', (s) => api.osm.layer('roads', s), { staleMs: HOUR, enabled: wantsRoads && anyRoad })
  const buildings = useQuery('osm:buildings', (s) => api.osm.layer('buildings', s), { staleMs: HOUR, enabled: wantsRoads && on.buildings })
  const breach = useQuery('flood:layer:breach', (s) => api.flood.localLayer('budameru_breaches_2024', s), { staleMs: HOUR, enabled: isFlood && on.breach })
  const krishna = useQuery('flood:layer:krishna', (s) => api.flood.localLayer('krishna_flood_areas', s), { staleMs: HOUR, enabled: isFlood && on.krishna })
  const reservoir = useQuery('flood:layer:reservoir', (s) => api.flood.localLayer('reservoir_flood_zones', s), { staleMs: HOUR, enabled: isFlood && on.reservoir })
  const events = useQuery('events', (s) => api.events.list(s), { staleMs: 5 * 60_000 })

  const layers = useMemo<MapLayer[]>(() => {
    const out: MapLayer[] = []
    if (isFlood) {
      out.push({ id: 'breach', label: 'Documented 2024 Budameru breach point', evidence: 'documented', color: '#0B1530', kind: 'point', radius: 8, visible: on.breach, data: breach.data, ...loadState(breach) })
      out.push({ id: 'krishna', label: 'Krishna flood areas (context, outside the study area)', evidence: 'documented', color: '#4B8FE8', kind: 'polygon', visible: on.krishna, data: krishna.data, fillOpacity: 0.3, note: 'River hazard zones from APSDMA. They do not cover the study area.', ...loadState(krishna) })
      out.push({ id: 'reservoir', label: 'Reservoir flood zones (context, outside the study area)', evidence: 'documented', color: '#75CFF5', kind: 'polygon', visible: on.reservoir, data: reservoir.data, fillOpacity: 0.3, dash: '4 3', note: 'Reservoir-release hazard zones from APSDMA.', ...loadState(reservoir) })
      out.push({ id: 'roads-all', label: 'Mapped roads (context)', evidence: 'derived', color: '#8E9BB8', weight: 1.4, kind: 'line', visible: on['roads-all'], data: roads.data, ...loadState(roads) })
    }
    if (isTraffic) {
      ROAD_GROUPS.forEach((g) => out.push({ id: `roads-${g.id}`, label: g.label, evidence: 'derived', color: g.color, weight: g.weight, kind: 'line', visible: on[`roads-${g.id}`], data: roads.data ? filterByHighway(roads.data, g.classes) : undefined, ...loadState(roads) }))
    }
    if (wantsRoads) {
      out.push({ id: 'buildings', label: 'Buildings (large layer, loads on demand)', evidence: 'derived', color: '#5B6783', weight: 0.8, kind: 'polygon', visible: on.buildings, fillOpacity: 0.15, data: buildings.data, ...loadState(buildings) })
    }
    out.push({ id: 'events', label: 'Documented events', evidence: 'documented', color: '#F08AB8', kind: 'point', visible: on.events, note: 'Pink ring: event record locations. Some lie outside the study area.' })
    return out
  }, [isFlood, isTraffic, wantsRoads, on, breach, krishna, reservoir, roads, buildings])

  const markers = useMemo<MapMarker[]>(() => {
    if (!on.events || !events.data) return []
    return events.data.events.filter((e) => e.location).map((e) => ({
      id: e.id, lat: e.location.latitude, lng: e.location.longitude, label: `${e.name} (${e.event_status})`, ring: true, color: '#0B1530', radius: 8,
    }))
  }, [on.events, events.data])

  return (
    <div>
      <div style={{ display: 'flex', gap: 8, marginBottom: 8 }}>
        <button type="button" className="chip" aria-pressed={mode === '3d'} onClick={() => setMode('3d')}>3D digital twin</button>
        <button type="button" className="chip" aria-pressed={mode === '2d'} onClick={() => setMode('2d')}>2D map</button>
      </div>
      {mode === '3d' ? <Map3D manager={manager} height={height} /> : <MapCanvas label={`${manager} study-area map`} layers={layers} onToggle={toggle} markers={markers} height={height} />}
    </div>
  )
}

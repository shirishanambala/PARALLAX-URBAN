import { api } from '../api/endpoints'
import { useApi } from '../hooks/useApi'
import { useOsmData } from '../hooks/useOsmData'
import { MapView, type MapLayerKey } from '../components/MapView'
import { Badge, BarChart, Card, Stat, statusTone } from '../components/ui'
import type { PageId } from '../components/Layout'
import { STUDY_AREA } from '../config'

const ALL_ON: Record<MapLayerKey, boolean> = {
  roads: true, railways: true, waterways: true, buildings: true, areas: false, points: true, events: true,
}

const WEATHER_CODES: Record<number, string> = {
  0: 'Clear sky', 1: 'Mainly clear', 2: 'Partly cloudy', 3: 'Overcast', 45: 'Fog', 48: 'Rime fog',
  51: 'Light drizzle', 53: 'Moderate drizzle', 55: 'Dense drizzle', 61: 'Slight rain', 63: 'Moderate rain',
  65: 'Heavy rain', 80: 'Slight showers', 81: 'Moderate showers', 82: 'Violent showers',
}

export default function Overview({ onNavigate }: { onNavigate: (p: PageId) => void }) {
  const weather = useApi(api.weatherCurrent)
  const rain = useApi(api.floodRainfall)
  const flood = useApi(api.floodOverview)
  const traffic = useApi(api.trafficOverview)
  const parking = useApi(api.parkingOverview)
  const events = useApi(api.events)
  const { state: osm } = useOsmData()

  const w = weather.data?.data.current
  const evList = events.data?.events ?? []
  const verified = evList.filter((e) => e.verification_status === 'verified').length
  const activeEv = evList.filter((e) => e.event_status === 'active').length
  const floodSources = flood.data ? Object.values(flood.data.data_sources) : []
  const floodLive = floodSources.filter((s) => s.live).length
  const road = traffic.data?.data_sources.osm_road_network
  const trafficLive = traffic.data?.data_sources.live_traffic_apis.live

  const sourceRows: [string, string | undefined, string | null][] = [
    ['Weather', w ? 'available' : undefined, weather.error],
    ['Flood', flood.data ? 'available' : undefined, flood.error],
    ['Traffic', traffic.data ? 'available' : undefined, traffic.error],
    ['Parking', parking.data ? 'available' : undefined, parking.error],
    ['Events', events.data ? 'available' : undefined, events.error],
  ]

  return (
    <>
      <div className="hero">
        <div>
          <h1>{STUDY_AREA.name}</h1>
          <p>{STUDY_AREA.tagline}. This overview reports only what the backend currently provides.</p>
        </div>
        <button className="btn btn-primary" onClick={() => onNavigate('twin')}>Open Digital Twin GIS</button>
      </div>

      <div className="stat-grid">
        <button className="stat-link" onClick={() => onNavigate('weather')}>
          <Stat
            label="Weather (model-based)"
            value={w ? w.temperature_2m.toFixed(1) : weather.loading ? '…' : '–'}
            unit={w ? '°C' : undefined}
            hint={w ? WEATHER_CODES[w.weather_code] ?? 'Unknown conditions' : weather.error ? 'Unavailable' : 'Loading'}
            tone={weather.error ? 'bad' : undefined}
          />
        </button>
        <button className="stat-link" onClick={() => onNavigate('flood')}>
          <Stat
            label="Rainfall now"
            value={rain.data ? rain.data.current.precipitation_mm : rain.loading ? '…' : '–'}
            unit={rain.data ? 'mm' : undefined}
            hint={flood.data ? `${floodLive} of ${floodSources.length} flood sources live` : flood.error ? 'Unavailable' : 'Loading'}
            tone={flood.error ? 'bad' : undefined}
          />
        </button>
        <button className="stat-link" onClick={() => onNavigate('traffic')}>
          <Stat
            label="Traffic"
            value={trafficLive === undefined ? (traffic.loading ? '…' : '–') : trafficLive ? 'Live' : 'No live feed'}
            hint={road ? `${road.statistics.road_segments.toLocaleString()} road segments · ${road.statistics.total_length_km} km mapped` : traffic.error ? 'Unavailable' : 'Loading'}
            tone={traffic.error ? 'bad' : undefined}
          />
        </button>
        <button className="stat-link" onClick={() => onNavigate('parking')}>
          <Stat
            label="Smart parking"
            value={parking.data ? parking.data.data_sources.osm_parking.parking_features_found : parking.loading ? '…' : '–'}
            unit={parking.data ? 'mapped lots' : undefined}
            hint={parking.data ? 'No live availability data' : parking.error ? 'Unavailable' : 'Loading'}
            tone={parking.error ? 'bad' : undefined}
          />
        </button>
        <button className="stat-link" onClick={() => onNavigate('events')}>
          <Stat
            label="Events & incidents"
            value={events.data ? events.data.total_count : events.loading ? '…' : '–'}
            unit={events.data ? 'recorded' : undefined}
            hint={events.data ? `${activeEv} active · ${verified} verified` : events.error ? 'Unavailable' : 'Loading'}
            tone={events.error ? 'bad' : undefined}
          />
        </button>
      </div>

      <div className="overview-grid">
        <Card title="Urban GIS map" flush className="map-card"
          action={<button className="link" onClick={() => onNavigate('twin')}>Full map</button>}>
          <div className="overview-map">
            <MapView osm={osm} events={evList} visible={ALL_ON} />
          </div>
        </Card>

        <div className="stack">
          <Card title="Rainfall outlook">
            {rain.data ? (
              <>
                <BarChart
                  values={rain.data.forecast.daily_precipitation_sum.slice(0, 7)}
                  labels={rain.data.forecast.daily_precipitation_sum.slice(0, 7).map((_, i) => `D${i + 1}`)}
                  unit="mm per day"
                />
                <p className="muted small">Daily precipitation sum (mm), {rain.data.provenance}. Rainfall does not establish flood depth or extent.</p>
              </>
            ) : (
              <p className="muted">{rain.error ?? 'Loading rainfall…'}</p>
            )}
          </Card>

          <Card title="Data feeds">
            <ul className="feed-list">
              {sourceRows.map(([name, status, err]) => (
                <li key={name}>
                  <span>{name}</span>
                  <Badge tone={err ? 'bad' : statusTone(status)}>{err ? 'error' : status ?? 'loading'}</Badge>
                </li>
              ))}
              <li>
                <span>OSM spatial layers</span>
                <Badge tone={Object.values(osm).some((l) => l.status === 'error') ? 'bad' : Object.values(osm).every((l) => l.status === 'ready') ? 'ok' : 'neutral'}>
                  {Object.values(osm).some((l) => l.status === 'error') ? 'error' : Object.values(osm).every((l) => l.status === 'ready') ? 'available' : 'loading'}
                </Badge>
              </li>
            </ul>
          </Card>
        </div>
      </div>

      <div className="overview-grid lower">
        <Card title="Recent events and incidents"
          action={<button className="link" onClick={() => onNavigate('events')}>All events</button>}>
          {events.error && <p className="muted">{events.error}</p>}
          {events.data && evList.length === 0 && <p className="muted">No events recorded.</p>}
          {evList.length > 0 && (
            <table className="table">
              <thead><tr><th>Event</th><th>Type</th><th>Starts</th><th>Status</th></tr></thead>
              <tbody>
                {[...evList]
                  .sort((a, b) => +new Date(b.start_time) - +new Date(a.start_time))
                  .slice(0, 6)
                  .map((e) => (
                    <tr key={e.id}>
                      <td>{e.name}</td>
                      <td>{e.event_type}</td>
                      <td>{new Date(e.start_time).toLocaleDateString()}</td>
                      <td><Badge tone={statusTone(e.event_status ?? e.verification_status)}>{e.event_status ?? e.verification_status}</Badge></td>
                    </tr>
                  ))}
              </tbody>
            </table>
          )}
        </Card>

        <Card title="Spatial data in the twin">
          <div className="mini-stats">
            <div><b>{osm.roads.data?.features.length.toLocaleString() ?? '–'}</b><span>line features</span></div>
            <div><b>{osm.buildings.data?.features.length.toLocaleString() ?? '–'}</b><span>polygons</span></div>
            <div><b>{osm.points.data?.features.length.toLocaleString() ?? '–'}</b><span>points</span></div>
          </div>
          <p className="muted small">Counts come from the OSM GeoJSON files served by the backend.</p>
        </Card>
      </div>
    </>
  )
}

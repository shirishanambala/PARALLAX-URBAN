import { useMemo, useState } from 'react'
import type { Feature } from 'geojson'
import { api } from '../api/endpoints'
import { useApi } from '../hooks/useApi'
import { useOsmData } from '../hooks/useOsmData'
import { featureTitle, parseOtherTags, props, splitLines, splitPolygons } from '../lib/geo'
import { LAYER_META, MapView, type MapLayerKey, type Selection } from '../components/MapView'
import { Badge, Card, Disclaimer, PageHeader, Spinner } from '../components/ui'
import type { OsmLayerName } from '../types/api'

const ORDER: MapLayerKey[] = ['roads', 'railways', 'waterways', 'buildings', 'areas', 'points', 'events']
const SOURCE_FILE: Record<MapLayerKey, OsmLayerName | 'events'> = {
  roads: 'roads', railways: 'roads', waterways: 'roads',
  buildings: 'buildings', areas: 'buildings', points: 'points', events: 'events',
}

function FeaturePanel({ sel }: { sel: Selection | null }) {
  const [raw, setRaw] = useState(false)
  if (!sel) return <p className="muted">Select a road, building, point or event on the map to inspect it.</p>

  if (sel.event) {
    const e = sel.event
    return (
      <div>
        <h4 className="feature-title">{e.name}</h4>
        <Badge tone="info">{e.event_type}</Badge>{' '}
        <Badge tone={e.verification_status === 'verified' ? 'ok' : 'warn'}>{e.verification_status}</Badge>
        <p>{e.description}</p>
        <dl className="kv">
          <div><dt>Location</dt><dd>{e.location.name}</dd></div>
          <div><dt>Start</dt><dd>{new Date(e.start_time).toLocaleString()}</dd></div>
          <div><dt>Source</dt><dd>{e.source}</dd></div>
          <div><dt>Provenance</dt><dd>{e.provenance}</dd></div>
        </dl>
      </div>
    )
  }

  const f = sel.feature as Feature
  const p = props(f)
  const tags = parseOtherTags(p.other_tags)
  const rows = Object.entries(p).filter(([k, v]) => k !== 'other_tags' && v !== null && v !== '')
  return (
    <div>
      <h4 className="feature-title">{featureTitle(f, LAYER_META[sel.layer].label)}</h4>
      <Badge tone="info">{LAYER_META[sel.layer].label}</Badge> <Badge>{f.geometry?.type ?? 'No geometry'}</Badge>
      <dl className="kv">
        {rows.map(([k, v]) => (
          <div key={k}><dt>{k}</dt><dd>{String(v)}</dd></div>
        ))}
        {Object.entries(tags).map(([k, v]) => (
          <div key={`t-${k}`}><dt>{k}</dt><dd>{v}</dd></div>
        ))}
      </dl>
      {rows.length === 0 && Object.keys(tags).length === 0 && <p className="muted">This feature has no attributes.</p>}
      <button className="btn btn-quiet" onClick={() => setRaw((r) => !r)}>
        {raw ? 'Hide' : 'Show'} raw properties
      </button>
      {raw && <pre className="raw">{JSON.stringify(f.properties, null, 2)}</pre>}
    </div>
  )
}

export default function DigitalTwin() {
  const { state: osm, retry } = useOsmData()
  const events = useApi(api.events)
  const [visible, setVisible] = useState<Record<MapLayerKey, boolean>>({
    roads: true, railways: true, waterways: true, buildings: true, areas: false, points: true, events: true,
  })
  const [selection, setSelection] = useState<Selection | null>(null)

  const lines = useMemo(() => splitLines(osm.roads.data), [osm.roads.data])
  const polys = useMemo(() => splitPolygons(osm.buildings.data), [osm.buildings.data])
  const eventList = events.data?.events ?? []

  const counts: Record<MapLayerKey, number | null> = {
    roads: osm.roads.data ? lines.roads.features.length : null,
    railways: osm.roads.data ? lines.railways.features.length : null,
    waterways: osm.roads.data ? lines.waterways.features.length : null,
    buildings: osm.buildings.data ? polys.buildings.features.length : null,
    areas: osm.buildings.data ? polys.areas.features.length : null,
    points: osm.points.data ? osm.points.data.features.length : null,
    events: events.data ? eventList.length : null,
  }

  const statusOf = (k: MapLayerKey) => {
    const src = SOURCE_FILE[k]
    if (src === 'events') return events.loading ? 'loading' : events.error ? 'error' : 'ready'
    return osm[src].status
  }
  const errorOf = (k: MapLayerKey) => {
    const src = SOURCE_FILE[k]
    return src === 'events' ? events.error : osm[src].error
  }
  const retryOf = (k: MapLayerKey) => {
    const src = SOURCE_FILE[k]
    if (src === 'events') events.reload()
    else retry(src)
  }

  const anyLoading = (['roads', 'buildings', 'points'] as OsmLayerName[]).some((n) => osm[n].status === 'loading')
  const failed = ORDER.filter((k) => statusOf(k) === 'error')
  const failedFiles = Array.from(new Set(failed.map((k) => SOURCE_FILE[k])))

  return (
    <>
      <PageHeader
        title="Digital Twin GIS"
        subtitle="OpenStreetMap roads, buildings and points of interest for Ajit Singh Nagar, with documented events."
        onRefresh={() => retry()}
      />

      {failedFiles.length > 0 && (
        <div className="error-state" role="alert">
          <strong>{failedFiles.length === 3 ? 'No map data could be loaded' : 'Some map data could not be loaded'}</strong>
          {failedFiles.map((f) => (
            <p key={f}>
              <b>{f}:</b> {f === 'events' ? events.error : osm[f as OsmLayerName].error}
            </p>
          ))}
          <button className="btn" onClick={() => retry()}>Try again</button>
        </div>
      )}

      <div className="gis">
        <div className="gis-map">
          {anyLoading && (
            <div className="map-overlay"><Spinner /> Loading spatial data…</div>
          )}
          <MapView osm={osm} events={eventList} visible={visible} onSelect={setSelection} />
        </div>

        <div className="gis-side">
          <Card title="Layers">
            <ul className="layer-list">
              {ORDER.map((k) => {
                const st = statusOf(k)
                const n = counts[k]
                return (
                  <li key={k}>
                    <label>
                      <input
                        type="checkbox"
                        checked={visible[k]}
                        disabled={st !== 'ready' || n === 0}
                        onChange={() => setVisible((v) => ({ ...v, [k]: !v[k] }))}
                      />
                      <span className={`swatch swatch-${LAYER_META[k].kind}`} style={{ '--c': LAYER_META[k].color } as React.CSSProperties} />
                      <span className="layer-name">{LAYER_META[k].label}</span>
                      <span className="layer-count">
                        {st === 'loading' ? '…' : st === 'error' ? 'error' : n?.toLocaleString()}
                      </span>
                    </label>
                    {st === 'error' && (
                      <div className="layer-err">
                        {errorOf(k)} <button className="link" onClick={() => retryOf(k)}>Retry</button>
                      </div>
                    )}
                    {st === 'ready' && n === 0 && <div className="layer-err muted">No features in the source file.</div>}
                  </li>
                )
              })}
            </ul>
          </Card>

          <Card title="Selected feature">
            <FeaturePanel sel={selection} />
          </Card>

          <Card title="Legend">
            <ul className="legend">
              {ORDER.filter((k) => visible[k] && statusOf(k) === 'ready' && counts[k]).map((k) => (
                <li key={k}>
                  <span className={`swatch swatch-${LAYER_META[k].kind}`} style={{ '--c': LAYER_META[k].color } as React.CSSProperties} />
                  {LAYER_META[k].label}
                </li>
              ))}
            </ul>
          </Card>
        </div>
      </div>

      <Disclaimer>
        Spatial layers are OpenStreetMap extracts and may be incomplete. Flood extent and live traffic are not drawn
        because no georeferenced source is available; parking features are absent in the OSM audit of this area.
        Events shown are documented or manually entered records, not a live feed.
      </Disclaimer>
    </>
  )
}

import { useState } from 'react'
import { api } from '../api/endpoints'
import { useApi } from '../hooks/useApi'
import {
  Async, Badge, BulletList, Card, DevPlaceholder, Disclaimer, KeyValue, PageHeader, Stat, Tabs, statusTone,
} from '../components/ui'
import type { TrafficSourceGroup } from '../types/api'

type Tab = 'overview' | 'road-network' | 'rainfall' | 'flood-events' | 'live-status'

const TABS: { id: Tab; label: string }[] = [
  { id: 'overview', label: 'Overview' },
  { id: 'road-network', label: 'Road network' },
  { id: 'rainfall', label: 'Rainfall impact' },
  { id: 'flood-events', label: 'Flood events' },
  { id: 'live-status', label: 'Live status' },
]

function SourceGroup({ title, g, detail }: { title: string; g: TrafficSourceGroup; detail: (s: TrafficSourceGroup['sources'][number]) => string }) {
  return (
    <Card title={title} action={<Badge tone={statusTone(g.status)}>{g.status}</Badge>}>
      <p>{g.description}</p>
      <ul className="bullets">
        {g.sources.map((s, i) => (
          <li key={i}><b>{s.provider}</b> – {detail(s)}</li>
        ))}
      </ul>
      <p className="muted small">{g.note}</p>
    </Card>
  )
}

export default function Traffic() {
  const overview = useApi(api.trafficOverview)
  const network = useApi(api.trafficRoadNetwork)
  const [tab, setTab] = useState<Tab>('overview')

  return (
    <>
      <PageHeader
        title="Traffic Intelligence"
        subtitle="Road network statistics and traffic data availability. No live traffic feed is connected."
        onRefresh={() => { overview.reload(); network.reload() }}
      />
      <Tabs tabs={TABS} value={tab} onChange={setTab} />

      {tab === 'overview' && (
        <Async state={overview} label="Loading traffic overview…">
          {(o) => {
            const osm = o.data_sources.osm_road_network
            return (
              <>
                <div className="stat-grid">
                  <Stat label="Road segments" value={osm.statistics.road_segments.toLocaleString()} />
                  <Stat label="Mapped length" value={osm.statistics.total_length_km} unit="km" />
                  <Stat label="Named roads" value={osm.statistics.named_roads.toLocaleString()} />
                  <Stat label="Live traffic" value={o.data_sources.live_traffic_apis.live ? 'Live' : 'None'} hint="Free live API not available" />
                </div>
                <div className="source-grid">
                  <SourceGroup title="Live traffic APIs" g={o.data_sources.live_traffic_apis} detail={(s) => `${s.pricing ?? ''} ${s.update_frequency ? `· ${s.update_frequency}` : ''}`} />
                  <SourceGroup title="Government sources" g={o.data_sources.government_traffic_sources} detail={(s) => String(s.api_access ?? 'manual access')} />
                  <Card title="OSM road network" action={<Badge tone={statusTone(osm.status)}>{osm.status}</Badge>}>
                    <p>{osm.description}</p>
                    <p className="muted small">{osm.note}</p>
                  </Card>
                </div>
                <Card title="Limitations"><BulletList items={o.limitations} /></Card>
              </>
            )
          }}
        </Async>
      )}

      {tab === 'road-network' && (
        <Async state={network} label="Loading road network…">
          {(n) => {
            const types = Object.entries(n.statistics.highway_types).sort((a, b) => b[1] - a[1])
            const max = Math.max(...types.map((t) => t[1]), 1)
            return (
              <>
                <div className="stat-grid">
                  <Stat label="Total features" value={n.statistics.total_features.toLocaleString()} />
                  <Stat label="Road segments" value={n.statistics.road_segments.toLocaleString()} />
                  <Stat label="Railway segments" value={n.statistics.railway_segments.toLocaleString()} />
                  <Stat label="Total length" value={n.statistics.total_length_km} unit="km" />
                </div>
                <div className="two-col">
                  <Card title="Road classes">
                    <ul className="hbars">
                      {types.map(([t, c]) => (
                        <li key={t}>
                          <span>{t}</span>
                          <div className="hbar"><i style={{ width: `${(c / max) * 100}%` }} /></div>
                          <b>{c}</b>
                        </li>
                      ))}
                    </ul>
                  </Card>
                  <Card title="Data availability">
                    <KeyValue rows={Object.entries(n.data_availability).map(([k, v]) => [k.replace(/_/g, ' '), v] as [string, string])} />
                  </Card>
                </div>
                <Card title="Limitations"><BulletList items={n.limitations} /></Card>
              </>
            )
          }}
        </Async>
      )}

      {tab === 'rainfall' && (
        <DevPlaceholder
          title="Rainfall impact on traffic"
          message="Heavy rainfall can cause congestion and road closures, as documented in the September 2024 flood. The relationship has not been modelled."
          needs={['Traffic speed or volume history', 'Link between rainfall and road closures']}
        />
      )}
      {tab === 'flood-events' && (
        <DevPlaceholder
          title="Flood-related traffic events"
          message="Documented from news reports: September 2024, NH-65 closed for about 30 hours due to Munneru river overflow. See Events & Incidents for recorded entries."
        />
      )}
      {tab === 'live-status' && (
        <DevPlaceholder
          title="Live traffic status"
          message="Live traffic is available through paid APIs only (Google Maps, Mappls, TomTom, HERE). Government sources offer manual dashboards."
          needs={['A subscription to a live traffic provider', 'A backend adapter for that provider']}
        />
      )}

      <Disclaimer>
        OSM road geometry is static: it carries no speed or congestion. Event data is documented from news reports.
        Attribution: OpenStreetMap, NTR Police Commissionerate, research datasets.
      </Disclaimer>
    </>
  )
}

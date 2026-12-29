import { api } from '../../api/endpoints'
import { BarList } from '../../components/charts/Charts'
import { Notice, Panel, QueryBoundary, Stat, StatStrip, UnavailableState } from '../../components/ui/kit'
import { useQuery } from '../../data/query'
import { fmtNumber, titleCase } from '../../lib/format'
import { useEvents } from '../data'
import { Facts, SourceCatalogue } from '../shared/Generic'

export const useRoadNetwork = (enabled = true) => useQuery('traffic:network', (s) => api.traffic.roadNetwork(s), { staleMs: 30 * 60_000, enabled })
export const useTrafficOverview = (enabled = true) => useQuery('traffic:overview', (s) => api.traffic.overview(s), { staleMs: 30 * 60_000, enabled })

export function TrafficStrip() {
  const net = useRoadNetwork()
  const events = useEvents()
  return (
    <QueryBoundary query={net}>
      {(n) => (
        <StatStrip>
          <Stat label="Mapped road segments" value={n.statistics.road_segments.toLocaleString('en-IN')} evidence="derived" sub="OpenStreetMap, all classes" />
          <Stat label="Mapped road length" value={fmtNumber(n.statistics.total_length_km)} unit="km" evidence="derived" />
          <Stat label="Roads with a name" value={n.statistics.named_roads} evidence="derived" sub="Most mapped roads have no name" />
          <Stat label="Live traffic" unavailable="No verified data" />
          <Stat label="Documented events" value={events.data ? events.data.total_count : '…'} evidence="documented" sub="Event record" />
        </StatStrip>
      )}
    </QueryBoundary>
  )
}

export function TrafficLiveFeed() {
  const ov = useTrafficOverview()
  const live = useQuery('traffic:live', (s) => api.traffic.liveStatus(s), { staleMs: 30 * 60_000 })
  return (
    <div className="stack">
      <UnavailableState title="No verified live traffic data" reason="Speeds, vehicle counts and congestion levels are not available for the study area, so none are shown."
        missing="A verified live or historical traffic source (speed, volume or travel time) for Ajit Singh Nagar."
        enableWith="A licensed traffic data feed, or a documented survey, loaded and verified for the study area." />
      <Panel title="Traffic data source catalogue" evidence="documented">
        <QueryBoundary query={ov}>{(o) => <SourceCatalogue sources={o.data_sources} />}</QueryBoundary>
      </Panel>
      <Panel title="Live-status notes from the backend" evidence="documented">
        <QueryBoundary query={live}>{(l) => <Facts data={Object.fromEntries(Object.entries(l).filter(([k]) => k !== 'success'))} />}</QueryBoundary>
      </Panel>
    </div>
  )
}

export function RoadClassAnalysis() {
  const net = useRoadNetwork()
  return (
    <Panel title="Road network by class" evidence="derived" note="Counts of OpenStreetMap road lines. Road class describes the type of road, not how busy it is.">
      <QueryBoundary query={net}>{(n) => (
        <>
          <BarList items={Object.entries(n.statistics.highway_types).sort((a, b) => b[1] - a[1]).map(([k, v]) => ({ label: titleCase(k), value: v }))} unit=" segments" />
          <dl className="kv" style={{ marginTop: 14 }}>
            <dt>Total features</dt><dd className="num">{n.statistics.total_features.toLocaleString('en-IN')}</dd>
            <dt>Road segments</dt><dd className="num">{n.statistics.road_segments.toLocaleString('en-IN')}</dd>
            <dt>Railway segments</dt><dd className="num">{n.statistics.railway_segments}</dd>
          </dl>
          <h4 style={{ margin: '14px 0 6px' }}>Data availability (as reported)</h4>
          <Facts data={n.data_availability} />
        </>
      )}</QueryBoundary>
    </Panel>
  )
}

export function FloodTrafficDocumented() {
  const q = useQuery('traffic:floodEvents', (s) => api.traffic.floodEvents(s), { staleMs: 60 * 60_000 })
  return (
    <Panel title="Documented flood-related road disruption, September 2024" evidence="documented">
      <QueryBoundary query={q}>{(r) => (
        <>
          <p>Event window: <strong>{r.september_2024_event.date_range}</strong></p>
          <h4>Traffic impact (as reported)</h4><Facts data={r.september_2024_event.traffic_impact} />
          <h4 style={{ marginTop: 14 }}>Infrastructure impact (as reported)</h4><Facts data={r.september_2024_event.infrastructure_impact} />
          <Notice tone="warn" title="Data gaps.">{r.data_gaps.join(' ')}</Notice>
        </>
      )}</QueryBoundary>
    </Panel>
  )
}

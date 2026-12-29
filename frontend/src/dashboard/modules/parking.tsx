import { api } from '../../api/endpoints'
import { DataTable, Notice, Panel, QueryBoundary, Stat, StatStrip, UnavailableState } from '../../components/ui/kit'
import { useQuery } from '../../data/query'
import { titleCase } from '../../lib/format'
import { Facts, SourceCatalogue } from '../shared/Generic'

export const useParkingSummary = (enabled = true) => useQuery('parking:summary', (s) => api.parking.summary(s), { staleMs: 30 * 60_000, enabled })
export const useParkingOverview = () => useQuery('parking:overview', (s) => api.parking.overview(s), { staleMs: 30 * 60_000 })
export const useParkingEvents = () => useQuery('parking:events', (s) => api.parking.events(s), { staleMs: 60 * 60_000 })

export function ParkingStrip() {
  const sum = useParkingSummary()
  const events = useParkingEvents()
  return (
    <QueryBoundary query={sum}>
      {(s) => {
        const have = s.prediction_readiness.available_inputs.length
        const miss = s.prediction_readiness.missing_inputs.length
        return (
          <StatStrip>
            <Stat label="Verified parking locations" unavailable="None verified" />
            <Stat label="Capacity and occupancy" unavailable="No data" />
            <Stat label="Prediction inputs available" value={`${have} of ${have + miss}`} evidence="documented" sub={s.prediction_readiness.status.replace(/_/g, ' ')} />
            <Stat label="Documented event parking" value={events.data ? 1 : '…'} evidence="documented" sub={events.data?.dasara_2026.event ?? undefined} />
          </StatStrip>
        )
      }}
    </QueryBoundary>
  )
}

export function ParkingReadinessPanel() {
  const sum = useParkingSummary()
  return (
    <Panel title="Parking data readiness" evidence="documented">
      <QueryBoundary query={sum}>{(s) => (
        <>
          <DataTable columns={[{ key: 'k', label: 'Item' }, { key: 'v', label: 'Status (as reported)' }]} rows={Object.entries(s.current_status).map(([k, v]) => ({ k: titleCase(k), v }))} />
          <div className="grid half" style={{ marginTop: 16 }}>
            <div><h4>Inputs available</h4><ul>{s.prediction_readiness.available_inputs.map((x) => <li key={x}>{x}</li>)}</ul></div>
            <div><h4>Inputs missing</h4><ul>{s.prediction_readiness.missing_inputs.map((x) => <li key={x}>{x}</li>)}</ul></div>
          </div>
          <Notice>{s.prediction_readiness.note} {s.recommendation}</Notice>
        </>
      )}</QueryBoundary>
    </Panel>
  )
}

export function ParkingLiveFeed() {
  const ov = useParkingOverview()
  return (
    <div className="stack">
      <UnavailableState title="No verified live parking data" reason="Occupancy and availability figures are not available for the study area, so none are shown."
        missing="Verified parking locations with capacity, and live or historical occupancy observations."
        enableWith="A documented parking inventory for Ajit Singh Nagar plus occupancy counts from sensors, operators or a survey." />
      <Panel title="Parking data source catalogue" evidence="documented">
        <QueryBoundary query={ov}>{(o) => <SourceCatalogue sources={o.data_sources} />}</QueryBoundary>
      </Panel>
    </div>
  )
}

export function ParkingModelAndEvents() {
  const model = useQuery('parking:model', (s) => api.parking.dataStructure(s), { staleMs: 60 * 60_000 })
  const events = useParkingEvents()
  return (
    <div className="stack">
      <Panel title="Documented event parking" evidence="documented">
        <QueryBoundary query={events}>{(e) => (
          <>
            <p><strong>{e.dasara_2026.event}</strong>, {e.dasara_2026.date_range}. Location: {e.dasara_2026.location}.</p>
            <Facts data={{ arrangements_reported: e.dasara_2026.examples_for_residents, sources: e.dasara_2026.sources }} />
            <Notice tone="warn" title="Data gaps.">{e.data_gaps.join(' ')}</Notice>
          </>
        )}</QueryBoundary>
      </Panel>
      <Panel title="Target parking data model" evidence="documented" note="The structure that verified parking data would need to follow. It describes fields, not data.">
        <QueryBoundary query={model}>{(m) => (
          <>
            <DataTable columns={[{ key: 'f', label: 'Field' }, { key: 't', label: 'Type' }, { key: 'd', label: 'Meaning' }]}
              rows={Object.entries(m.parking_model).map(([k, v]) => ({ f: <code>{k}</code>, t: String(v.type ?? ''), d: String(v.description ?? '') }))} />
            <h4 style={{ margin: '14px 0 6px' }}>Rules</h4><ul>{m.rules.map((r) => <li key={r}>{r}</li>)}</ul>
          </>
        )}</QueryBoundary>
      </Panel>
    </div>
  )
}

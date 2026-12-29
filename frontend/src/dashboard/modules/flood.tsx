import { api } from '../../api/endpoints'
import type { EvidenceSource } from '../../api/types'
import { ChartCard } from '../../components/charts/Charts'
import { DataTable, Notice, Panel, QueryBoundary, Stat, StatStrip, UnavailableState } from '../../components/ui/kit'
import { useQuery } from '../../data/query'
import { fmtDate, fmtNumber, titleCase } from '../../lib/format'
import { Facts, SourceCatalogue } from '../shared/Generic'
import { parseFloodRain, useFloodRainfall } from '../data'
import { PROVISIONAL_THRESHOLDS } from './weather'

export function useFloodConcern(mm: number | null) {
  return useQuery(mm !== null ? `flood:concern:${mm}` : null, (s) => api.prediction.concern(mm!, s), { staleMs: 30 * 60_000 })
}

export function FloodRainfallStrip() {
  const q = useFloodRainfall()
  const parsed = q.data ? parseFloodRain(q.data) : null
  const concern = useFloodConcern(parsed?.maxDay ?? null)
  if (!q.data) return <QueryBoundary query={q}>{() => null}</QueryBoundary>
  if (!parsed) return null
  return (
    <div className="stack">
      <StatStrip>
        {parsed.forecastAvailable
          ? <Stat label="Provisional rainfall indicator" value={concern.data?.concern_level ?? '…'} evidence="rule_based" sub={`Highest forecast day: ${fmtNumber(parsed.maxDay)} mm. Not a flood prediction.`} />
          : <Stat label="Provisional rainfall indicator" unavailable="Needs a live forecast" />}
        {parsed.currentAvailable
          ? <Stat label="Rainfall now" value={fmtNumber(parsed.currentMm)} unit="mm" evidence="live" sub={`Observed ${fmtDate(parsed.timestamp, true)}`} />
          : <Stat label="Rainfall now" unavailable="Live feed unavailable" />}
        {parsed.forecastAvailable
          ? <Stat label="Forecast total, coming days" value={fmtNumber(parsed.total)} unit="mm" evidence="live" sub={`${parsed.daily.length} daily values, first value is today`} />
          : <Stat label="Forecast total" unavailable="Live feed unavailable" />}
        <Stat label="River and flood-extent feed" unavailable="No verified feed" />
      </StatStrip>
      {!parsed.currentAvailable && !parsed.forecastAvailable && (
        <Notice tone="warn" title="Live rainfall is unavailable.">The weather feed did not respond. The backend reports 0 mm when that happens; this page does not show that as "no rain".</Notice>
      )}
    </div>
  )
}

export function FloodForecastChart() {
  const q = useFloodRainfall()
  if (!q.data) return <QueryBoundary query={q}>{() => null}</QueryBoundary>
  const p = parseFloodRain(q.data)
  if (!p.forecastAvailable) return <UnavailableState title="No live rainfall forecast" reason="The live weather feed returned no forecast values." enableWith="Restore the backend's connection to Open-Meteo." />
  const base = p.timestamp ? p.timestamp.slice(0, 10) : null
  const label = (i: number) => (base ? new Date(Date.parse(`${base}T00:00:00Z`) + i * 86_400_000).toISOString().slice(0, 10) : String(i))
  return (
    <ChartCard title="Forecast rainfall, coming days" evidence="live" unit="mm" ariaLabel="Forecast daily rainfall" thresholds={PROVISIONAL_THRESHOLDS} maxTicks={Math.min(7, p.daily.length)}
      series={[{ name: 'Forecast rainfall', color: '#4B8FE8', kind: 'bar', points: p.daily.map((y, i) => ({ x: label(i), y })) }]}
      note="Dates assume the first forecast value is today (the endpoint returns values without dates). Threshold lines are provisional indicators." />
  )
}

export function FloodSources() {
  const q = useQuery('flood:overview', (s) => api.flood.overview(s), { staleMs: 30 * 60_000 })
  const river = useQuery('flood:river', (s) => api.flood.riverLevels(s), { staleMs: 30 * 60_000 })
  return (
    <div className="stack">
      <Panel title="Flood data sources and their status" evidence="documented">
        <QueryBoundary query={q}>{(o) => <SourceCatalogue sources={o.data_sources} />}</QueryBoundary>
      </Panel>
      <Panel title="River and reservoir levels" evidence="manual">
        <QueryBoundary query={river}>{(r) => (<><Notice tone="warn" title="No live river-level feed.">Levels are published on web portals and must be read manually. No verified Budameru gauge exists in the project.</Notice><div style={{ marginTop: 12 }}><Facts data={Object.fromEntries(Object.entries(r).filter(([k]) => !['success'].includes(k)))} /></div></>)}</QueryBoundary>
      </Panel>
    </div>
  )
}

export function HazardLayerFacts() {
  const signals = useQuery('intelligence:signals', (s) => api.intelligence.signals(s), { staleMs: 5 * 60_000 })
  const local = useQuery('flood:local', (s) => api.flood.localSummary(s), { staleMs: 30 * 60_000 })
  return (
    <Panel title="Flood-hazard layers and the study area" evidence="derived" note="Layer feature counts are what the project's filter step kept near the area. The map and the distances below show where those features actually lie.">
      <QueryBoundary query={signals}>{(s) => {
        const hz = s.signals.find((x) => x.id === 'hazard-context')
        const layers = (hz?.detail?.layers ?? null) as Record<string, { features: number; overlaps_study_area: boolean; nearest_m: number | null }> | null
        return hz ? (
          <>
            <p>{hz.title}</p>
            {layers && <DataTable columns={[{ key: 'l', label: 'Layer' }, { key: 'f', label: 'Features near the area', numeric: true }, { key: 'o', label: 'Overlaps the study area?' }, { key: 'd', label: 'Nearest edge', numeric: true }]}
              rows={Object.entries(layers).map(([k, v]) => ({ l: titleCase(k), f: v.features, o: v.overlaps_study_area ? 'Yes' : 'No', d: v.nearest_m === null ? '–' : `${fmtNumber(v.nearest_m, 0)} m` }))} />}
          </>
        ) : <p className="muted">No hazard facts available.</p>
      }}</QueryBoundary>
      <div style={{ marginTop: 14 }}>
        <QueryBoundary query={local}>{(l) => {
          const withFeatures = Object.values(l.layers).filter((v) => v.feature_count > 0).length
          return (
            <>
              <p className="small">Layers with at least one feature near the area: <strong>{withFeatures} of {l.total_layers}</strong>. Feature counts: {Object.entries(l.layers).map(([k, v]) => `${titleCase(k)} ${v.feature_count}`).join('; ')}.</p>
              <h4 style={{ margin: '10px 0 4px' }}>Limitations stated by the backend</h4>
              <ul className="small muted" style={{ marginTop: 0 }}>{l.limitations.map((x) => <li key={x}>{x.replace(/\.?$/, '.')}</li>)}</ul>
            </>
          )
        }}</QueryBoundary>
      </div>
    </Panel>
  )
}

export function FloodHistoryEvent() {
  const q = useQuery('flood:history', (s) => api.flood.history(s), { staleMs: 60 * 60_000 })
  return (
    <Panel title="Documented September 2024 event" evidence="documented">
      <QueryBoundary query={q}>{(h) => {
        const e = h.september_2024_event
        return (
          <>
            <p>Event window: <strong>{e.date_range}</strong></p>
            <h4>Rainfall (as recorded)</h4><Facts data={e.rainfall} />
            <h4 style={{ marginTop: 14 }}>River conditions (as recorded)</h4><Facts data={e.river_conditions} />
            <h4 style={{ marginTop: 14 }}>Budameru (as recorded)</h4><Facts data={e.budameru} />
            <p className="panel-note">Records transcribed from reports; they are not independently verified. The 334.2 mm figure is a city event-period figure, not a daily value.</p>
          </>
        )
      }}</QueryBoundary>
    </Panel>
  )
}

const CLASS_LABEL: Record<string, string> = { satellite_inundation_map: 'Satellite inundation map', modelling_report: 'Modelling report', layer_dataset: 'GIS layer', event_record: 'Event record', rainfall_series: 'Rainfall series', river_records: 'River records' }

function EvidenceRow({ s }: { s: EvidenceSource }) {
  const done = s.status === 'integrated'
  return (
    <div className="signal">
      <div className="meta">
        <strong>{s.title}</strong>
        <span className="badge">{CLASS_LABEL[s.evidence_class] ?? s.evidence_class}</span>
        <span className={`badge ${done ? 'st-ready' : 'ev-unavailable'}`}>{titleCase(s.status)}</span>
        {s.georeferenced ? <span className="badge st-ready">Georeferenced</span> : <span className="badge">Not georeferenced</span>}
      </div>
      <div className="small muted">{s.publisher}{s.observation_date ? `. Depicts: ${s.observation_date}` : ''}</div>
      <p style={{ margin: '4px 0' }}>{s.observation_note}</p>
      <details className="small"><summary>What it can and cannot show</summary>
        <p><strong>Can show:</strong></p><ul>{s.can_show.map((x) => <li key={x}>{x}</li>)}{!s.can_show.length && <li>Nothing usable</li>}</ul>
        <p><strong>Cannot show:</strong></p><ul>{s.cannot_show.map((x) => <li key={x}>{x}</li>)}</ul>
        <p><strong>Blockers:</strong> {s.blockers.join(' ')}</p>
        <p className="muted">{s.publication_note}</p>
        {s.project_notes_quote && <Notice tone="warn">{s.project_notes_quote}</Notice>}
        {s.url && <p><a href={s.url} target="_blank" rel="noreferrer noopener">Source link</a></p>}
      </details>
    </div>
  )
}

export function EvidenceRegisterPanel() {
  const q = useQuery('flood:evidence', (s) => api.flood.evidence(s), { staleMs: 30 * 60_000 })
  return (
    <Panel title="Historical flood evidence register" evidence="documented">
      <QueryBoundary query={q}>{(r) => (
        <>
          <DataTable columns={[{ key: 'k', label: 'Kind of evidence' }, { key: 'v', label: 'Status' }]} rows={Object.entries(r.honesty_summary).map(([k, v]) => ({ k: <strong>{titleCase(k)}</strong>, v }))} />
          <p className="panel-note">{r.date_semantics}</p>
          <p className="panel-note"><strong>Georeferencing:</strong> {r.georeferencing.performed ? 'performed.' : `not performed. ${r.georeferencing.reason}`}</p>
          <div style={{ marginTop: 16 }}>{r.sources.map((s) => <EvidenceRow key={s.id} s={s} />)}</div>
        </>
      )}</QueryBoundary>
    </Panel>
  )
}


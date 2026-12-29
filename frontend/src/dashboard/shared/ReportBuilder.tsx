import { useMemo, useState } from 'react'
import { api } from '../../api/endpoints'
import type { EvidenceType } from '../../api/types'
import { Button, Chips, EvidenceBadge, Notice, Panel } from '../../components/ui/kit'
import { APP_NAME, PROVISIONAL_NOTE, RULE_BASED_LABEL, STUDY_AREA } from '../../config/app'
import { useAuth } from '../../auth/AuthContext'
import { useQuery } from '../../data/query'
import { csvEscape, downloadText, fmtDate, fmtNumber, titleCase } from '../../lib/format'
import { useDashboard } from '../context'
import { parseFloodRain, parseWeatherNow, useEvents, useFloodRainfall, useSeriesInfo, useWeatherCurrent, useWeatherForecast } from '../data'
import { useRoadNetwork } from '../modules/traffic'
import { useParkingSummary } from '../modules/parking'

interface Fact { label: string; value: string; evidence: EvidenceType | 'unavailable'; note?: string }

function useFacts(): { facts: Fact[]; ready: boolean } {
  const { manager } = useDashboard()
  const isW = manager === 'weather', isF = manager === 'flood'
  const wx = useWeatherCurrent(isW); const fc = useWeatherForecast(16, isW); const series = useSeriesInfo(isW || isF)
  const fr = useFloodRainfall(isF); const net = useRoadNetwork(manager === 'traffic'); const park = useParkingSummary(manager === 'parking'); const events = useEvents()
  const local = useQuery(manager === 'flood' ? 'flood:local' : null, (s) => api.flood.localSummary(s), { staleMs: 30 * 60_000 })
  return useMemo(() => {
    const facts: Fact[] = []
    if (manager === 'weather') {
      const now = wx.data ? parseWeatherNow(wx.data) : null
      if (now?.ok) {
        facts.push({ label: 'Temperature now (°C)', value: fmtNumber(now.current.temperature_2m), evidence: 'live' }, { label: 'Humidity now (%)', value: fmtNumber(now.current.relative_humidity_2m, 0), evidence: 'live' },
          { label: 'Rainfall now (mm)', value: fmtNumber(now.current.precipitation), evidence: 'live' })
      } else facts.push({ label: 'Current conditions', value: 'Unavailable (live feed failed)', evidence: 'unavailable' })
      const d = fc.data?.data?.daily
      if (d) { const vals = d.precipitation_sum.map((v) => v ?? 0); const i = vals.indexOf(Math.max(...vals)); facts.push({ label: 'Highest forecast daily rainfall (mm)', value: `${fmtNumber(vals[i])} on ${d.time[i]}`, evidence: 'live', note: 'Provider forecast' }) }
      else facts.push({ label: 'Forecast', value: 'Unavailable (live feed failed)', evidence: 'unavailable' })
    }
    if (manager === 'flood') {
      const p = fr.data ? parseFloodRain(fr.data) : null
      facts.push({ label: 'Rainfall now (mm)', value: p?.currentAvailable ? fmtNumber(p.currentMm) : 'Unavailable (live feed failed)', evidence: p?.currentAvailable ? 'live' : 'unavailable' },
        { label: 'Forecast total, coming days (mm)', value: p?.forecastAvailable ? fmtNumber(p.total) : 'Unavailable (live feed failed)', evidence: p?.forecastAvailable ? 'live' : 'unavailable' })
      if (local.data) facts.push({ label: 'Hazard layers with features near the area', value: `${Object.values(local.data.layers).filter((v) => v.feature_count > 0).length} of ${local.data.total_layers}`, evidence: 'derived', note: 'Polygons do not overlap the study area' })
      facts.push({ label: 'River and flood-extent feed', value: 'No verified feed', evidence: 'unavailable' })
    }
    if (manager === 'traffic') {
      if (net.data) facts.push({ label: 'Mapped road segments', value: String(net.data.statistics.road_segments), evidence: 'derived' }, { label: 'Mapped road length (km)', value: fmtNumber(net.data.statistics.total_length_km), evidence: 'derived' }, { label: 'Roads with a name', value: String(net.data.statistics.named_roads), evidence: 'derived' })
      facts.push({ label: 'Live traffic data', value: 'No verified data', evidence: 'unavailable' })
    }
    if (manager === 'parking') {
      facts.push({ label: 'Verified parking locations', value: 'None verified', evidence: 'unavailable' }, { label: 'Capacity and occupancy', value: 'No data', evidence: 'unavailable' })
      if (park.data) facts.push({ label: 'Prediction inputs available', value: `${park.data.prediction_readiness.available_inputs.length} of ${park.data.prediction_readiness.available_inputs.length + park.data.prediction_readiness.missing_inputs.length}`, evidence: 'documented' })
    }
    if (events.data) facts.push({ label: 'Documented events in the record', value: String(events.data.total_count), evidence: 'documented' })
    if ((manager === 'weather' || manager === 'flood') && series.data) facts.push({ label: 'Rainfall record ends', value: `${fmtDate(series.data.info.data_through)} (${series.data.info.days_behind_today} days ago)`, evidence: 'derived' })
    return { facts, ready: true }
  }, [manager, wx.data, fc.data, fr.data, net.data, park.data, events.data, series.data, local.data])
}

type Block = 'snapshot' | 'readiness' | 'alerts' | 'scenarios'
const BLOCKS: { id: Block; label: string }[] = [
  { id: 'snapshot', label: 'Key figures snapshot' }, { id: 'readiness', label: 'Data readiness' },
  { id: 'alerts', label: 'Alerts and notices' }, { id: 'scenarios', label: 'Saved scenarios (this session)' },
]

export function ReportBuilder() {
  const { manager, def, saved, removeSaved } = useDashboard()
  const { manager: me } = useAuth()
  const { facts } = useFacts()
  const readiness = useQuery('intelligence:readiness', (s) => api.intelligence.readiness(s), { staleMs: 5 * 60_000 })
  const alerts = useQuery('alerts:list', (s) => api.alerts.list(s), { staleMs: 60_000 })
  const [on, setOn] = useState<Record<Block, boolean>>({ snapshot: true, readiness: true, alerts: true, scenarios: true })
  const generated = useMemo(() => new Date(), [])
  const ownRow = readiness.data?.rows.find((r) => r.is_own)
  const ownAlerts = (alerts.data?.alerts ?? []).filter((a) => !a.context_only)

  function exportCsv() {
    const rows: string[][] = [['section', 'item', 'value', 'evidence', 'note']]
    if (on.snapshot) facts.forEach((f) => rows.push(['snapshot', f.label, f.value, f.evidence, f.note ?? '']))
    if (on.readiness && ownRow && readiness.data) readiness.data.columns.forEach((c) => rows.push(['readiness', c.label, ownRow.cells[c.key].status, '', ownRow.cells[c.key].detail ?? '']))
    if (on.alerts) ownAlerts.forEach((a) => rows.push(['alerts', a.title, a.indicator_level ?? a.kind, '', a.message]))
    if (on.scenarios) saved.forEach((s, i) => (s.result.domains[s.result.viewer.domain].dimensions ?? []).forEach((d) => rows.push([`scenario ${i + 1}`, d.question, d.status, d.evidence_type ?? '', d.summary || d.reason])))
    downloadText(`parallax-urban-${manager}-report-${generated.toISOString().slice(0, 10)}.csv`, rows.map((r) => r.map(csvEscape).join(',')).join('\n'))
  }

  return (
    <div className="stack">
      <div className="no-print">
        <Panel title="Build the report">
          <Chips<string> label="Report contents" value={null} onChange={(id) => setOn((s) => ({ ...s, [id as Block]: !s[id as Block] }))} options={BLOCKS.map((b) => ({ id: b.id, label: `${on[b.id] ? '✓ ' : ''}${b.label}` }))} />
          <p className="small muted">Sources and limitations are always included. Reports are generated in your browser from the data already loaded; nothing is stored on the server.</p>
          <div className="row"><Button variant="primary" icon="print" onClick={() => window.print()}>Print or save as PDF</Button><Button icon="download" onClick={exportCsv}>Download CSV</Button></div>
        </Panel>
      </div>

      <article className="report-sheet" aria-label="Report preview">
        <h1>{APP_NAME} report: {def.name}</h1>
        <p className="muted" style={{ margin: 0 }}>Study area: {STUDY_AREA.fullName}. Prepared by {me?.manager_id} on {fmtDate(generated, true)}.</p>
        <p className="small muted">Evidence key: <EvidenceBadge type="live" /> fetched now. <EvidenceBadge type="documented" /> cited record. <EvidenceBadge type="derived" /> computed from real data. <EvidenceBadge type="rule_based" /> stated threshold rule. <EvidenceBadge type="unavailable" /> no verified data.</p>

        {on.snapshot && (<><h2>Key figures</h2><table className="table"><tbody>{facts.map((f) => <tr key={f.label}><td>{f.label}</td><td className="num"><strong>{f.value}</strong>{f.note && <div className="small muted">{f.note}</div>}</td><td><EvidenceBadge type={f.evidence} /></td></tr>)}</tbody></table></>)}

        {on.readiness && ownRow && readiness.data && (<><h2>Data readiness of this module</h2><table className="table"><tbody>{readiness.data.columns.map((c) => <tr key={c.key}><td>{c.label}</td><td>{titleCase(ownRow.cells[c.key].status)}</td><td className="small">{ownRow.cells[c.key].detail}{ownRow.cells[c.key].enable_with ? ` To enable: ${ownRow.cells[c.key].enable_with}` : ''}</td></tr>)}</tbody></table></>)}

        {on.alerts && (<><h2>Alerts and notices</h2>{ownAlerts.length === 0 ? <p>No rule triggered at {fmtDate(alerts.data?.generated_at, true)}.</p> : <ul>{ownAlerts.map((a) => <li key={a.id}><strong>{a.title}.</strong> {a.message} {a.acknowledgement?.acknowledged ? `(acknowledged by ${a.acknowledgement.by})` : '(not acknowledged)'}</li>)}</ul>}</>)}

        {on.scenarios && (<><h2>Saved what-if scenarios</h2>{saved.length === 0 ? <p className="muted">None saved in this session. Run a scenario under Prediction and choose "Save to report".</p> : saved.map((s, i) => {
          const r = s.result; const dims = r.domains[r.viewer.domain].dimensions ?? []
          return (<section key={s.id} style={{ marginBottom: 16 }}>
            <h3>Scenario {i + 1}: {r.scenario.rainfall_mm_per_day} mm on {fmtDate(r.scenario.date)}{r.scenario.event ? `, ${r.scenario.event.name}` : ''} <Button small variant="ghost" className="no-print" onClick={() => removeSaved(s.id)}>Remove</Button></h3>
            <table className="table"><tbody>{dims.map((d) => <tr key={d.id}><td>{d.question}</td><td>{d.status === 'answered' || d.status === 'analogue_only' ? d.summary : <em>{titleCase(d.status)}: {d.reason}</em>}</td><td><EvidenceBadge type={d.evidence_type ?? 'unavailable'} /></td></tr>)}</tbody></table>
            <p className="small muted">{RULE_BASED_LABEL}. {r.warnings.slice(-1)[0]}</p>
          </section>)
        })}</>)}

        <h2>Sources and limitations</h2>
        <ul className="small">
          <li>Live values come from Open-Meteo and are model output, not gauge measurements. Historical rainfall is ERA5 reanalysis for a single grid point.</li>
          <li>{PROVISIONAL_NOTE}</li>
          <li>No verified live traffic or parking data exists for the study area; none is shown or estimated.</li>
          <li>Documented events and flood records come from news reports and project records and carry a verification status.</li>
          <li>Scenario results are rule-based assessments, not trained-model predictions. {RULE_BASED_LABEL}.</li>
        </ul>
        <Notice>Generated from the data loaded in this session. {RULE_BASED_LABEL}.</Notice>
      </article>
    </div>
  )
}

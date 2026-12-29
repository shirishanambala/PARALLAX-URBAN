import { useMemo, useState } from 'react'
import type { FormEvent } from 'react'
import { api } from '../../api/endpoints'
import { ApiError } from '../../api/http'
import type { Dimension, DimStatus, Domain, ScenarioResult } from '../../api/types'
import { MapCanvas } from '../../components/map/MapCanvas'
import type { MapLayer, MapMarker } from '../../components/map/MapCanvas'
import { Button, Chips, DataTable, EvidenceBadge, Field, Loading, Notice, Panel, QueryBoundary, UnavailableState } from '../../components/ui/kit'
import { Icon } from '../../components/ui/Icon'
import { RULE_BASED_LABEL, STUDY_AREA } from '../../config/app'
import { MANAGERS, MANAGER_ORDER } from '../../config/managers'
import { useQuery } from '../../data/query'
import { fmtDate, titleCase, todayIso } from '../../lib/format'
import { Link } from '../../router/router'
import { useDashboard } from '../context'

type EventMode = 'none' | 'documented' | 'hypothetical'
const b = STUDY_AREA.bbox

function DimensionView({ d }: { d: Dimension }) {
  if (d.status === 'not_applicable') {
    return <div className="dim"><h4>{d.question}</h4><p className="small muted" style={{ margin: 0 }}>Not applicable: {d.reason}</p></div>
  }
  if (d.status === 'not_estimable') {
    return <div className="dim"><h4>{d.question}</h4><UnavailableState compact title="Not estimable" reason={d.reason} enableWith={d.enable_with} /></div>
  }
  if (d.status === 'error') {
    return <div className="dim"><h4>{d.question}</h4><Notice tone="error" title="This question could not be answered.">{d.reason}</Notice></div>
  }
  return (
    <div className="dim">
      <div className="row" style={{ gap: 8 }}>
        <h4 className="grow">{d.question}</h4>
        <EvidenceBadge type={d.evidence_type} />
        {d.status === 'analogue_only' && <span className="badge">Analogue only</span>}
      </div>
      <p style={{ margin: '4px 0' }}>{d.summary}</p>
      <details className="small">
        <summary>Basis, data window and limitations</summary>
        {d.basis && <p><strong>Basis:</strong> {d.basis}</p>}
        {d.data_window && <p><strong>Data window:</strong> {d.data_window}</p>}
        {d.limitations.length > 0 && <ul>{d.limitations.map((l) => <li key={l}>{l}</li>)}</ul>}
        {d.sources.length > 0 && <p className="muted">Sources: {d.sources.join('; ')}</p>}
      </details>
    </div>
  )
}

function CoverageBar({ dims }: { dims: Dimension[] }) {
  const relevant = dims.filter((d) => d.status !== 'not_applicable')
  const count = (s: DimStatus) => relevant.filter((d) => d.status === s).length
  const answered = count('answered'), analogue = count('analogue_only'), not = count('not_estimable') + count('error')
  return (
    <div>
      <div className="cover-bar" role="img" aria-label={`${answered} answered, ${analogue} analogue only, ${not} not estimable or failed`}>
        {relevant.map((d) => <span key={d.id} className={d.status === 'answered' ? 'cover-ans' : d.status === 'analogue_only' ? 'cover-ana' : 'cover-not'} title={`${d.question}: ${titleCase(d.status)}`} />)}
      </div>
      <p className="small muted" style={{ margin: 0 }}>Evidence coverage: {answered} answered, {analogue} analogue only, {not} not estimable. This is a count of questions with real data behind them, not a probability.</p>
    </div>
  )
}

function ScenarioMap({ result }: { result: ScenarioResult }) {
  const [hidden, setHidden] = useState<Record<string, boolean>>({})
  const feats = result.spatial.features
  const group = (layer: string) => ({ type: 'FeatureCollection' as const, features: feats.filter((f) => f.properties.layer === layer) })
  const defs: { id: string; label: string; color: string; kind: MapLayer['kind']; weight?: number; dash?: string; evidence: MapLayer['evidence'] }[] = [
    { id: 'roads_near_event', label: 'Roads within 250 m of the event', color: '#3C73BE', kind: 'line', weight: 3, evidence: 'derived' },
    { id: 'closed_roads', label: 'Roads assumed closed', color: '#0B1530', kind: 'line', weight: 5, dash: '8 5', evidence: 'derived' },
    { id: 'nearest_hazard_link', label: 'Line to nearest mapped hazard polygon', color: '#4B8FE8', kind: 'line', weight: 2, dash: '3 5', evidence: 'derived' },
    { id: 'breach_point', label: 'Documented 2024 breach point', color: '#0B1530', kind: 'point', evidence: 'documented' },
  ]
  const layers: MapLayer[] = defs.filter((d) => group(d.id).features.length).map((d) => ({
    id: d.id, label: d.label, color: d.color, kind: d.kind, weight: d.weight, dash: d.dash, evidence: d.evidence, visible: !hidden[d.id], radius: 8, data: group(d.id),
  }))
  const markers: MapMarker[] = group('event_location').features.map((f) => {
    const [lng, lat] = f.geometry.coordinates as [number, number]
    return { id: 'event', lat, lng, label: String(f.properties.label ?? 'Event'), ring: true, color: '#0B1530', radius: 10 }
  })
  return <MapCanvas label="Scenario map" layers={layers} markers={markers} onToggle={(id) => setHidden((h) => ({ ...h, [id]: !h[id] }))} height={360}
    caption="Ring: event location. Layers show only what your role may see." />
}

export function ScenarioWorkbench() {
  const { manager, def, latest, setLatest, saveLatest, saved } = useDashboard()
  const options = useQuery('scenario:options', (s) => api.scenario.options(s), { staleMs: 10 * 60_000 })
  const [rain, setRain] = useState('100')
  const [date, setDate] = useState(todayIso())
  const [mode, setMode] = useState<EventMode>('none')
  const [docId, setDocId] = useState('')
  const [hyp, setHyp] = useState({ type: 'public_event', name: '', lat: '', lng: '' })
  const [closed, setClosed] = useState<string[]>([])
  const [busy, setBusy] = useState(false)
  const [errors, setErrors] = useState<Record<string, string>>({})
  const [fatal, setFatal] = useState<string | null>(null)

  const hypPoint = useMemo(() => {
    const lat = Number(hyp.lat), lng = Number(hyp.lng)
    return hyp.lat !== '' && hyp.lng !== '' && Number.isFinite(lat) && Number.isFinite(lng) ? { lat, lng } : null
  }, [hyp.lat, hyp.lng])

  const pick = (lat: number, lng: number) => {
    if (lat < b.minLat || lat > b.maxLat || lng < b.minLon || lng > b.maxLon) {
      setErrors((e) => ({ ...e, 'event.location': 'Outside the Ajit Singh Nagar study area. Click inside the dashed outline.' }))
      return
    }
    setErrors((e) => { const { ['event.location']: _drop, ...rest } = e; return rest })
    setHyp((h) => ({ ...h, lat: lat.toFixed(5), lng: lng.toFixed(5) }))
  }

  async function run(event: FormEvent) {
    event.preventDefault()
    setErrors({}); setFatal(null)
    const next: Record<string, string> = {}
    const mm = Number(rain)
    const max = options.data?.rainfall.max ?? 400
    if (rain.trim() === '' || !Number.isFinite(mm) || mm <= 0 || mm > max) next.rainfall_mm_per_day = `Enter a rainfall greater than 0 and at most ${max} mm per day.`
    if (!/^\d{4}-\d{2}-\d{2}$/.test(date)) next.date = 'Choose a valid date.'
    let eventBody: unknown
    if (mode === 'documented') {
      if (!docId) next['event.event_id'] = 'Choose a documented event.'
      eventBody = { mode: 'documented', event_id: docId }
    } else if (mode === 'hypothetical') {
      if (!hypPoint) next['event.location'] = 'Click the map or enter coordinates inside the study area.'
      else if (hypPoint.lat < b.minLat || hypPoint.lat > b.maxLat || hypPoint.lng < b.minLon || hypPoint.lng > b.maxLon) next['event.location'] = 'Outside the Ajit Singh Nagar study area.'
      eventBody = { mode: 'hypothetical', event_type: hyp.type, name: hyp.name.trim() || undefined, latitude: hypPoint?.lat, longitude: hypPoint?.lng }
    }
    if (Object.keys(next).length) { setErrors(next); return }
    setBusy(true)
    try {
      const result = await api.scenario.assess({ rainfall_mm_per_day: mm, date, ...(eventBody ? { event: eventBody } : {}), closed_roads: closed })
      setLatest(result)
    } catch (e) {
      if (e instanceof ApiError && e.status === 422) setErrors(Object.fromEntries(e.errors.map((x) => [x.field, x.message])))
      else setFatal(e instanceof Error ? e.message : 'The scenario could not be run.')
    } finally { setBusy(false) }
  }

  const alreadySaved = latest ? saved.some((s) => s.result.generated_at === latest.generated_at) : false

  return (
    <div className="scn">
      <Panel title="Scenario" evidence={undefined}>
        <QueryBoundary query={options}>
          {(o) => (
            <form onSubmit={run} className="stack" noValidate>
              <Field label="Rainfall (mm per day)" htmlFor="rain" error={errors.rainfall_mm_per_day} help={`Single-day total. Presets are the provisional indicator thresholds and the highest day in the series. Maximum ${o.rainfall.max} mm.`}>
                <input id="rain" className="input num" inputMode="decimal" value={rain} onChange={(e) => setRain(e.target.value)} aria-invalid={!!errors.rainfall_mm_per_day} />
              </Field>
              <Chips label="Rainfall presets" value={Number(rain)} onChange={(v) => setRain(String(v))} options={o.rainfall.presets.map((p) => ({ id: p.value, label: p.label }))} />
              <Field label="Date" htmlFor="scn-date" error={errors.date} help={`The live forecast is compared only if the date is within the next ${o.date.forecast_days} days.`}>
                <input id="scn-date" type="date" className="input" value={date} onChange={(e) => setDate(e.target.value)} />
              </Field>
              <Field label="Event" htmlFor="ev-mode">
                <select id="ev-mode" className="select" value={mode} onChange={(e) => setMode(e.target.value as EventMode)}>
                  <option value="none">No event</option>
                  <option value="documented">A documented event</option>
                  <option value="hypothetical">A hypothetical event inside the study area</option>
                </select>
              </Field>
              {mode === 'documented' && (
                <Field label="Documented event" htmlFor="ev-doc" error={errors['event.event_id']} help="Events outside the study-area boundary are used as context only.">
                  <select id="ev-doc" className="select" value={docId} onChange={(e) => setDocId(e.target.value)}>
                    <option value="">Choose…</option>
                    {o.documented_events.map((ev) => (
                      <option key={ev.id} value={ev.id}>{ev.name}{ev.inside_study_area ? '' : ` (${ev.distance_outside_m} m outside the area)`}</option>
                    ))}
                  </select>
                </Field>
              )}
              {mode === 'hypothetical' && (
                <div className="stack">
                  <Field label="Event type" htmlFor="ev-type">
                    <select id="ev-type" className="select" value={hyp.type} onChange={(e) => setHyp({ ...hyp, type: e.target.value })}>
                      {o.event_types.map((t) => <option key={t} value={t}>{titleCase(t)}</option>)}
                    </select>
                  </Field>
                  <Field label="Name (optional)" htmlFor="ev-name"><input id="ev-name" className="input" maxLength={80} value={hyp.name} onChange={(e) => setHyp({ ...hyp, name: e.target.value })} /></Field>
                  <div className="field"><span className="label">Location: click the map</span>
                    <MapCanvas label="Pick event location" layers={[]} height={230} onPick={pick} hideLayerPanel markers={hypPoint ? [{ id: 'pick', lat: hypPoint.lat, lng: hypPoint.lng, label: 'Hypothetical event', ring: true, radius: 9 }] : []} caption="Click inside the dashed outline to place the event." />
                    <div className="field-help num">{hypPoint ? `${hypPoint.lat.toFixed(5)}, ${hypPoint.lng.toFixed(5)}` : 'No location chosen'}</div>
                    {errors['event.location'] && <div className="field-error" role="alert"><Icon name="octagon" size={15} />{errors['event.location']}</div>}
                  </div>
                </div>
              )}
              <details>
                <summary className="label" style={{ cursor: 'pointer', fontWeight: 600 }}>Road closure assumptions ({closed.length} selected)</summary>
                <div style={{ maxHeight: 190, overflow: 'auto', marginTop: 8 }}>
                  {o.named_roads.map((r) => (
                    <label key={r.name} style={{ display: 'flex', gap: 8, padding: '3px 0' }}>
                      <input type="checkbox" checked={closed.includes(r.name)} disabled={!closed.includes(r.name) && closed.length >= 10}
                        onChange={() => setClosed((c) => (c.includes(r.name) ? c.filter((x) => x !== r.name) : [...c, r.name]))} />
                      <span>{r.name} <span className="small muted">{(r.length_m / 1000).toFixed(2)} km</span></span>
                    </label>
                  ))}
                </div>
                <p className="small muted">Only roads with a name in OpenStreetMap can be selected ({o.named_roads.length} names). The result is arithmetic on road length, not a traffic model.</p>
                {errors.closed_roads && <div className="field-error" role="alert">{errors.closed_roads}</div>}
              </details>
              <div className="stack" style={{ '--gap': '8px' } as React.CSSProperties}>
                {o.unsupported_parameters.map((u) => (
                  <div key={u.field} className="field"><span className="label">{titleCase(u.field)}</span>
                    <input className="input" disabled value="Not available" aria-describedby={`why-${u.field}`} />
                    <div className="field-help" id={`why-${u.field}`}>{u.reason}</div></div>
                ))}
              </div>
              {fatal && <Notice tone="error">{fatal}</Notice>}
              <Button variant="primary" type="submit" loading={busy} style={{ width: '100%' }}>Run scenario</Button>
            </form>
          )}
        </QueryBoundary>
      </Panel>

      <div className="stack">
        {busy && !latest && <Panel><Loading label="Running the shared analysis…" /></Panel>}
        {!latest && !busy && (
          <Panel title="Results" evidence={undefined}>
            <p className="muted" style={{ margin: 0 }}>Set the scenario and choose Run. The shared engine analyses weather, flood, road-network, parking and event information, then shows your {def.name} assessment next to headlines for the other managers.</p>
          </Panel>
        )}
        {latest && <ScenarioResultView result={latest} stale={busy} onSave={saveLatest} saved={alreadySaved} manager={manager} />}
      </div>
    </div>
  )
}

function ScenarioResultView({ result, stale, onSave, saved, manager }: { result: ScenarioResult; stale: boolean; onSave: () => void; saved: boolean; manager: string }) {
  const own = result.domains[result.viewer.domain]
  const dims = own.dimensions ?? []
  const s = result.scenario
  const baselineRain = result.baseline.rainfall
  return (
    <div className="stack" aria-busy={stale}>
      <Panel title={`What if ${s.rainfall_mm_per_day} mm of rain falls on ${fmtDate(s.date)}${s.event ? ` during ${s.event.name}` : ''}?`}
        actions={<><Button small icon="check" onClick={onSave} disabled={saved}>{saved ? 'Saved to report' : 'Save to report'}</Button><Link className="btn btn-secondary btn-small" to={`/dashboard/${manager}/ai-explanation`}>Why this result</Link></>}>
        <div className="row" style={{ marginBottom: 8 }}><span className="badge"><Icon name="gear" size={13} />{RULE_BASED_LABEL}</span><span className="small muted">Generated {fmtDate(result.generated_at, true)}. {result.labels.engine}</span></div>
        <CoverageBar dims={dims} />
        {result.indicators.map((i) => <Notice key={i.id} tone="warn" title="Provisional indicator.">{i.message} {i.disclaimer}</Notice>)}
      </Panel>

      <Panel title="What each manager sees" evidence="rule_based">
        <div className="lens">
          {MANAGER_ORDER.map((slug) => {
            const block = result.domains[slug as Domain]
            return (
              <div key={slug} className={block.is_own ? 'me' : ''}>
                <div className="small" style={{ fontWeight: 700 }}>{MANAGERS[slug].name}{block.is_own ? ' (you)' : ''}</div>
                <div className="small" style={{ margin: '4px 0' }}><span className="badge">{block.headline.chip}</span></div>
                <div className="small">{block.headline.sentence}</div>
              </div>
            )
          })}
        </div>
        <p className="panel-note">Full detail is shown only for your own domain. The other managers' detail stays in their dashboards.</p>
      </Panel>

      <Panel title={`Your assessment: ${MANAGERS[result.viewer.domain].name}`}>
        {dims.map((d) => <DimensionView key={d.id} d={d} />)}
      </Panel>

      {result.comparison.length > 0 && (
        <Panel title="Baseline compared with the scenario" evidence="derived"
          note={<>{result.baseline.note}{baselineRain ? ` Baseline day: ${fmtDate(baselineRain.date)}.` : ''}</>}>
          <DataTable caption="Baseline versus scenario" columns={[{ key: 'metric', label: 'Measure' }, { key: 'baseline', label: 'Baseline' }, { key: 'scenario', label: 'Scenario' }, { key: 'change', label: 'Change' }, { key: 'ev', label: 'Evidence' }]}
            rows={result.comparison.map((r) => ({ metric: <><strong>{r.metric}</strong><div className="small muted">{r.note}</div></>, baseline: r.baseline, scenario: r.scenario, change: r.change, ev: <EvidenceBadge type={r.evidence_type} /> }))} />
        </Panel>
      )}

      <Panel title="Spatial view" evidence="derived"><ScenarioMap result={result} /></Panel>

      {result.warnings.length > 0 && (
        <Panel title="Assumptions and limitations">
          <ul style={{ margin: 0, paddingLeft: 20 }}>{result.warnings.map((w) => <li key={w}>{w}</li>)}</ul>
        </Panel>
      )}
    </div>
  )
}

import { useMemo, useState } from 'react'
import { api } from '../../api/endpoints'
import type { ConcernResponse } from '../../api/types'
import { ChartCard } from '../../components/charts/Charts'
import type { ChartThreshold } from '../../components/charts/Charts'
import { Button, Chips, DataTable, EvidenceBadge, Notice, Panel, QueryBoundary, Stat, StatStrip, UnavailableState } from '../../components/ui/kit'
import { useQuery } from '../../data/query'
import { addDays, errorMessage, fmtDate, fmtMm, fmtNumber } from '../../lib/format'
import { parseWeatherNow, useSeries, useSeriesInfo, useWeatherCurrent, useWeatherForecast } from '../data'

export const PROVISIONAL_THRESHOLDS: ChartThreshold[] = [
  { value: 50, label: 'LOW 50 mm (provisional)', color: '#8A6100' },
  { value: 100, label: 'MEDIUM 100 mm (provisional)', color: '#B54708' },
  { value: 200, label: 'HIGH 200 mm (provisional)', color: '#B42318' },
]

// -------------------------------------------------------------------- live now
export function WeatherNowStrip() {
  const q = useWeatherCurrent()
  if (q.data === undefined && q.status === 'loading') return <StatStrip><Stat label="Temperature" value="…" /><Stat label="Humidity" value="…" /><Stat label="Rainfall now" value="…" /><Stat label="Wind" value="…" /></StatStrip>
  const parsed = q.data ? parseWeatherNow(q.data) : { ok: false as const, reason: errorMessage(q.error) }
  if (!parsed.ok) {
    return (
      <div className="stack">
        <StatStrip>
          <Stat label="Temperature" unavailable="Live feed unavailable" /><Stat label="Humidity" unavailable="Live feed unavailable" />
          <Stat label="Rainfall now" unavailable="Live feed unavailable" /><Stat label="Wind" unavailable="Live feed unavailable" />
        </StatStrip>
        <Notice tone="warn" title="Live weather could not be retrieved.">{parsed.reason} <Button small variant="ghost" onClick={q.refetch}>Try again</Button></Notice>
      </div>
    )
  }
  const c = parsed.current
  const u = parsed.units
  return (
    <StatStrip>
      <Stat label="Temperature" value={fmtNumber(c.temperature_2m)} unit={u.temperature_2m ?? '°C'} evidence="live" sub={`Observed ${fmtDate(parsed.time, true)}`} />
      <Stat label="Humidity" value={fmtNumber(c.relative_humidity_2m, 0)} unit={u.relative_humidity_2m ?? '%'} evidence="live" />
      <Stat label="Rainfall now" value={fmtNumber(c.precipitation)} unit={u.precipitation ?? 'mm'} evidence="live" sub="Current hour" />
      <Stat label="Wind" value={fmtNumber(c.wind_speed_10m)} unit={u.wind_speed_10m ?? 'km/h'} evidence="live" />
    </StatStrip>
  )
}

export function ForecastCharts({ days = 16 }: { days?: number }) {
  const q = useWeatherForecast(days)
  return (
    <QueryBoundary query={q} label="Loading the live forecast…">
      {(res) => {
        const daily = res.data?.daily
        const hourly = res.data?.hourly
        if (!res.success || !daily) return <UnavailableState title="Live forecast unavailable" reason={res.error ?? 'The forecast feed returned no data.'} enableWith="Check the network connection of the backend (Open-Meteo) and try again." />
        const rain = daily.time.map((t, i) => ({ x: t, y: daily.precipitation_sum[i] }))
        const hours = hourly ? hourly.time.slice(0, 48) : []
        return (
          <div className="stack">
            <ChartCard title={`Daily rainfall forecast, next ${days} days`} evidence="live" unit="mm" ariaLabel="Forecast daily rainfall in millimetres" thresholds={PROVISIONAL_THRESHOLDS}
              series={[{ name: 'Forecast rainfall', color: '#4B8FE8', kind: 'bar', points: rain }]}
              note="Provider forecast (Open-Meteo model output). Threshold lines are provisional indicators, not official warnings." />
            {hourly && hours.length > 0 && (
              <div className="grid half">
                <ChartCard title="Next 48 hours: rainfall" evidence="live" unit="mm" ariaLabel="Hourly rainfall forecast" maxTicks={5}
                  series={[{ name: 'Rainfall', color: '#4B8FE8', kind: 'bar', points: hours.map((t, i) => ({ x: t, y: hourly.precipitation[i] })) }]} />
                <ChartCard title="Next 48 hours: temperature" evidence="live" unit="°C" ariaLabel="Hourly temperature forecast" maxTicks={5} yMin={Math.floor(Math.min(...hourly.temperature_2m.slice(0, 48).filter((v): v is number => v !== null)) - 1)}
                  series={[{ name: 'Temperature', color: '#C57F43', kind: 'line', points: hours.map((t, i) => ({ x: t, y: hourly.temperature_2m[i] })) }]} />
              </div>
            )}
          </div>
        )
      }}
    </QueryBoundary>
  )
}

// ----------------------------------------------------------------- series info
export function SeriesCoverageNotice() {
  const q = useSeriesInfo()
  if (!q.data) return null
  const i = q.data.info
  return (
    <Notice tone={i.gaps.length || i.days_behind_today > 30 ? 'warn' : 'info'} title="Rainfall record.">
      {fmtDate(i.data_from)} to {fmtDate(i.data_through)} ({i.days_present} days), {i.days_behind_today} days before today.
      {i.gaps.map((g) => ` Missing: ${fmtDate(g.start)} to ${fmtDate(g.end)} (${g.missing_days} days), not filled in.`).join('')}
      {' '}Reanalysis data (ERA5), not gauge measurements.
    </Notice>
  )
}

// --------------------------------------------------------------------- history
const RANGES = [
  { id: 'event', label: 'September 2024 event', start: '2024-08-20', end: '2024-09-10' },
  { id: '2024', label: 'Year 2024', start: '2024-01-01', end: '2024-12-31' },
  { id: 'all', label: 'Entire record', start: '2000-01-01', end: '2100-01-01' },
  { id: 'custom', label: 'Custom range', start: '', end: '' },
] as const

export function RainfallHistory({ title = 'Daily rainfall history' }: { title?: string }) {
  const [rangeId, setRangeId] = useState<(typeof RANGES)[number]['id']>('2024')
  const [custom, setCustom] = useState({ start: '2024-01-01', end: '2024-12-31' })
  const range = RANGES.find((r) => r.id === rangeId)!
  const start = rangeId === 'custom' ? custom.start : range.start
  const end = rangeId === 'custom' ? custom.end : range.end
  const valid = /^\d{4}-\d{2}-\d{2}$/.test(start) && /^\d{4}-\d{2}-\d{2}$/.test(end) && start <= end
  const q = useSeries(valid ? start : '2024-01-01', valid ? end : '2024-01-02')

  return (
    <div className="stack">
      <Panel title="Range">
        <Chips label="Date range" value={rangeId} onChange={setRangeId} options={RANGES.map((r) => ({ id: r.id, label: r.label }))} />
        {rangeId === 'custom' && (
          <div className="row" style={{ marginTop: 12 }}>
            <div className="field"><label htmlFor="h-start">From</label><input id="h-start" type="date" className="input" value={custom.start} onChange={(e) => setCustom({ ...custom, start: e.target.value })} /></div>
            <div className="field"><label htmlFor="h-end">To</label><input id="h-end" type="date" className="input" value={custom.end} onChange={(e) => setCustom({ ...custom, end: e.target.value })} /></div>
          </div>
        )}
        {!valid && <Notice tone="error">Choose a valid range where the start is not after the end.</Notice>}
      </Panel>
      <QueryBoundary query={q}>
        {(res) => {
          if (!res.daily.length) return <Panel><p className="muted" style={{ margin: 0 }}>No rainfall values exist in this range. Days outside the record are missing, not zero.</p></Panel>
          const total = res.daily.reduce((a, d) => a + d.mm, 0)
          const max = res.daily.reduce((m, d) => (d.mm > m.mm ? d : m), res.daily[0])
          const count = (t: number) => res.daily.filter((d) => d.mm >= t).length
          const monthly = new Map<string, number>()
          res.daily.forEach((d) => monthly.set(d.date.slice(0, 7), (monthly.get(d.date.slice(0, 7)) ?? 0) + d.mm))
          return (
            <>
              <StatStrip>
                <Stat label="Days with data" value={res.daily.length} evidence="derived" />
                <Stat label="Total rainfall" value={fmtNumber(total)} unit="mm" evidence="derived" />
                <Stat label="Wettest day" value={fmtNumber(max.mm)} unit="mm" evidence="derived" sub={fmtDate(max.date)} />
                <Stat label="Days at or above 50 / 100 mm" value={`${count(50)} / ${count(100)}`} evidence="derived" sub="Provisional thresholds" />
              </StatStrip>
              <ChartCard title={title} evidence="derived" unit="mm" ariaLabel="Daily rainfall in millimetres" thresholds={PROVISIONAL_THRESHOLDS}
                series={[{ name: 'Daily rainfall', color: '#4B8FE8', kind: 'bar', points: res.daily.map((d) => ({ x: d.date, y: d.mm })) }]}
                note={<>{res.provenance}. {res.limitations.join(' ')}</>} />
              {monthly.size > 2 && (
                <ChartCard title="Monthly totals" evidence="derived" unit="mm" ariaLabel="Monthly rainfall totals" maxTicks={6}
                  series={[{ name: 'Monthly total', color: '#C57F43', kind: 'bar', points: [...monthly.entries()].map(([m, v]) => ({ x: `${m}-15`, y: Math.round(v * 10) / 10 })) }]}
                  note="Computed in the browser from the daily values. Months with missing days understate the true total." />
              )}
            </>
          )
        }}
      </QueryBoundary>
    </div>
  )
}

// ------------------------------------------------------------------ prediction
const WINDOWS = [3, 7, 14, 30]

export function BaselinePredictions() {
  const info = useSeriesInfo()
  const [win, setWin] = useState(7)
  const target = info.data ? addDays(info.data.info.data_through, 1) : null
  const persistence = useQuery(target ? `pred:persist:${target}` : null, (s) => api.prediction.persistence(target!, s), { staleMs: 30 * 60_000 })
  const moving = useQuery(target ? `pred:ma:${target}:${win}` : null, (s) => api.prediction.movingAverage(target!, win, s), { staleMs: 30 * 60_000 })
  const pv = persistence.data?.success ? persistence.data.prediction_mm : null
  const mv = moving.data?.success ? moving.data.prediction_mm : null
  const concernP = useQuery(pv !== null ? `pred:concern:${pv}` : null, (s) => api.prediction.concern(pv!, s))
  const concernM = useQuery(mv !== null ? `pred:concern:${mv}` : null, (s) => api.prediction.concern(mv!, s))
  const level = (c: ConcernResponse | undefined) => (c ? c.concern_level : '–')

  return (
    <div className="stack">
      <Notice tone="warn" title="Read this first.">
        The rainfall series ends {info.data ? fmtDate(info.data.info.data_through) : '…'}, so the baselines below predict {target ? fmtDate(target) : '…'}, a day that has already passed. They show what each simple baseline would have said for the day after the last observation. They are not a forecast for tomorrow. For the coming days use the provider forecast under Live Monitoring.
      </Notice>
      <Panel title="Kinds of output on this page">
        <DataTable columns={[{ key: 'k', label: 'Kind' }, { key: 'w', label: 'What it is' }]} rows={[
          { k: <EvidenceBadge type="model" />, w: 'Actual trained model predictions: none exist in this project.' },
          { k: <span className="badge">Baseline forecast</span>, w: 'Persistence (same as the previous day) and moving average. Simple statistical rules, labelled as baselines.' },
          { k: <EvidenceBadge type="rule_based" />, w: 'Provisional rainfall indicator from fixed thresholds. Not validated, not an official warning.' },
          { k: <EvidenceBadge type="live" />, w: 'Provider forecast from Open-Meteo, shown separately under Live Monitoring.' },
        ]} />
      </Panel>
      <Panel title="Baseline rainfall predictions" evidence="derived" actions={<Chips label="Moving-average window" value={win} onChange={setWin} options={WINDOWS.map((w) => ({ id: w, label: `${w}-day window` }))} />}>
        {!target ? <QueryBoundary query={info}>{() => null}</QueryBoundary> : (
          <div className="grid half">
            <div>
              <h4>Persistence baseline</h4>
              <QueryBoundary query={persistence}>{(r) => r.success ? (
                <><p className="stat-value num">{fmtMm(r.prediction_mm)}</p><p className="small muted">Prediction for {fmtDate(r.target_date)} = observed rainfall on {fmtDate(r.input_date)}. Provisional indicator: <strong>{level(concernP.data)}</strong>.</p></>
              ) : <UnavailableState compact title="Not estimable" reason={r.error ?? 'The previous day is missing from the record.'} />}</QueryBoundary>
            </div>
            <div>
              <h4>{win}-day moving average</h4>
              <QueryBoundary query={moving}>{(r) => r.success ? (
                <><p className="stat-value num">{fmtMm(r.prediction_mm)}</p><p className="small muted">Mean of {fmtDate(r.input_date_range.start)} to {fmtDate(r.input_date_range.end)}. Provisional indicator: <strong>{level(concernM.data)}</strong>.</p></>
              ) : <UnavailableState compact title="Not estimable" reason={r.error ?? 'The window contains missing days, so no average is computed.'} />}</QueryBoundary>
            </div>
          </div>
        )}
        <p className="panel-note">Source: {persistence.data?.data_provenance?.source ?? 'Open-Meteo reanalysis'}. {persistence.data?.limitations?.join(' ')}</p>
      </Panel>
    </div>
  )
}

export function ModelEvaluation() {
  const cmp = useQuery('pred:eval', (s) => api.prediction.evaluationComparison(s), { staleMs: 60 * 60_000 })
  const models = useQuery('pred:models', (s) => api.prediction.models(s), { staleMs: 60 * 60_000 })
  return (
    <div className="stack">
      <Panel title="Baseline evaluation on held-out days" evidence="derived">
        <QueryBoundary query={cmp}>{(r) => (
          <>
            <DataTable columns={[{ key: 'm', label: 'Model' }, { key: 'mae', label: 'MAE (mm)', numeric: true }, { key: 'rmse', label: 'RMSE (mm)', numeric: true }]}
              rows={Object.entries(r.comparison).map(([name, v]) => ({ m: name === r.better_model ? <strong>{name} (lower error)</strong> : name, mae: fmtNumber(v.mae_mm, 2), rmse: fmtNumber(v.rmse_mm, 2) }))} />
            <p className="panel-note">Evaluated {fmtDate(r.evaluation_period.start)} to {fmtDate(r.evaluation_period.end)}. {r.limitations.join(' ')}</p>
          </>
        )}</QueryBoundary>
      </Panel>
      <Panel title="Data and models">
        <QueryBoundary query={models}>{(m) => (
          <>
            <dl className="kv"><dt>Dataset</dt><dd>{m.data_used.dataset}</dd><dt>Time range</dt><dd>{m.data_used.time_range}</dd><dt>Days present</dt><dd className="num">{m.data_used.total_days}</dd>
              <dt>Train / test split</dt><dd>Train to {fmtDate(m.train_test_split.train_end)}; test {fmtDate(m.train_test_split.test_start)} to {fmtDate(m.train_test_split.test_end)}</dd></dl>
            <p className="small muted">Evaluation always uses the original 2022 to 2024 test window, regardless of newer data. {m.limitations.join(' ')}</p>
          </>
        )}</QueryBoundary>
      </Panel>
    </div>
  )
}

/** Short 7-day outlook for the Overview page. */
export function OutlookChart() {
  const q = useWeatherForecast(16)
  const points = useMemo(() => {
    const d = q.data?.data?.daily
    return d ? d.time.slice(0, 7).map((t, i) => ({ x: t, y: d.precipitation_sum[i] })) : []
  }, [q.data])
  if (q.data === undefined) return <Panel title="Next 7 days: forecast rainfall" evidence="live"><QueryBoundary query={q}>{() => null}</QueryBoundary></Panel>
  if (!q.data.success || !points.length) return <UnavailableState title="Live forecast unavailable" reason={q.data.error ?? 'The forecast feed returned no data.'} enableWith="Check the backend's network connection and try again." />
  return (
    <ChartCard title="Next 7 days: forecast rainfall" evidence="live" unit="mm" ariaLabel="Seven day forecast rainfall" series={[{ name: 'Forecast rainfall', color: '#4B8FE8', kind: 'bar', points }]} thresholds={PROVISIONAL_THRESHOLDS} maxTicks={7}
      note="Provider forecast. Threshold lines are provisional indicators, not official warnings." />
  )
}


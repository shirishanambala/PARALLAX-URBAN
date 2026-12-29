import { useMemo, useState } from 'react'
import type { ReactNode } from 'react'
import { Button, DataTable, Panel } from '../ui/kit'
import type { EvidenceType } from '../../api/types'

export interface ChartPoint { x: string; y: number | null }
export interface ChartSeries { name: string; color: string; kind: 'bar' | 'line'; points: ChartPoint[]; dashed?: boolean }
export interface ChartThreshold { value: number; label: string; color: string }
export interface ChartMarker { x: string; label: string }

const W = 800
const M = { left: 48, right: 14, top: 14, bottom: 28 }

const toMs = (x: string): number => Date.parse(x.length <= 10 ? `${x}T00:00:00Z` : x)

function niceCeil(v: number): number {
  if (v <= 0) return 1
  const pow = 10 ** Math.floor(Math.log10(v))
  const n = v / pow
  const step = n <= 1 ? 1 : n <= 2 ? 2 : n <= 2.5 ? 2.5 : n <= 5 ? 5 : 10
  return step * pow
}

const fmtTick = (ms: number, spanDays: number): string => {
  const d = new Date(ms)
  if (spanDays > 400) return d.toLocaleDateString('en-IN', { month: 'short', year: '2-digit', timeZone: 'UTC' })
  if (spanDays > 40) return d.toLocaleDateString('en-IN', { month: 'short', day: 'numeric', timeZone: 'UTC' })
  return d.toLocaleDateString('en-IN', { day: 'numeric', month: 'short', timeZone: 'UTC' })
}

interface TimeSeriesProps {
  series: ChartSeries[]
  unit: string
  ariaLabel: string
  height?: number
  thresholds?: ChartThreshold[]
  markers?: ChartMarker[]
  maxTicks?: number
  yMin?: number
}

/** Accessible SVG time-series chart: bars and lines, threshold lines, event markers, hover values. */
export function TimeSeriesChart({ series, unit, ariaLabel, height = 260, thresholds = [], markers = [], maxTicks = 6, yMin = 0 }: TimeSeriesProps) {
  const [hover, setHover] = useState<{ x: number; ms: number } | null>(null)
  const geo = useMemo(() => {
    const all = series.flatMap((s) => s.points.filter((p) => p.y !== null).map((p) => ({ ms: toMs(p.x), y: p.y as number })))
    if (!all.length) return null
    const msValues = [...new Set(all.map((p) => p.ms))].sort((a, b) => a - b)
    const minX = msValues[0]
    const maxX = msValues[msValues.length - 1]
    const steps = msValues.slice(1).map((v, i) => v - msValues[i]).sort((a, b) => a - b)
    const step = steps.length ? steps[Math.floor(steps.length / 2)] : 86_400_000
    const dataMax = Math.max(...all.map((p) => p.y))
    const visibleThresholds = thresholds.filter((t) => t.value <= Math.max(dataMax * 1.6, 1))
    const yMax = niceCeil(Math.max(dataMax * 1.05, ...visibleThresholds.map((t) => t.value * 1.02), 1))
    const spanMs = Math.max(maxX - minX, step)
    const pad = step / 2
    return { minX: minX - pad, maxX: maxX + pad, spanMs: spanMs + step, step, yMax, hiddenThresholds: thresholds.filter((t) => !visibleThresholds.includes(t)), msValues }
  }, [series, thresholds])

  if (!geo) return <div className="state">No values to plot.</div>

  const iw = W - M.left - M.right
  const ih = height - M.top - M.bottom
  const sx = (ms: number) => M.left + ((ms - geo.minX) / (geo.maxX - geo.minX)) * iw
  const sy = (v: number) => M.top + ih - ((v - yMin) / (geo.yMax - yMin)) * ih
  const barW = Math.max(1.2, Math.min(28, (iw * geo.step) / (geo.maxX - geo.minX) * 0.72))
  const spanDays = (geo.maxX - geo.minX) / 86_400_000
  const ticks = Array.from({ length: maxTicks }, (_, i) => geo.minX + ((geo.maxX - geo.minX) * i) / (maxTicks - 1))
  const yTicks = Array.from({ length: 5 }, (_, i) => yMin + ((geo.yMax - yMin) * i) / 4)

  function onMove(e: React.PointerEvent<SVGSVGElement>) {
    const box = e.currentTarget.getBoundingClientRect()
    const px = ((e.clientX - box.left) / box.width) * W
    const ms = geo!.minX + ((px - M.left) / iw) * (geo!.maxX - geo!.minX)
    const nearest = geo!.msValues.reduce((best, v) => (Math.abs(v - ms) < Math.abs(best - ms) ? v : best), geo!.msValues[0])
    setHover({ x: sx(nearest), ms: nearest })
  }

  const hoverRows = hover ? series.map((s) => ({ s, p: s.points.find((p) => toMs(p.x) === hover.ms) })).filter((r) => r.p && r.p.y !== null) : []

  return (
    <div className="chart" style={{ position: 'relative' }}>
      <svg viewBox={`0 0 ${W} ${height}`} role="img" aria-label={ariaLabel} onPointerMove={onMove} onPointerLeave={() => setHover(null)}>
        <g className="grid">{yTicks.map((t) => <line key={t} x1={M.left} x2={W - M.right} y1={sy(t)} y2={sy(t)} />)}</g>
        <g className="axis">
          {yTicks.map((t) => <text key={t} x={M.left - 8} y={sy(t) + 4} textAnchor="end">{Math.round(t * 10) / 10}</text>)}
          {ticks.map((t, i) => <text key={i} x={sx(t)} y={height - 8} textAnchor={i === 0 ? 'start' : i === ticks.length - 1 ? 'end' : 'middle'}>{fmtTick(t, spanDays)}</text>)}
          <text x={M.left} y={M.top - 3} textAnchor="start">{unit}</text>
        </g>
        {thresholds.filter((t) => !geo.hiddenThresholds.includes(t)).map((t) => (
          <g key={t.label}>
            <line x1={M.left} x2={W - M.right} y1={sy(t.value)} y2={sy(t.value)} stroke={t.color} strokeWidth={1.5} strokeDasharray="6 4" />
            <text x={W - M.right - 2} y={sy(t.value) - 4} textAnchor="end" fontSize="11" fill={t.color} fontWeight="600">{t.label}</text>
          </g>
        ))}
        {markers.filter((m) => toMs(m.x) >= geo.minX && toMs(m.x) <= geo.maxX).map((m) => (
          <g key={m.x + m.label}>
            <title>{m.label}</title>
            <line x1={sx(toMs(m.x))} x2={sx(toMs(m.x))} y1={M.top} y2={M.top + ih} stroke="#0B1530" strokeWidth={1.5} strokeDasharray="2 3" />
            <path d={`M${sx(toMs(m.x)) - 5} ${M.top} h10 l-5 8 z`} fill="#0B1530" />
          </g>
        ))}
        {series.map((s) => s.kind === 'bar' ? (
          <g key={s.name} fill={s.color}>
            {s.points.filter((p) => p.y !== null).map((p) => {
              const y = sy(p.y as number)
              return <rect key={p.x} x={sx(toMs(p.x)) - barW / 2} y={y} width={barW} height={Math.max(0, sy(yMin) - y)} rx={Math.min(3, barW / 2)} />
            })}
          </g>
        ) : (
          <path key={s.name} d={linePath(s.points, sx, sy, geo.step)} fill="none" stroke={s.color} strokeWidth={2.4} strokeLinejoin="round" strokeLinecap="round" strokeDasharray={s.dashed ? '7 5' : undefined} />
        ))}
        {hover && <line x1={hover.x} x2={hover.x} y1={M.top} y2={M.top + ih} stroke="#0B1530" strokeOpacity={0.35} />}
      </svg>
      {hover && hoverRows.length > 0 && (
        <div className="chart-tip" style={{ left: `${(hover.x / W) * 100}%`, top: 10 }}>
          <strong>{new Date(hover.ms).toLocaleDateString('en-IN', { day: '2-digit', month: 'short', year: 'numeric', timeZone: 'UTC' })}</strong>
          {hoverRows.map(({ s, p }) => <div key={s.name}>{s.name}: {p!.y} {unit}</div>)}
        </div>
      )}
      <div className="chart-legend">
        {series.map((s) => <span key={s.name}><i style={{ borderColor: s.color, borderTopStyle: s.dashed ? 'dashed' : 'solid' }} />{s.name}</span>)}
        {markers.length > 0 && <span>▼ documented event</span>}
      </div>
      {geo.hiddenThresholds.length > 0 && (
        <p className="small muted" style={{ marginTop: 6 }}>
          Not reached in this range: {geo.hiddenThresholds.map((t) => t.label).join(', ')}.
        </p>
      )}
    </div>
  )
}

function linePath(points: ChartPoint[], sx: (ms: number) => number, sy: (v: number) => number, step: number): string {
  let d = ''
  let prev: number | null = null
  for (const p of points) {
    if (p.y === null) { prev = null; continue }
    const ms = toMs(p.x)
    const connect = prev !== null && ms - prev <= step * 2.5
    d += `${connect ? 'L' : 'M'}${sx(ms).toFixed(1)} ${sy(p.y).toFixed(1)} `
    prev = ms
  }
  return d
}

interface ChartCardProps extends TimeSeriesProps {
  title: string
  evidence: EvidenceType
  note?: ReactNode
  actions?: ReactNode
  valueFormat?: (n: number) => string
}

/** A chart in a panel, with provenance badge and a table alternative. */
export function ChartCard({ title, evidence, note, actions, valueFormat, ...chart }: ChartCardProps) {
  const [asTable, setAsTable] = useState(false)
  const rows = useMemo(() => {
    const byX = new Map<string, Record<string, ReactNode>>()
    for (const s of chart.series) for (const p of s.points) {
      const row = byX.get(p.x) ?? { x: p.x }
      row[s.name] = p.y === null ? '–' : valueFormat ? valueFormat(p.y) : p.y
      byX.set(p.x, row)
    }
    return [...byX.values()].sort((a, b) => String(a.x).localeCompare(String(b.x)))
  }, [chart.series, valueFormat])
  return (
    <Panel title={title} evidence={evidence} actions={<>{actions}<Button small variant="ghost" onClick={() => setAsTable((v) => !v)} aria-pressed={asTable}>{asTable ? 'View as chart' : 'View as table'}</Button></>} note={note}>
      {asTable ? (
        <div style={{ maxHeight: 320, overflow: 'auto' }}>
          <DataTable caption={chart.ariaLabel} columns={[{ key: 'x', label: 'Date' }, ...chart.series.map((s) => ({ key: s.name, label: `${s.name} (${chart.unit})`, numeric: true }))]} rows={rows} />
        </div>
      ) : <TimeSeriesChart {...chart} />}
    </Panel>
  )
}

export function BarList({ items, unit = '', color = 'var(--blue-500)' }: { items: { label: string; value: number; color?: string }[]; unit?: string; color?: string }) {
  const max = Math.max(...items.map((i) => i.value), 1)
  return (
    <div role="list">
      {items.map((i) => (
        <div className="bar-row" role="listitem" key={i.label}>
          <span>{i.label}</span>
          <span className="bar-track"><span className="bar-fill" style={{ width: `${(i.value / max) * 100}%`, background: i.color ?? color, display: 'block' }} /></span>
          <span className="num">{i.value.toLocaleString('en-IN')}{unit}</span>
        </div>
      ))}
    </div>
  )
}

import type { ReactNode } from 'react'
import { titleCase } from '../../lib/format'

/** Render catalogue-style JSON from the backend faithfully, without assuming field names. */
export function Facts({ data, depth = 0 }: { data: Record<string, unknown>; depth?: number }) {
  const entries = Object.entries(data).filter(([, v]) => v !== null && v !== undefined && v !== '')
  return (
    <dl className="kv">
      {entries.map(([k, v]) => (
        <FactRow key={k} label={titleCase(k)}>{renderValue(v, depth)}</FactRow>
      ))}
    </dl>
  )
}

function FactRow({ label, children }: { label: string; children: ReactNode }) {
  return (<><dt>{label}</dt><dd>{children}</dd></>)
}

function renderValue(v: unknown, depth: number): ReactNode {
  if (typeof v === 'string') return /^https?:\/\//.test(v) ? <a href={v} target="_blank" rel="noreferrer noopener">{v}</a> : v
  if (typeof v === 'number' || typeof v === 'boolean') return String(v)
  if (Array.isArray(v)) {
    if (!v.length) return <span className="muted">None</span>
    return <ul style={{ margin: 0, paddingLeft: 18 }}>{v.map((x, i) => <li key={i}>{typeof x === 'object' && x !== null ? <Facts data={x as Record<string, unknown>} depth={depth + 1} /> : String(x)}</li>)}</ul>
  }
  if (typeof v === 'object' && v !== null) return depth >= 2 ? <span className="muted">(details omitted)</span> : <Facts data={v as Record<string, unknown>} depth={depth + 1} />
  return String(v)
}

interface CatalogueEntry { status?: string; description?: string; note?: string; url?: string; [k: string]: unknown }

/** A source catalogue (name, status, description) as returned by the traffic, parking and flood overview endpoints. */
export function SourceCatalogue({ sources }: { sources: Record<string, CatalogueEntry> }) {
  return (
    <div className="stack" style={{ '--gap': '12px' } as React.CSSProperties}>
      {Object.entries(sources).map(([name, s]) => {
        const status = typeof s.status === 'string' ? s.status : ''
        const unavailable = /unavail|not_avail|restricted|paid|manual/i.test(status)
        const rest = Object.fromEntries(Object.entries(s).filter(([k]) => !['status', 'description'].includes(k)))
        return (
          <div key={name} className="signal">
            <div className="meta"><strong>{titleCase(name)}</strong>{status && <span className={`badge ${unavailable ? 'ev-unavailable' : 'ev-documented'}`}>{titleCase(status)}</span>}</div>
            {typeof s.description === 'string' && <div>{s.description}</div>}
            {Object.keys(rest).length > 0 && <details className="small"><summary>Details</summary><Facts data={rest} depth={1} /></details>}
          </div>
        )
      })}
    </div>
  )
}

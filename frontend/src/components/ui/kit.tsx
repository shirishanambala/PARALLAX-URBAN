import { useEffect, useId, useRef } from 'react'
import type { ButtonHTMLAttributes, ReactNode } from 'react'
import { ApiError } from '../../api/http'
import type { EvidenceType, ReadinessStatus } from '../../api/types'
import type { QueryResult } from '../../data/query'
import { errorMessage } from '../../lib/format'
import { Icon } from './Icon'
import type { IconName } from './Icon'

// ------------------------------------------------------------------ buttons
interface ButtonProps extends ButtonHTMLAttributes<HTMLButtonElement> {
  variant?: 'primary' | 'secondary' | 'ghost'
  small?: boolean
  icon?: IconName
  loading?: boolean
}
export function Button({ variant = 'secondary', small, icon, loading, children, className = '', disabled, ...rest }: ButtonProps) {
  return (
    <button type="button" className={`btn btn-${variant} ${small ? 'btn-small' : ''} ${className}`} disabled={disabled || loading} {...rest}>
      {loading ? <span className="spinner" style={{ width: 16, height: 16, borderWidth: 2 }} aria-hidden="true" /> : icon ? <Icon name={icon} size={small ? 15 : 17} /> : null}
      {children}
    </button>
  )
}

// ------------------------------------------------------------------- badges
const EVIDENCE: Record<EvidenceType | 'unavailable', { label: string; icon: IconName }> = {
  live: { label: 'Live', icon: 'pulse' },
  documented: { label: 'Documented', icon: 'book' },
  derived: { label: 'Derived', icon: 'func' },
  rule_based: { label: 'Rule-based', icon: 'gear' },
  manual: { label: 'Manual', icon: 'hand' },
  model: { label: 'Model', icon: 'gear' },
  unavailable: { label: 'Unavailable', icon: 'ban' },
}
export function EvidenceBadge({ type }: { type: EvidenceType | 'unavailable' | null | undefined }) {
  const key = type ?? 'unavailable'
  const meta = EVIDENCE[key]
  return (
    <span className={`badge ev-${key}`} title={`Evidence type: ${meta.label}`}>
      <Icon name={meta.icon} size={13} />
      {meta.label}
    </span>
  )
}

export function SeverityBadge({ level }: { level: 'info' | 'watch' | 'warning' | 'critical' }) {
  const icons: Record<string, IconName> = { info: 'info', watch: 'diamond', warning: 'triangle', critical: 'octagon' }
  return (
    <span className={`badge sev-${level}`}>
      <Icon name={icons[level]} size={13} />
      {level[0].toUpperCase() + level.slice(1)}
    </span>
  )
}

const READINESS_LABEL: Record<ReadinessStatus, string> = { ready: 'Ready', partial: 'Partial', unavailable: 'Unavailable', not_applicable: 'Not applicable' }
export function StatusBadge({ status }: { status: ReadinessStatus }) {
  return <span className={`badge st-${status}`}>{READINESS_LABEL[status]}</span>
}

// ------------------------------------------------------------------- panels
interface PanelProps {
  title?: ReactNode
  evidence?: EvidenceType | 'unavailable' | null
  actions?: ReactNode
  quiet?: boolean
  className?: string
  children: ReactNode
  note?: ReactNode
}
export function Panel({ title, evidence, actions, quiet, className = '', children, note }: PanelProps) {
  return (
    <section className={`panel ${quiet ? 'panel-quiet' : ''} ${className}`}>
      {(title || evidence !== undefined || actions) && (
        <header className="panel-head">
          {title ? <h3>{title}</h3> : <span className="grow" />}
          {evidence !== undefined && <EvidenceBadge type={evidence} />}
          {actions}
        </header>
      )}
      {children}
      {note && <p className="panel-note">{note}</p>}
    </section>
  )
}

export function StatStrip({ children }: { children: ReactNode }) {
  return <div className="stat-strip">{children}</div>
}

interface StatProps { label: string; value?: ReactNode; unit?: string; sub?: ReactNode; evidence?: EvidenceType | null; unavailable?: string }
export function Stat({ label, value, unit, sub, evidence, unavailable }: StatProps) {
  return (
    <div className={`stat ${unavailable ? 'stat-unavailable' : ''}`}>
      <div className="stat-label">{label}{evidence && !unavailable && <EvidenceBadge type={evidence} />}</div>
      <div className="stat-value">
        {unavailable ? <>{unavailable}</> : <>{value}{unit && <small>{unit}</small>}</>}
      </div>
      {unavailable ? <div className="stat-sub"><EvidenceBadge type="unavailable" /></div> : sub && <div className="stat-sub">{sub}</div>}
    </div>
  )
}

// ----------------------------------------------------- honest empty states
interface UnavailableProps {
  title: string
  reason?: ReactNode
  missing?: ReactNode
  enableWith?: ReactNode
  sources?: ReactNode
  compact?: boolean
}
/** Used wherever verified data does not exist. It never contains a chart or a number. */
export function UnavailableState({ title, reason, missing, enableWith, sources, compact }: UnavailableProps) {
  return (
    <div className={`unavailable ${compact ? 'compact' : ''}`} role="note">
      <Icon name="ban" size={compact ? 20 : 26} />
      <div className="grow">
        <h4>{title}</h4>
        {reason && <p className="small muted" style={{ margin: 0 }}>{reason}</p>}
        {(missing || enableWith || sources) && (
          <dl>
            {missing && (<><dt>What is missing</dt><dd>{missing}</dd></>)}
            {enableWith && (<><dt>What would enable it</dt><dd>{enableWith}</dd></>)}
            {sources && (<><dt>Sources</dt><dd>{sources}</dd></>)}
          </dl>
        )}
      </div>
    </div>
  )
}

export function Notice({ tone = 'info', children, title }: { tone?: 'info' | 'warn' | 'error' | 'rule'; children: ReactNode; title?: string }) {
  const icon: IconName = tone === 'error' ? 'octagon' : tone === 'warn' ? 'triangle' : tone === 'rule' ? 'gear' : 'info'
  return (
    <div className={`notice ${tone === 'info' ? '' : `notice-${tone}`}`} role={tone === 'error' ? 'alert' : 'note'}>
      <Icon name={icon} size={18} />
      <div>{title && <strong>{title} </strong>}{children}</div>
    </div>
  )
}

export function Loading({ label = 'Loading…' }: { label?: string }) {
  return <div className="state" role="status"><span className="spinner" aria-hidden="true" /> <span style={{ marginLeft: 10 }}>{label}</span></div>
}

export function ErrorState({ error, onRetry, title }: { error: unknown; onRetry?: () => void; title?: string }) {
  const forbidden = error instanceof ApiError && error.status === 403
  return (
    <div className="state" role="alert">
      <p style={{ color: 'var(--ink-900)', fontWeight: 600, marginBottom: 4 }}>{title ?? (forbidden ? 'Not permitted' : 'This data could not be loaded')}</p>
      <p className="small">{errorMessage(error)}</p>
      {onRetry && !forbidden && <Button small icon="refresh" onClick={onRetry}>Try again</Button>}
    </div>
  )
}

export function Empty({ children }: { children: ReactNode }) {
  return <div className="state">{children}</div>
}

/** Renders loading, error (with retry) or the data. A failed refresh keeps the last good data and says so. */
export function QueryBoundary<T>({ query, children, label }: { query: QueryResult<T>; children: (data: T) => ReactNode; label?: string }) {
  if (query.data === undefined) {
    if (query.status === 'error') return <ErrorState error={query.error} onRetry={query.refetch} />
    return <Loading label={label} />
  }
  return (
    <>
      {query.error && <Notice tone="warn">The latest refresh failed ({errorMessage(query.error)}). Showing the last data received.</Notice>}
      {children(query.data)}
    </>
  )
}

// -------------------------------------------------------------- tabs / chips
export function Tabs<T extends string>({ tabs, value, onChange, label }: { tabs: { id: T; label: string }[]; value: T; onChange: (v: T) => void; label: string }) {
  return (
    <div className="tabs" role="tablist" aria-label={label}>
      {tabs.map((t) => (
        <button key={t.id} role="tab" type="button" className="tab" aria-selected={t.id === value} onClick={() => onChange(t.id)}>{t.label}</button>
      ))}
    </div>
  )
}

export function Chips<T extends string | number>({ options, value, onChange, label }: { options: { id: T; label: string }[]; value: T | null; onChange: (v: T) => void; label: string }) {
  return (
    <div className="chips" role="group" aria-label={label}>
      {options.map((o) => (
        <button key={String(o.id)} type="button" className="chip" aria-pressed={o.id === value} onClick={() => onChange(o.id)}>{o.label}</button>
      ))}
    </div>
  )
}

// ------------------------------------------------------------------- drawer
export function Drawer({ open, onClose, title, children }: { open: boolean; onClose: () => void; title: string; children: ReactNode }) {
  const ref = useRef<HTMLDivElement>(null)
  const titleId = useId()
  useEffect(() => {
    if (!open) return
    const previous = document.activeElement as HTMLElement | null
    ref.current?.focus()
    const onKey = (e: KeyboardEvent) => { if (e.key === 'Escape') onClose() }
    window.addEventListener('keydown', onKey)
    return () => { window.removeEventListener('keydown', onKey); previous?.focus() }
  }, [open, onClose])
  if (!open) return null
  return (
    <>
      <div className="drawer-backdrop" onClick={onClose} />
      <div className="drawer" role="dialog" aria-modal="true" aria-labelledby={titleId} tabIndex={-1} ref={ref}>
        <div className="row spread" style={{ marginBottom: 14 }}>
          <h3 id={titleId}>{title}</h3>
          <Button variant="ghost" small icon="x" onClick={onClose} aria-label="Close">Close</Button>
        </div>
        {children}
      </div>
    </>
  )
}

// -------------------------------------------------------------------- table
export function DataTable({ columns, rows, caption }: { columns: { key: string; label: string; numeric?: boolean }[]; rows: Record<string, ReactNode>[]; caption?: string }) {
  return (
    <div className="table-wrap">
      <table className="table">
        {caption && <caption className="sr-only">{caption}</caption>}
        <thead><tr>{columns.map((c) => <th key={c.key} className={c.numeric ? 'r' : ''} scope="col">{c.label}</th>)}</tr></thead>
        <tbody>
          {rows.map((r, i) => <tr key={i}>{columns.map((c) => <td key={c.key} className={c.numeric ? 'r' : ''}>{r[c.key]}</td>)}</tr>)}
        </tbody>
      </table>
    </div>
  )
}

export function Field({ label, error, help, children, htmlFor }: { label: string; error?: string | null; help?: ReactNode; children: ReactNode; htmlFor?: string }) {
  return (
    <div className="field">
      <label htmlFor={htmlFor}>{label}</label>
      {children}
      {error ? <div className="field-error" role="alert"><Icon name="octagon" size={15} />{error}</div> : help ? <div className="field-help">{help}</div> : null}
    </div>
  )
}

export function SourcesList({ items }: { items: { label: string; evidence: EvidenceType | 'unavailable'; detail?: ReactNode }[] }) {
  return (
    <ul style={{ listStyle: 'none', padding: 0, margin: 0 }} className="stack">
      {items.map((s, i) => (
        <li key={i}><div className="row"><EvidenceBadge type={s.evidence} /><strong>{s.label}</strong></div>{s.detail && <div className="small muted" style={{ marginTop: 4 }}>{s.detail}</div>}</li>
      ))}
    </ul>
  )
}

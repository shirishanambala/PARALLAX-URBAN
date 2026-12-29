import type { ReactNode } from 'react'
import { Icon } from './Icon'

export type Tone = 'ok' | 'warn' | 'bad' | 'info' | 'neutral'

export function statusTone(status: string | undefined): Tone {
  const s = (status ?? '').toLowerCase()
  if (/(available|operational|healthy|verified|active|ok|completed|ready)/.test(s) && !/(un|not)/.test(s)) return 'ok'
  if (/(unavailable|failed|error|missing|none|not_)/.test(s)) return 'bad'
  if (/(partial|limited|manual|static|unverified|upcoming|pending|hypothetical|restricted)/.test(s)) return 'warn'
  return 'neutral'
}

export function Badge({ tone = 'neutral', children }: { tone?: Tone; children: ReactNode }) {
  return <span className={`badge badge-${tone}`}>{children}</span>
}

export function Card({
  title,
  action,
  children,
  className = '',
  flush = false,
}: {
  title?: ReactNode
  action?: ReactNode
  children: ReactNode
  className?: string
  flush?: boolean
}) {
  return (
    <section className={`card ${className}`}>
      {(title || action) && (
        <header className="card-head">
          <h3>{title}</h3>
          {action}
        </header>
      )}
      <div className={flush ? 'card-body flush' : 'card-body'}>{children}</div>
    </section>
  )
}

export function Stat({
  label,
  value,
  unit,
  hint,
  tone,
}: {
  label: string
  value: ReactNode
  unit?: string
  hint?: ReactNode
  tone?: Tone
}) {
  return (
    <div className="stat">
      <div className="stat-label">{label}</div>
      <div className="stat-value">
        {value}
        {unit && <span className="stat-unit">{unit}</span>}
      </div>
      {hint && <div className={`stat-hint ${tone ? `tone-${tone}` : ''}`}>{hint}</div>}
    </div>
  )
}

export function Spinner() {
  return <span className="spinner" role="status" aria-label="Loading" />
}

export function Loading({ label = 'Loading data…' }: { label?: string }) {
  return (
    <div className="loading">
      <Spinner />
      <span>{label}</span>
    </div>
  )
}

export function ErrorState({
  title = 'Could not load data',
  message,
  onRetry,
}: {
  title?: string
  message: string
  onRetry?: () => void
}) {
  return (
    <div className="error-state" role="alert">
      <strong>{title}</strong>
      <p>{message}</p>
      {onRetry && (
        <button className="btn" onClick={onRetry}>
          Try again
        </button>
      )}
    </div>
  )
}

export function PageHeader({
  title,
  subtitle,
  onRefresh,
  children,
}: {
  title: string
  subtitle?: string
  onRefresh?: () => void
  children?: ReactNode
}) {
  return (
    <div className="page-header">
      <div>
        <h1>{title}</h1>
        {subtitle && <p>{subtitle}</p>}
      </div>
      <div className="page-header-actions">
        {children}
        {onRefresh && (
          <button className="btn" onClick={onRefresh}>
            <Icon name="refresh" size={15} /> Refresh
          </button>
        )}
      </div>
    </div>
  )
}

export function Tabs<T extends string>({
  tabs,
  value,
  onChange,
}: {
  tabs: { id: T; label: string }[]
  value: T
  onChange: (id: T) => void
}) {
  return (
    <div className="tabs" role="tablist">
      {tabs.map((t) => (
        <button
          key={t.id}
          role="tab"
          aria-selected={value === t.id}
          className={value === t.id ? 'tab active' : 'tab'}
          onClick={() => onChange(t.id)}
        >
          {t.label}
        </button>
      ))}
    </div>
  )
}

export function Notice({ tone = 'info', title, children }: { tone?: Tone; title?: string; children: ReactNode }) {
  return (
    <div className={`notice notice-${tone}`}>
      {title && <strong>{title}</strong>}
      <div>{children}</div>
    </div>
  )
}

export function BulletList({ items }: { items: string[] }) {
  if (!items.length) return <p className="muted">None reported.</p>
  return (
    <ul className="bullets">
      {items.map((x, i) => (
        <li key={i}>{x}</li>
      ))}
    </ul>
  )
}

export function KeyValue({ rows }: { rows: [string, ReactNode][] }) {
  return (
    <dl className="kv">
      {rows.map(([k, v]) => (
        <div key={k}>
          <dt>{k}</dt>
          <dd>{v}</dd>
        </div>
      ))}
    </dl>
  )
}

/** Honest placeholder for functionality that has no implementation or data yet. */
export function DevPlaceholder({
  title,
  message,
  needs,
}: {
  title: string
  message: string
  needs?: string[]
}) {
  return (
    <div className="placeholder">
      <Badge tone="warn">Not implemented</Badge>
      <h3>{title}</h3>
      <p>{message}</p>
      {needs && needs.length > 0 && (
        <>
          <h4>What this needs</h4>
          <BulletList items={needs} />
        </>
      )}
    </div>
  )
}

export function BarChart({
  values,
  labels,
  unit,
}: {
  values: number[]
  labels: string[]
  unit: string
}) {
  const max = Math.max(...values, 1)
  return (
    <div className="bars" role="img" aria-label={`Bar chart in ${unit}`}>
      {values.map((v, i) => (
        <div className="bar-col" key={i}>
          <span className="bar-val">{v}</span>
          <div className="bar-track">
            <div className="bar-fill" style={{ height: `${(v / max) * 100}%` }} />
          </div>
          <span className="bar-label">{labels[i]}</span>
        </div>
      ))}
    </div>
  )
}

export function Disclaimer({ children }: { children: ReactNode }) {
  return (
    <Notice tone="warn" title="Data limitations">
      {children}
    </Notice>
  )
}

/** Renders a hook result: loading, error, or children(data). */
export function Async<T>({
  state,
  label,
  children,
}: {
  state: { data: T | null; loading: boolean; error: string | null; reload: () => void }
  label?: string
  children: (data: T) => ReactNode
}) {
  if (state.loading && !state.data) return <Loading label={label} />
  if (state.error) return <ErrorState message={state.error} onRetry={state.reload} />
  if (!state.data) return null
  return <>{children(state.data)}</>
}

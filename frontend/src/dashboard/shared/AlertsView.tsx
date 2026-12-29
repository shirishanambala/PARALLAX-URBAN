import { useState } from 'react'
import { api } from '../../api/endpoints'
import type { AlertItem } from '../../api/types'
import { Button, Chips, EvidenceBadge, Notice, Panel, QueryBoundary } from '../../components/ui/kit'
import { Icon } from '../../components/ui/Icon'
import { useQuery } from '../../data/query'
import { errorMessage, fmtDate, titleCase } from '../../lib/format'
import { Link } from '../../router/router'
import { useDashboard } from '../context'

type Filter = 'all' | 'provisional_indicator' | 'event_advisory' | 'data_notice'
const KIND_LABEL: Record<AlertItem['kind'], string> = { provisional_indicator: 'Provisional indicator', event_advisory: 'Event advisory', data_notice: 'Data notice' }

function KindBadge({ kind }: { kind: AlertItem['kind'] }) {
  const icon = kind === 'provisional_indicator' ? 'diamond' : kind === 'event_advisory' ? 'info' : 'ban'
  return <span className={`badge ${kind === 'provisional_indicator' ? 'sev-watch' : kind === 'event_advisory' ? 'sev-info' : 'ev-unavailable'}`}><Icon name={icon} size={13} />{KIND_LABEL[kind]}</span>
}

function AlertDetail({ alert, onAck }: { alert: AlertItem; onAck: () => Promise<void> }) {
  const { manager } = useDashboard()
  const [busy, setBusy] = useState(false)
  const [err, setErr] = useState<string | null>(null)
  const ack = alert.acknowledgement
  async function acknowledge() {
    setBusy(true); setErr(null)
    try { await onAck() } catch (e) { setErr(errorMessage(e)) } finally { setBusy(false) }
  }
  return (
    <Panel title={alert.title} actions={<KindBadge kind={alert.kind} />}>
      <p>{alert.message}</p>
      {alert.kind === 'provisional_indicator' && <Notice tone="warn" title="Not an official warning.">{alert.disclaimer}</Notice>}
      <dl className="kv" style={{ margin: '14px 0' }}>
        <dt>Alert source</dt><dd>{alert.source || 'Not recorded'}</dd>
        <dt>Affected location</dt><dd>{alert.location?.name ?? 'Study area'}</dd>
        <dt>Severity</dt><dd>{alert.severity ?? <span className="muted">Not assigned{alert.kind === 'provisional_indicator' ? ': thresholds are provisional' : ''}{alert.indicator_level ? `. Provisional indicator level: ${alert.indicator_level}` : ''}</span>}</dd>
        <dt>Triggered</dt><dd>{fmtDate(alert.triggered_at, true)}</dd>
        <dt>Rule</dt><dd>{alert.rule_id}</dd>
        <dt>Triggering evidence</dt>
        <dd>{alert.evidence && Object.keys(alert.evidence).length ? (
          <ul style={{ margin: 0, paddingLeft: 18 }}>{Object.entries(alert.evidence).map(([k, v]) => <li key={k}>{titleCase(k)}: <strong className="num">{String(v)}</strong></li>)}</ul>
        ) : <span className="muted">None recorded</span>}</dd>
        <dt>Acknowledgement</dt>
        <dd>{ack?.acknowledged ? <>Acknowledged by {ack.by}{ack.at ? ` on ${fmtDate(ack.at * 1000, true)}` : ''}</> : alert.context_only ? <span className="muted">Context from another module: acknowledged by that manager</span> : <>Not acknowledged</>}</dd>
      </dl>
      {alert.limitations && alert.limitations.length > 0 && (<><h4 style={{ marginBottom: 6 }}>Limitations</h4><ul style={{ marginTop: 0 }}>{alert.limitations.map((l) => <li key={l}>{l}</li>)}</ul></>)}
      {err && <Notice tone="error">{err}</Notice>}
      <div className="row">
        {!alert.context_only && !ack?.acknowledged && <Button variant="primary" small loading={busy} onClick={() => void acknowledge()}>Acknowledge</Button>}
        {!alert.context_only && <Link className="btn btn-secondary btn-small" to={`/dashboard/${manager}/ai-explanation?item=alert:${encodeURIComponent(alert.id)}`}>Why this alert</Link>}
      </div>
    </Panel>
  )
}

export function AlertsView() {
  const q = useQuery('alerts:list', (s) => api.alerts.list(s), { staleMs: 60_000, refetchIntervalMs: 10 * 60_000 })
  const [filter, setFilter] = useState<Filter>('all')
  const [selected, setSelected] = useState<string | null>(null)
  return (
    <QueryBoundary query={q}>
      {(data) => {
        const items = data.alerts.filter((a) => filter === 'all' || a.kind === filter)
        const current = items.find((a) => a.id === selected) ?? items[0]
        return (
          <div className="stack">
            <Notice tone="warn" title="Provisional thresholds.">{data.note} Alerts are re-evaluated from current data each time this page loads; they are not stored.</Notice>
            <Chips<Filter> label="Filter alerts" value={filter} onChange={setFilter} options={[
              { id: 'all', label: `All (${data.alerts.length})` }, { id: 'provisional_indicator', label: 'Indicators' },
              { id: 'event_advisory', label: 'Event advisories' }, { id: 'data_notice', label: 'Data notices' }]} />
            {items.length === 0 ? (
              <Panel><p style={{ margin: 0 }}>No rule triggered at {fmtDate(data.generated_at, true)}.</p>
                <p className="small muted">Rules evaluated: {data.rules_evaluated.join(', ')}. No rule triggered does not mean conditions are safe: only these rules, on the data available, were checked.</p></Panel>
            ) : (
              <div className="alert-layout">
                <div role="list" aria-label="Alerts">
                  {items.map((a) => (
                    <button key={a.id} type="button" role="listitem" className={`alert-item k-${a.kind}`} aria-current={a.id === current?.id} onClick={() => setSelected(a.id)}>
                      <div className="row" style={{ gap: 8 }}><KindBadge kind={a.kind} />{a.context_only && <span className="badge">Context</span>}{a.acknowledgement?.acknowledged && <span className="badge st-ready"><Icon name="check" size={12} />Acknowledged</span>}</div>
                      <div style={{ fontWeight: 600, marginTop: 6 }}>{a.title}</div>
                      <div className="small muted">{fmtDate(a.triggered_at, true)}</div>
                    </button>
                  ))}
                </div>
                {current && <AlertDetail key={current.id} alert={current} onAck={async () => { await api.alerts.acknowledge(current.id); q.refetch() }} />}
              </div>
            )}
            <p className="small muted">Evidence types on this page: <EvidenceBadge type="rule_based" /> rules over <EvidenceBadge type="live" /> forecasts and <EvidenceBadge type="documented" /> records.</p>
          </div>
        )
      }}
    </QueryBoundary>
  )
}

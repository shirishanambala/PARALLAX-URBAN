import { api } from '../../api/endpoints'
import type { AlertItem, ExplanationStep } from '../../api/types'
import { EvidenceBadge, Notice, Panel, QueryBoundary } from '../../components/ui/kit'
import { RULE_BASED_LABEL } from '../../config/app'
import { useQuery } from '../../data/query'
import { fmtDate, titleCase } from '../../lib/format'
import { Link, navigate, useLocation } from '../../router/router'
import { useDashboard } from '../context'

function Steps({ steps }: { steps: ExplanationStep[] }) {
  return (
    <ol className="steps">
      {steps.map((s, i) => (
        <li key={i}>
          <div className="row" style={{ gap: 8 }}><strong className="grow">{s.title}</strong>{s.evidence_type && <EvidenceBadge type={s.evidence_type} />}{s.status === 'not_estimable' && <EvidenceBadge type="unavailable" />}</div>
          <p style={{ margin: '4px 0' }}>{s.outcome}</p>
          {s.how && <p className="small muted" style={{ margin: 0 }}><strong>How:</strong> {s.how}</p>}
          {s.data_window && <p className="small muted" style={{ margin: 0 }}><strong>Data window:</strong> {s.data_window}</p>}
          {s.enable_with && <p className="small muted" style={{ margin: 0 }}><strong>What would enable it:</strong> {s.enable_with}</p>}
          {s.limitations.length > 0 && <ul className="small muted" style={{ margin: '4px 0 0' }}>{s.limitations.map((l) => <li key={l}>{l}</li>)}</ul>}
        </li>
      ))}
    </ol>
  )
}

function alertSteps(a: AlertItem): ExplanationStep[] {
  const evidence = Object.entries(a.evidence ?? {}).map(([k, v]) => `${titleCase(k)}: ${String(v)}`).join('; ')
  return [
    { title: 'What triggered this', outcome: a.message, how: `Rule ${a.rule_id} (${a.kind.replace('_', ' ')}).`, evidence_type: a.kind === 'provisional_indicator' ? 'rule_based' : 'documented', limitations: [], data_window: '' },
    { title: 'Evidence the rule used', outcome: evidence || 'No evidence values were recorded.', how: a.source ? `Source: ${a.source}.` : '', evidence_type: a.kind === 'provisional_indicator' ? 'live' : 'derived', limitations: [], data_window: `Triggered ${fmtDate(a.triggered_at, true)}` },
    { title: 'Why it is not an official warning', outcome: a.disclaimer, how: 'Severity is withheld because the thresholds have not been validated by a domain expert.', evidence_type: null, limitations: a.limitations ?? [], data_window: '' },
  ]
}

export function ExplanationView() {
  const { manager, latest, def } = useDashboard()
  const { search } = useLocation()
  const item = new URLSearchParams(search).get('item') ?? (latest ? 'scenario' : 'readiness')
  const alerts = useQuery('alerts:list', (s) => api.alerts.list(s), { staleMs: 60_000 })
  const readiness = useQuery('intelligence:readiness', (s) => api.intelligence.readiness(s), { staleMs: 5 * 60_000 })
  const choose = (value: string) => navigate(`/dashboard/${manager}/ai-explanation?item=${encodeURIComponent(value)}`, { replace: true })
  const ownAlerts = (alerts.data?.alerts ?? []).filter((a) => !a.context_only)

  const options: { id: string; label: string }[] = [
    ...(latest ? [{ id: 'scenario', label: 'Latest what-if scenario' }] : []),
    ...ownAlerts.map((a) => ({ id: `alert:${a.id}`, label: `Alert: ${a.title}` })),
    { id: 'readiness', label: `Data readiness of the ${def.name.replace(' Manager', '')} module` },
  ]

  return (
    <div className="stack">
      <Notice tone="rule" title={`${RULE_BASED_LABEL}.`}>
        This platform does not use a large language model. Every explanation below is generated from fixed rules, stated thresholds and the data shown, and cites its evidence and limits. If a language-model feature is ever added it will appear as a separate, clearly labelled panel.
      </Notice>
      <div className="grid two" style={{ gridTemplateColumns: 'minmax(0,1fr) minmax(0,2.2fr)' }}>
        <Panel title="Explain a result">
          <div role="listbox" aria-label="Results that can be explained" className="stack" style={{ '--gap': '8px' } as React.CSSProperties}>
            {options.map((o) => (
              <button key={o.id} role="option" aria-selected={o.id === item} type="button" className="chip" aria-pressed={o.id === item} style={{ textAlign: 'left', borderRadius: 10, width: '100%' }} onClick={() => choose(o.id)}>{o.label}</button>
            ))}
          </div>
          {!latest && <p className="panel-note">Run a scenario under <Link to={`/dashboard/${manager}/prediction?tab=scenario`}>Prediction</Link> to explain it here.</p>}
        </Panel>
        <Panel title="Explanation" actions={<span className="badge"><span aria-hidden="true">⚙</span> {RULE_BASED_LABEL}</span>}
          note="Rule-based explanation. No language model was used to write this.">
          {item === 'scenario' && latest && <Steps steps={latest.explanation[latest.viewer.domain] ?? []} />}
          {item === 'scenario' && !latest && <p className="muted">No scenario has been run in this session.</p>}
          {item.startsWith('alert:') && (
            <QueryBoundary query={alerts}>
              {(data) => {
                const a = data.alerts.find((x) => `alert:${x.id}` === item)
                return a ? <Steps steps={alertSteps(a)} /> : <p className="muted">That alert is no longer active. Alerts are re-evaluated from current data.</p>
              }}
            </QueryBoundary>
          )}
          {item === 'readiness' && (
            <QueryBoundary query={readiness}>
              {(m) => {
                const row = m.rows.find((r) => r.is_own)
                if (!row) return <p className="muted">No readiness row for this module.</p>
                const steps: ExplanationStep[] = m.columns.map((c) => {
                  const cell = row.cells[c.key]
                  return { title: c.label, outcome: `${titleCase(cell.status)}. ${cell.detail ?? ''}`.trim(), how: 'Computed from the project files and records, not estimated.', evidence_type: cell.status === 'unavailable' ? null : 'derived', limitations: [], data_window: '', enable_with: cell.enable_with || undefined, status: cell.status === 'unavailable' ? 'not_estimable' : undefined }
                })
                return <Steps steps={steps} />
              }}
            </QueryBoundary>
          )}
        </Panel>
      </div>
    </div>
  )
}

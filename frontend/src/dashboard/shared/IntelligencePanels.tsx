import { useState } from 'react'
import { api } from '../../api/endpoints'
import type { ReadinessMatrix, Signal } from '../../api/types'
import { Button, Drawer, EvidenceBadge, Panel, QueryBoundary, StatusBadge } from '../../components/ui/kit'
import { MANAGERS, isManagerSlug } from '../../config/managers'
import { useQuery } from '../../data/query'
import { fmtDate } from '../../lib/format'
import { Link } from '../../router/router'
import { useDashboard } from '../context'

const moduleLabel = (m: string): string => (isManagerSlug(m) ? MANAGERS[m].name.replace(' Manager', '') : m === 'gis' ? 'GIS' : m[0].toUpperCase() + m.slice(1))

function SignalItem({ signal }: { signal: Signal }) {
  const { manager } = useDashboard()
  const wantsScenario = signal.id === 'next-event' || signal.id === 'hazard-context' || signal.id === 'forecast-rain'
  return (
    <div className="signal">
      <div className="meta">
        {signal.modules.map((m) => <span key={m} className="mod-chip">{moduleLabel(m)}</span>)}
        <EvidenceBadge type={signal.status === 'error' ? 'unavailable' : signal.evidence_type} />
        {!signal.is_own && signal.domain !== 'events' && signal.domain !== 'gis' && <span className="small muted">headline only</span>}
      </div>
      <div>{signal.title}</div>
      <div className="small muted">As of {fmtDate(signal.as_of, true)}</div>
      {wantsScenario && <Link to={`/dashboard/${manager}/prediction?tab=scenario`} className="small">Run a what-if scenario</Link>}
    </div>
  )
}

/** Cross-module insights from the shared engine. Detail only for the manager's own domain. */
export function SignalsPanel() {
  const q = useQuery('intelligence:signals', (s) => api.intelligence.signals(s), { staleMs: 5 * 60_000, refetchIntervalMs: 10 * 60_000 })
  return (
    <Panel title="Signals from other modules" evidence={undefined} actions={<Button small variant="ghost" icon="refresh" onClick={q.refetch} aria-label="Refresh signals">Refresh</Button>}>
      <QueryBoundary query={q}>
        {(data) => (
          <>
            {data.signals.map((s) => <SignalItem key={s.id} signal={s} />)}
            <p className="panel-note">{data.note}</p>
          </>
        )}
      </QueryBoundary>
    </Panel>
  )
}

export function ReadinessTable({ matrix }: { matrix: ReadinessMatrix }) {
  const [open, setOpen] = useState<string | null>(null)
  return (
    <>
      <div className="table-wrap">
        <table className="table matrix">
          <caption className="sr-only">Data readiness by module</caption>
          <thead><tr><th scope="col">Module</th>{matrix.columns.map((c) => <th key={c.key} scope="col">{c.label}</th>)}</tr></thead>
          <tbody>
            {matrix.rows.map((row) => (
              <tr key={row.module} className={row.is_own ? 'own' : ''}>
                <th scope="row">{row.label}{row.is_own && <span className="small muted" style={{ display: 'block', fontWeight: 400 }}>your module</span>}</th>
                {matrix.columns.map((c) => {
                  const cell = row.cells[c.key]
                  return (
                    <td key={c.key}>
                      <StatusBadge status={cell.status} />
                      {cell.detail && cell.status !== 'not_applicable' && (
                        <div className="cell-detail">{cell.detail}{cell.enable_with && cell.status !== 'ready' && <><br /><strong>To enable:</strong> {cell.enable_with}</>}</div>
                      )}
                    </td>
                  )
                })}
              </tr>
            ))}
          </tbody>
        </table>
      </div>
      <p className="panel-note">{matrix.note} Statuses are computed from the project's files and records at {fmtDate(matrix.generated_at, true)}.
        {' '}<button type="button" className="btn btn-ghost btn-small" onClick={() => setOpen('legend')}>What do these mean?</button></p>
      <Drawer open={open === 'legend'} onClose={() => setOpen(null)} title="Readiness statuses">
        <div className="stack">
          <p><StatusBadge status="ready" /> Verified data exists and is usable for this purpose.</p>
          <p><StatusBadge status="partial" /> Some data exists, with gaps or limits stated in the cell.</p>
          <p><StatusBadge status="unavailable" /> No verified data exists. The cell says what would enable it.</p>
          <p><StatusBadge status="not_applicable" /> This column does not apply to the module.</p>
        </div>
      </Drawer>
    </>
  )
}

export function ReadinessPanel({ title = 'Data readiness across modules' }: { title?: string }) {
  const q = useQuery('intelligence:readiness', (s) => api.intelligence.readiness(s), { staleMs: 5 * 60_000 })
  return (
    <Panel title={title} evidence="derived">
      <QueryBoundary query={q}>{(m) => <ReadinessTable matrix={m} />}</QueryBoundary>
    </Panel>
  )
}

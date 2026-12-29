import { useMemo, useState } from 'react'
import { api } from '../api/endpoints'
import { useApi } from '../hooks/useApi'
import { Async, Badge, BulletList, Card, Disclaimer, KeyValue, PageHeader, Stat, statusTone } from '../components/ui'
import type { UrbanEvent } from '../types/api'

const fmt = (s: string | null) => (s ? new Date(s).toLocaleString() : 'N/A')

const provenanceLabel = (p: string) =>
  ({ documented_news_report: 'Documented (news report)', manual_entry: 'Manual entry', hypothetical: 'Hypothetical scenario' } as Record<string, string>)[p] ?? p

export default function Events() {
  const events = useApi(api.events)
  const [selected, setSelected] = useState<UrbanEvent | null>(null)
  const [type, setType] = useState('all')

  const types = useMemo(() => ['all', ...Array.from(new Set((events.data?.events ?? []).map((e) => e.event_type)))], [events.data])

  return (
    <>
      <PageHeader
        title="Events & Incidents"
        subtitle="Documented, manually entered and hypothetical events. No real-time event feed exists."
        onRefresh={events.reload}
      />
      <Async state={events} label="Loading events…">
        {(d) => {
          const list = d.events.filter((e) => type === 'all' || e.event_type === type)
          const verified = d.events.filter((e) => e.verification_status === 'verified').length
          return (
            <>
              <div className="stat-grid">
                <Stat label="Total events" value={d.total_count} />
                <Stat label="Verified" value={verified} />
                <Stat label="Manual entries" value={d.categories.manually_entered ?? 0} />
                <Stat label="Hypothetical" value={d.categories.hypothetical ?? 0} />
              </div>

              <Card
                title="Event register"
                action={
                  <select className="select" value={type} onChange={(e) => setType(e.target.value)} aria-label="Filter by type">
                    {types.map((t) => <option key={t} value={t}>{t === 'all' ? 'All types' : t}</option>)}
                  </select>
                }
                flush
              >
                {list.length === 0 ? (
                  <p className="muted pad">No events match this filter.</p>
                ) : (
                  <div className="table-wrap">
                    <table className="table clickable">
                      <thead><tr><th>Event</th><th>Type</th><th>Location</th><th>Start</th><th>Verification</th><th>Status</th></tr></thead>
                      <tbody>
                        {list.map((e) => (
                          <tr key={e.id} tabIndex={0} onClick={() => setSelected(e)} onKeyDown={(k) => k.key === 'Enter' && setSelected(e)}>
                            <td><b>{e.name}</b></td>
                            <td>{e.event_type}</td>
                            <td>{e.location.name}</td>
                            <td>{fmt(e.start_time)}</td>
                            <td><Badge tone={statusTone(e.verification_status)}>{e.verification_status}</Badge></td>
                            <td>{e.event_status ? <Badge tone={statusTone(e.event_status)}>{e.event_status}</Badge> : '–'}</td>
                          </tr>
                        ))}
                      </tbody>
                    </table>
                  </div>
                )}
              </Card>

              <Card title="Limitations"><BulletList items={d.limitations} /></Card>
              <p className="muted small">Last updated {new Date(d.timestamp).toLocaleString()}</p>
            </>
          )
        }}
      </Async>

      {selected && (
        <div className="drawer-scrim" onClick={() => setSelected(null)}>
          <aside className="drawer" onClick={(e) => e.stopPropagation()} role="dialog" aria-label={selected.name}>
            <button className="icon-btn drawer-close" onClick={() => setSelected(null)} aria-label="Close">×</button>
            <h2>{selected.name}</h2>
            <p>{selected.description}</p>
            <KeyValue rows={[
              ['Type', selected.event_type],
              ['Location', selected.location.name],
              ['Coordinates', `${selected.location.latitude.toFixed(4)}, ${selected.location.longitude.toFixed(4)}`],
              ['Start', fmt(selected.start_time)],
              ['End', fmt(selected.end_time)],
              ['Expected attendance', selected.expected_attendance ?? 'N/A'],
              ['Affected roads', selected.affected_roads.length ? selected.affected_roads.join(', ') : 'None specified'],
              ['Source', selected.source],
              ['Verification', selected.verification_status],
              ['Event status', selected.event_status ?? 'N/A'],
              ['Provenance', provenanceLabel(selected.provenance)],
              ['Recorded', fmt(selected.timestamp)],
            ]} />
          </aside>
        </div>
      )}

      <Disclaimer>
        Verified documented events are kept distinct from manual and hypothetical entries. Sources: The Hindu, The Hans India,
        Deccan Chronicle, Times of India, NTR Police Commissionerate.
      </Disclaimer>
    </>
  )
}

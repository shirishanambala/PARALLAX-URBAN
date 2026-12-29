import { DataTable, Panel, QueryBoundary } from '../../components/ui/kit'
import { STUDY_AREA } from '../../config/app'
import { fmtDate, titleCase } from '../../lib/format'
import { useEvents } from '../data'

const b = STUDY_AREA.bbox
const inside = (lat: number, lon: number) => lat >= b.minLat && lat <= b.maxLat && lon >= b.minLon && lon <= b.maxLon

export function EventsTimeline() {
  const q = useEvents()
  return (
    <Panel title="Documented events" evidence="documented" note="Event records come from news reports and carry a verification status. Events outside the dashed study-area outline are context only.">
      <QueryBoundary query={q}>{(r) => (
        <DataTable caption="Documented events" columns={[{ key: 'n', label: 'Event' }, { key: 't', label: 'Type' }, { key: 'd', label: 'Dates' }, { key: 'l', label: 'Location' }, { key: 'r', label: 'Affected roads (text)' }, { key: 'v', label: 'Verification' }]}
          rows={[...r.events].sort((a, c) => a.start_time.localeCompare(c.start_time)).map((e) => ({
            n: <><strong>{e.name}</strong><div className="small muted">{titleCase(e.event_status)}</div></>,
            t: titleCase(e.event_type),
            d: `${fmtDate(e.start_time)} to ${fmtDate(e.end_time)}`,
            l: <>{e.location.name}<div className="small muted">{inside(e.location.latitude, e.location.longitude) ? 'Inside the study area' : 'Outside the study area (context)'}</div></>,
            r: e.affected_roads?.length ? e.affected_roads.join(', ') : <span className="muted">None recorded</span>,
            v: titleCase(e.verification_status ?? 'not recorded'),
          }))} />
      )}</QueryBoundary>
    </Panel>
  )
}

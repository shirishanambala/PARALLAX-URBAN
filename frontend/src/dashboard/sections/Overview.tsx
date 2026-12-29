import { api } from '../../api/endpoints'
import { Panel, QueryBoundary, UnavailableState } from '../../components/ui/kit'
import { useQuery } from '../../data/query'
import { fmtDate } from '../../lib/format'
import { Link } from '../../router/router'
import type { ManagerSlug } from '../../config/managers'
import { ManagerMap } from '../shared/ManagerMap'
import { ReadinessPanel, SignalsPanel } from '../shared/IntelligencePanels'
import { FloodRainfallStrip, HazardLayerFacts } from '../modules/flood'
import { ParkingReadinessPanel, ParkingStrip } from '../modules/parking'
import { TrafficStrip } from '../modules/traffic'
import { OutlookChart, SeriesCoverageNotice, WeatherNowStrip } from '../modules/weather'

function AlertsPreview({ manager }: { manager: ManagerSlug }) {
  const q = useQuery('alerts:list', (s) => api.alerts.list(s), { staleMs: 60_000 })
  return (
    <Panel title="Latest alerts and notices" actions={<Link className="btn btn-ghost btn-small" to={`/dashboard/${manager}/alerts`}>All alerts</Link>}>
      <QueryBoundary query={q}>{(d) => {
        const own = d.alerts.filter((a) => !a.context_only).slice(0, 3)
        return own.length ? (
          <>{own.map((a) => <div className="signal" key={a.id}><strong>{a.title}</strong><div className="small muted">{a.message}</div></div>)}</>
        ) : <p className="muted" style={{ margin: 0 }}>No rule triggered at {fmtDate(d.generated_at, true)}.</p>
      }}</QueryBoundary>
    </Panel>
  )
}

export default function Overview({ manager }: { manager: ManagerSlug }) {
  return (
    <div className="section-gap">
      {manager === 'weather' && <WeatherNowStrip />}
      {manager === 'flood' && <FloodRainfallStrip />}
      {manager === 'traffic' && <TrafficStrip />}
      {manager === 'parking' && <ParkingStrip />}

      <div className="grid two">
        <div className="section-gap">
          {manager === 'weather' && (<><OutlookChart /><SeriesCoverageNotice /></>)}
          {manager === 'flood' && <Panel title="Study area and flood-hazard layers" evidence="documented"><ManagerMap manager="flood" height={430} /></Panel>}
          {manager === 'traffic' && <Panel title="Road network" evidence="derived" note="Static OpenStreetMap network. It is not live traffic."><ManagerMap manager="traffic" height={430} /></Panel>}
          {manager === 'parking' && (
            <>
              <UnavailableState title="No verified parking data" reason="No parking locations, capacity or occupancy exist for the study area, so there is nothing to chart." enableWith="A verified parking inventory with occupancy observations." />
              <Panel title="Study area and documented events" evidence="documented"><ManagerMap manager="parking" height={360} /></Panel>
            </>
          )}
          <AlertsPreview manager={manager} />
        </div>
        <SignalsPanel />
      </div>

      {manager === 'flood' && <HazardLayerFacts />}
      {manager === 'parking' && <ParkingReadinessPanel />}
      <ReadinessPanel />
    </div>
  )
}

import { useMemo } from 'react'
import { TimeSeriesChart } from '../../components/charts/Charts'
import { Notice, Panel, QueryBoundary, Tabs } from '../../components/ui/kit'
import type { ManagerSlug } from '../../config/managers'
import { fmtDate } from '../../lib/format'
import { useEvents, useSeries } from '../data'
import { useTab } from '../useTab'
import { EventsTimeline } from '../shared/EventsTimeline'
import { ReadinessPanel, SignalsPanel } from '../shared/IntelligencePanels'
import { EvidenceRegisterPanel, FloodHistoryEvent, HazardLayerFacts } from '../modules/flood'
import { ParkingModelAndEvents } from '../modules/parking'
import { FloodTrafficDocumented, RoadClassAnalysis } from '../modules/traffic'
import { PROVISIONAL_THRESHOLDS, RainfallHistory, SeriesCoverageNotice } from '../modules/weather'

const TABS = ['history', 'cross', 'readiness'] as const
type Tab = (typeof TABS)[number]

function RainfallWithEvents() {
  const events = useEvents()
  const q = useSeries('2022-01-01', '2100-01-01')
  const markers = useMemo(() => (events.data?.events ?? []).map((e) => ({ x: e.start_time.slice(0, 10), label: `${e.name} (${fmtDate(e.start_time)})` })), [events.data])
  return (
    <Panel title="Rainfall record with documented events" evidence="derived" note="Triangles mark the start of each documented event. Gaps in the line are days missing from the record, not dry days.">
      <QueryBoundary query={q}>{(r) => (
        <TimeSeriesChart unit="mm" ariaLabel="Daily rainfall with documented events marked" height={280} thresholds={PROVISIONAL_THRESHOLDS} markers={markers} maxTicks={7}
          series={[{ name: 'Daily rainfall', color: '#4B8FE8', kind: 'line', points: r.daily.map((d) => ({ x: d.date, y: d.mm })) }]} />
      )}</QueryBoundary>
    </Panel>
  )
}

export default function DataAnalysis({ manager }: { manager: ManagerSlug }) {
  const [tab, setTab] = useTab<Tab>(TABS, 'history')
  const hasRain = manager === 'weather' || manager === 'flood'
  return (
    <div>
      <Tabs<Tab> label="Data analysis views" value={tab} onChange={setTab} tabs={[{ id: 'history', label: 'History' }, { id: 'cross', label: 'Cross-module' }, { id: 'readiness', label: 'Data readiness' }]} />
      {tab === 'history' && (
        <div className="section-gap">
          {manager === 'weather' && (<><SeriesCoverageNotice /><RainfallHistory /></>)}
          {manager === 'flood' && (<><SeriesCoverageNotice /><RainfallHistory title="Daily rainfall history" /><FloodHistoryEvent /><HazardLayerFacts /><EvidenceRegisterPanel /></>)}
          {manager === 'traffic' && (<><Notice>There is no traffic history to analyse. Below: the mapped road network and documented disruption.</Notice><RoadClassAnalysis /><FloodTrafficDocumented /></>)}
          {manager === 'parking' && (<><Notice>There is no parking history to analyse. Below: documented event parking and the data model verified data would follow.</Notice><ParkingModelAndEvents /></>)}
        </div>
      )}
      {tab === 'cross' && (
        <div className="section-gap">
          <Notice>Cross-module analysis combines weather, flood, traffic, parking, event and GIS information. You see full detail for your own domain and headlines for the others.</Notice>
          {hasRain ? <RainfallWithEvents /> : <Notice tone="warn">The rainfall record belongs to the Weather and Flood managers. Event timing and the signals below are shared with you.</Notice>}
          <div className="grid half"><SignalsPanel /><EventsTimeline /></div>
        </div>
      )}
      {tab === 'readiness' && <ReadinessPanel title="Data readiness across all modules" />}
    </div>
  )
}

import { ScenarioWorkbench } from '../shared/ScenarioWorkbench'
import { Notice, Panel, QueryBoundary, Tabs, UnavailableState } from '../../components/ui/kit'
import { api } from '../../api/endpoints'
import { useQuery } from '../../data/query'
import type { ManagerSlug } from '../../config/managers'
import { fmtNumber } from '../../lib/format'
import { parseFloodRain, useFloodRainfall } from '../data'
import { useTab } from '../useTab'
import { FloodForecastChart, FloodRainfallStrip, useFloodConcern } from '../modules/flood'
import { useParkingSummary } from '../modules/parking'
import { useTrafficOverview } from '../modules/traffic'
import { BaselinePredictions, ModelEvaluation } from '../modules/weather'

const TABS = ['forecast', 'scenario', 'evaluation'] as const
type Tab = (typeof TABS)[number]

function FloodForecastTab() {
  const fr = useFloodRainfall()
  const p = fr.data ? parseFloodRain(fr.data) : null
  const concern = useFloodConcern(p?.maxDay ?? null)
  const models = useQuery('pred:models', (s) => api.prediction.models(s), { staleMs: 60 * 60_000 })
  return (
    <div className="section-gap">
      <Notice tone="warn" title="Not a flood prediction.">The Flood Manager has a provisional rainfall indicator only. No model of river levels, drainage or inundation exists, so flood depth, extent and timing are not estimated.</Notice>
      <FloodRainfallStrip />
      <FloodForecastChart />
      {concern.data && (
        <Panel title="How the provisional indicator is set" evidence="rule_based">
          <p>{concern.data.concern_description}</p>
          <p className="small">Thresholds (mm per day): {Object.entries(concern.data.thresholds).map(([k, v]) => `${k} ${fmtNumber(v)}`).join(', ')}. Reference event: {concern.data.data_provenance.reference_event}.</p>
          <p className="small muted">{concern.data.disclaimer} {concern.data.limitations.join(' ')}</p>
        </Panel>
      )}
      <QueryBoundary query={models}>{(m) => <p className="small muted">{Object.values(m.scientific_integrity).join(' ')}</p>}</QueryBoundary>
    </div>
  )
}

function NoModel({ manager }: { manager: 'traffic' | 'parking' }) {
  const tr = useTrafficOverview(manager === 'traffic')
  const pk = useParkingSummary(manager === 'parking')
  const missing = manager === 'traffic'
    ? <QueryBoundary query={tr}>{(o) => <ul style={{ margin: 0, paddingLeft: 18 }}>{o.flood_traffic_relationship.data_gaps.map((g) => <li key={g}>{g}</li>)}</ul>}</QueryBoundary>
    : <QueryBoundary query={pk}>{(s) => <ul style={{ margin: 0, paddingLeft: 18 }}>{s.prediction_readiness.missing_inputs.map((g) => <li key={g}>{g}</li>)}</ul>}</QueryBoundary>
  return (
    <UnavailableState title={`No ${manager} prediction is possible`} reason={`There is no verified ${manager} data to build or validate a prediction from, so none is produced.`}
      missing={missing} enableWith={`Verified ${manager} observations for the study area. The What-if scenario tab still works and reports exactly what can and cannot be assessed.`} />
  )
}

export default function Prediction({ manager }: { manager: ManagerSlug }) {
  const [tab, setTab] = useTab<Tab>(TABS, 'forecast')
  const hasModels = manager === 'weather' || manager === 'flood'
  return (
    <div>
      <Tabs<Tab> label="Prediction views" value={tab} onChange={setTab} tabs={[{ id: 'forecast', label: 'Forecast and baselines' }, { id: 'scenario', label: 'What-if scenario' }, { id: 'evaluation', label: 'Model evaluation' }]} />
      {tab === 'forecast' && (manager === 'weather' ? <BaselinePredictions /> : manager === 'flood' ? <FloodForecastTab /> : <NoModel manager={manager} />)}
      {tab === 'scenario' && <ScenarioWorkbench />}
      {tab === 'evaluation' && (hasModels ? <ModelEvaluation /> : <Panel><UnavailableState title="Nothing to evaluate" reason="No model exists for this module, so there is no evaluation." /></Panel>)}
    </div>
  )
}

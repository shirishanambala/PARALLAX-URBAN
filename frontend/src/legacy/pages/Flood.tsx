import { useState } from 'react'
import { api } from '../api/endpoints'
import { useApi } from '../hooks/useApi'
import {
  Async, Badge, BarChart, BulletList, Card, DevPlaceholder, Disclaimer, KeyValue, Notice, PageHeader, Stat, Tabs, statusTone,
} from '../components/ui'

type Tab = 'overview' | 'rainfall' | 'river' | 'alerts' | 'extent' | 'history'

const TABS: { id: Tab; label: string }[] = [
  { id: 'overview', label: 'Overview' },
  { id: 'rainfall', label: 'Rainfall' },
  { id: 'river', label: 'River levels' },
  { id: 'alerts', label: 'Alerts' },
  { id: 'extent', label: 'Flood extent' },
  { id: 'history', label: 'History' },
]

export default function Flood() {
  const overview = useApi(api.floodOverview)
  const rain = useApi(api.floodRainfall)
  const [tab, setTab] = useState<Tab>('overview')

  return (
    <>
      <PageHeader
        title="Flood Monitoring"
        subtitle="Available flood data sources and rainfall conditions. No flood prediction is implemented."
        onRefresh={() => { overview.reload(); rain.reload() }}
      />
      <Tabs tabs={TABS} value={tab} onChange={setTab} />

      {tab === 'overview' && (
        <Async state={overview} label="Loading flood overview…">
          {(o) => (
            <>
              <div className="two-col">
                <Card title="Study area">
                  <KeyValue rows={[
                    ['Name', o.study_area.name],
                    ['Area', `${o.study_area.area_km2} km²`],
                    ['South-west corner', `${o.study_area.bounding_box.min_lat}°N, ${o.study_area.bounding_box.min_lon}°E`],
                    ['North-east corner', `${o.study_area.bounding_box.max_lat}°N, ${o.study_area.bounding_box.max_lon}°E`],
                  ]} />
                </Card>
                <Card title="Limitations"><BulletList items={o.limitations} /></Card>
              </div>
              <h2 className="section-title">Data sources</h2>
              <div className="source-grid">
                {Object.entries(o.data_sources).map(([key, s]) => (
                  <Card key={key} title={key.replace(/_/g, ' ')} action={<Badge tone={statusTone(s.status)}>{s.status}</Badge>}>
                    <p>{s.description}</p>
                    <KeyValue rows={[
                      ['Live', s.live === undefined ? 'Not stated' : s.live ? 'Yes' : 'No'],
                      ...(s.provenance ? [['Provenance', s.provenance] as [string, string]] : []),
                      ...(s.source ? [['Source', s.source] as [string, string]] : []),
                    ]} />
                    {s.note && <p className="muted small">{s.note}</p>}
                  </Card>
                ))}
              </div>
            </>
          )}
        </Async>
      )}

      {tab === 'rainfall' && (
        <Async state={rain} label="Loading rainfall…">
          {(r) => (
            <>
              <div className="stat-grid">
                <Stat label="Precipitation" value={r.current.precipitation_mm} unit="mm" />
                <Stat label="Rain" value={r.current.rain_mm} unit="mm" />
                <Stat label="As of" value={new Date(r.current.timestamp).toLocaleTimeString()} hint={new Date(r.current.timestamp).toLocaleDateString()} />
              </div>
              <div className="two-col">
                <Card title={`${r.forecast.days}-day forecast`}>
                  <BarChart
                    values={r.forecast.daily_precipitation_sum.slice(0, 7)}
                    labels={r.forecast.daily_precipitation_sum.slice(0, 7).map((_, i) => `Day ${i + 1}`)}
                    unit="mm per day"
                  />
                </Card>
                <Card title="Provenance">
                  <KeyValue rows={[['Source', r.source], ['Provenance', r.provenance], ['Type', r.data_type], ['Retrieved', new Date(r.retrieved_at).toLocaleString()]]} />
                  <BulletList items={r.limitations} />
                </Card>
              </div>
              <Notice tone="warn" title="Important">
                Rainfall alone does not establish flood depth or flood extent. This is model-based data, not a ground measurement.
              </Notice>
            </>
          )}
        </Async>
      )}

      {tab === 'river' && (
        <DevPlaceholder
          title="River levels"
          message="Live Krishna River levels are published on the CWC Flood Forecast Dashboard (aff.india-water.gov.in). Historical series (1961–2025) can be downloaded from NWDP. No programmatic API is available."
          needs={['A scheduled import of CWC/NWDP data into the backend', 'Gauge station mapping for the Krishna and Budameru']}
        />
      )}
      {tab === 'alerts' && (
        <DevPlaceholder
          title="Flood alerts"
          message="Live alerts are available on APSDMA dashboards only. Static historical flood zones exist on the APSDMA ArcGIS FeatureServer. No live API is available."
          needs={['A permitted data feed from APSDMA', 'Alert-to-area matching for the study area']}
        />
      )}
      {tab === 'extent' && (
        <DevPlaceholder
          title="Flood extent"
          message="September 2024 Vijayawada flood maps exist as PDF from NRSC/ISRO. They are not georeferenced, and overlap with Ajit Singh Nagar has not been verified."
          needs={['Georeferenced flood extent polygons', 'Verification of overlap with the study area']}
        />
      )}
      {tab === 'history' && (
        <DevPlaceholder
          title="Historical floods"
          message="The September 2024 event is documented. Detailed time series needs manual download from CWC NWDP; historical rainfall is available from the Open-Meteo historical API."
          needs={['Imported time series for river level and rainfall', 'Event timeline linked to the Events module']}
        />
      )}

      <Disclaimer>
        Weather data is model-based reanalysis. Live river level and alert data are available on manual dashboards only,
        and satellite flood maps are PDF only. Attribution: Open-Meteo, APSDMA, CWC, NRSC/ISRO.
      </Disclaimer>
    </>
  )
}

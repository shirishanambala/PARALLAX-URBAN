import { useState } from 'react'
import { api } from '../api/endpoints'
import { useApi } from '../hooks/useApi'
import {
  Async, Badge, BulletList, Card, DevPlaceholder, Disclaimer, PageHeader, Stat, Tabs, statusTone,
} from '../components/ui'

type Tab = 'overview' | 'data-structure' | 'events' | 'locations' | 'availability' | 'summary'

const TABS: { id: Tab; label: string }[] = [
  { id: 'overview', label: 'Overview' },
  { id: 'data-structure', label: 'Data structure' },
  { id: 'events', label: 'Event parking' },
  { id: 'locations', label: 'Locations' },
  { id: 'availability', label: 'Availability' },
  { id: 'summary', label: 'Summary' },
]

export default function Parking() {
  const overview = useApi(api.parkingOverview)
  const [tab, setTab] = useState<Tab>('overview')

  return (
    <>
      <PageHeader
        title="Smart Parking"
        subtitle="Parking data availability for the study area. No verified parking locations or live availability exist yet."
        onRefresh={overview.reload}
      />
      <Tabs tabs={TABS} value={tab} onChange={setTab} />

      {tab === 'overview' && (
        <Async state={overview} label="Loading parking overview…">
          {(o) => {
            const ds = o.data_sources
            const pr = o.prediction_readiness
            return (
              <>
                <div className="stat-grid">
                  <Stat label="Mapped parking features (OSM)" value={ds.osm_parking.parking_features_found} hint={`Audited ${ds.osm_parking.audit_date}`} />
                  <Stat label="Live availability" value={ds.government_parking_sources.live || ds.commercial_parking_apis.live ? 'Live' : 'None'} />
                  <Stat label="Prediction readiness" value={pr.status} />
                </div>
                <div className="source-grid">
                  <Card title="OSM parking" action={<Badge tone={statusTone(ds.osm_parking.status)}>{ds.osm_parking.status}</Badge>}>
                    <p>{ds.osm_parking.description}</p><p className="muted small">{ds.osm_parking.note}</p>
                  </Card>
                  <Card title="Government sources" action={<Badge tone={statusTone(ds.government_parking_sources.status)}>{ds.government_parking_sources.status}</Badge>}>
                    <p>{ds.government_parking_sources.description}</p>
                    <ul className="bullets">{ds.government_parking_sources.sources.map((s, i) => <li key={i}><b>{s.provider}</b> – {s.api_access}</li>)}</ul>
                    <p className="muted small">{ds.government_parking_sources.note}</p>
                  </Card>
                  <Card title="Commercial APIs" action={<Badge tone={statusTone(ds.commercial_parking_apis.status)}>{ds.commercial_parking_apis.status}</Badge>}>
                    <p>{ds.commercial_parking_apis.description}</p>
                    <ul className="bullets">{ds.commercial_parking_apis.sources.map((s, i) => <li key={i}><b>{s.provider}</b> – {s.geographic_coverage}</li>)}</ul>
                    <p className="muted small">{ds.commercial_parking_apis.note}</p>
                  </Card>
                </div>
                <div className="two-col">
                  <Card title="Limitations"><BulletList items={o.limitations} /></Card>
                  <Card title="Prediction readiness">
                    <p>{pr.description}</p>
                    <h4>Available inputs</h4><BulletList items={pr.available_inputs} />
                    <h4>Missing inputs</h4><BulletList items={pr.missing_inputs} />
                  </Card>
                </div>
              </>
            )
          }}
        </Async>
      )}

      {tab === 'data-structure' && (
        <DevPlaceholder title="Data structure"
          message="The parking model is specified (ID, name, coordinates, type, capacity, occupancy, availability, timestamp, source, verification status, confidence, provenance). Unknown capacity and occupancy stay null rather than being estimated." />
      )}
      {tab === 'events' && (
        <DevPlaceholder title="Event parking"
          message="Dasara 2026 parking arrangements (40+ lots with QR scanning and the ASTraM app) are documented from news reports. They are temporary, not permanent infrastructure." />
      )}
      {tab === 'locations' && (
        <DevPlaceholder title="Parking locations"
          message="The OSM audit found zero parking features in the study area. Government sources offer app or dashboard access only."
          needs={['A manual field survey, or paid API access']} />
      )}
      {tab === 'availability' && (
        <DevPlaceholder title="Parking availability"
          message="No free API provides live availability. The ASTraM app shows it on mobile only; commercial APIs need a paid subscription."
          needs={['A live availability provider', 'Capacity and occupancy data']} />
      )}
      {tab === 'summary' && (
        <DevPlaceholder title="Parking summary"
          message="The architecture is prepared for prediction, but key inputs are missing."
          needs={['Historical parking demand time series', 'Real-time occupancy', 'Capacity for Ajit Singh Nagar', 'Verified parking locations']} />
      )}

      <Disclaimer>
        No verified parking locations were found in the study area and no live availability is available through free APIs.
        Attribution: OpenStreetMap, NTR Police Commissionerate, news reports (The Hindu, The Hans India).
      </Disclaimer>
    </>
  )
}

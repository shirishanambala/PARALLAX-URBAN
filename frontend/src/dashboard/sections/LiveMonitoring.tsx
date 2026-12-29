import { Panel } from '../../components/ui/kit'
import type { ManagerSlug } from '../../config/managers'
import { ManagerMap } from '../shared/ManagerMap'
import { FloodForecastChart, FloodRainfallStrip, FloodSources } from '../modules/flood'
import { ParkingLiveFeed } from '../modules/parking'
import { TrafficLiveFeed } from '../modules/traffic'
import { ForecastCharts, WeatherNowStrip } from '../modules/weather'

export default function LiveMonitoring({ manager }: { manager: ManagerSlug }) {
  if (manager === 'weather') {
    return (
      <div className="section-gap">
        <WeatherNowStrip />
        <ForecastCharts days={16} />
        <Panel title="Study area" evidence="documented" note="Weather values describe a reanalysis grid point near the study area, not a station inside it."><ManagerMap manager="weather" height={300} /></Panel>
        <p className="small muted">Live values refresh every 10 minutes (the backend caches them for the same period).</p>
      </div>
    )
  }
  if (manager === 'flood') {
    return (
      <div className="section-gap">
        <FloodRainfallStrip />
        <div className="grid two">
          <Panel title="Flood-hazard layers around the study area" evidence="documented"><ManagerMap manager="flood" height={500} /></Panel>
          <FloodSources />
        </div>
        <FloodForecastChart />
      </div>
    )
  }
  if (manager === 'traffic') {
    return (
      <div className="section-gap">
        <TrafficLiveFeed />
        <Panel title="Road network (static, not live)" evidence="derived" note="Colours show road class only. They do not show traffic conditions."><ManagerMap manager="traffic" height={480} /></Panel>
      </div>
    )
  }
  return (
    <div className="section-gap">
      <ParkingLiveFeed />
      <Panel title="Study area and documented events (static, not live)" evidence="documented"><ManagerMap manager="parking" height={400} /></Panel>
    </div>
  )
}

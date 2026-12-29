import { api } from '../api/endpoints'
import { useApi } from '../hooks/useApi'
import { Async, BarChart, Card, Disclaimer, KeyValue, PageHeader, Stat } from '../components/ui'

const CODES: Record<number, string> = {
  0: 'Clear sky', 1: 'Mainly clear', 2: 'Partly cloudy', 3: 'Overcast', 45: 'Fog', 48: 'Depositing rime fog',
  51: 'Light drizzle', 53: 'Moderate drizzle', 55: 'Dense drizzle', 61: 'Slight rain', 63: 'Moderate rain',
  65: 'Heavy rain', 80: 'Slight rain showers', 81: 'Moderate rain showers', 82: 'Violent rain showers',
}

export default function Weather() {
  const weather = useApi(api.weatherCurrent)
  const rain = useApi(api.floodRainfall)

  return (
    <>
      <PageHeader
        title="Weather Intelligence"
        subtitle="Current conditions and rainfall outlook for the study area"
        onRefresh={() => { weather.reload(); rain.reload() }}
      />

      <Async state={weather} label="Loading weather…">
        {(d) => {
          const c = d.data.current
          return (
            <>
              <div className="stat-grid">
                <Stat label="Temperature" value={c.temperature_2m.toFixed(1)} unit="°C" hint={CODES[c.weather_code] ?? 'Unknown conditions'} />
                <Stat label="Humidity" value={c.relative_humidity_2m} unit="%" />
                <Stat label="Precipitation" value={c.precipitation} unit="mm" hint={`Rain ${c.rain} mm`} />
                <Stat label="Wind speed" value={c.wind_speed_10m} unit="km/h" hint={`Direction ${c.wind_direction_10m}°`} />
              </div>
              <div className="two-col">
                <Card title="Rainfall outlook">
                  <Async state={rain}>
                    {(r) => (
                      <>
                        <BarChart
                          values={r.forecast.daily_precipitation_sum.slice(0, 7)}
                          labels={r.forecast.daily_precipitation_sum.slice(0, 7).map((_, i) => `Day ${i + 1}`)}
                          unit="mm per day"
                        />
                        <p className="muted small">Daily precipitation sum in mm. Source: {r.source}.</p>
                      </>
                    )}
                  </Async>
                </Card>
                <Card title="Data provenance">
                  <KeyValue
                    rows={[
                      ['Location', d.coordinates.place_name],
                      ['Coordinates', `${d.coordinates.latitude}, ${d.coordinates.longitude}`],
                      ['Timezone', d.timezone],
                      ['Observation time', new Date(c.time).toLocaleString()],
                      ['Retrieved', new Date(d.retrieved_at).toLocaleString()],
                      ['Data type', d.metadata.provenance],
                      ['Attribution', d.metadata.attribution],
                    ]}
                  />
                </Card>
              </div>
            </>
          )
        }}
      </Async>

      <Disclaimer>
        Weather values are model-based reanalysis, not ground station measurements. One coordinate cannot represent
        variation across the whole neighbourhood, and rainfall alone does not establish flood depth or extent.
        Forecast and historical series are available from the backend at /api/weather/forecast and /api/weather/historical;
        they are not charted here yet.
      </Disclaimer>
    </>
  )
}

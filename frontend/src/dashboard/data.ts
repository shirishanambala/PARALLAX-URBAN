import { api } from '../api/endpoints'
import type { FloodRainfallResponse, WeatherCurrentResponse } from '../api/types'
import { useQuery } from '../data/query'
import { addDays } from '../lib/format'

const MIN = 60_000

export const useEvents = () => useQuery('events', (s) => api.events.list(s), { staleMs: 5 * MIN })
export const useWeatherCurrent = (enabled = true) => useQuery('weather:current', (s) => api.weather.current(s), { staleMs: 5 * MIN, refetchIntervalMs: 10 * MIN, enabled })
export const useWeatherForecast = (days: number, enabled = true) => useQuery(`weather:forecast:${days}`, (s) => api.weather.forecast(days, s), { staleMs: 10 * MIN, refetchIntervalMs: 30 * MIN, enabled })
export const useFloodRainfall = (enabled = true) => useQuery('flood:rainfall', (s) => api.flood.rainfall(s), { staleMs: 5 * MIN, refetchIntervalMs: 10 * MIN, enabled })
export const useSeriesInfo = (enabled = true) => useQuery('series:info', (s) => api.prediction.series(addDays(new Date().toISOString().slice(0, 10), -3650), undefined, s), { staleMs: 30 * MIN, enabled })
export const useSeries = (start: string, end: string) => useQuery(`series:${start}:${end}`, (s) => api.prediction.series(start, end, s), { staleMs: 30 * MIN })

/*
 * Role rule: a dashboard may only call endpoints its own role is permitted to use. Hooks that belong to one
 * manager take an `enabled` flag so shared components (reports, explanations) never touch another domain's API.
 */

/** Live weather result in a form the UI can trust: either usable values or an explicit reason. */
export function parseWeatherNow(res: WeatherCurrentResponse) {
  const c = res.data?.current
  if (!res.success || !c) return { ok: false as const, reason: res.error ?? 'The live weather feed returned no data.' }
  return { ok: true as const, current: c, units: res.data?.current_units ?? {}, time: c.time ?? res.retrieved_at }
}

/**
 * The flood rainfall endpoint answers success=true with 0 mm and empty forecasts when the live weather call
 * failed. A missing timestamp means "no live data", never "no rain", so the UI treats it as unavailable.
 */
export function parseFloodRain(res: FloodRainfallResponse) {
  const live = !!res.current?.timestamp
  const daily = (res.forecast?.daily_precipitation_sum ?? []).filter((v): v is number => v !== null)
  return {
    currentAvailable: live,
    currentMm: live ? res.current.precipitation_mm : null,
    timestamp: res.current?.timestamp ?? null,
    forecastAvailable: daily.length > 0,
    daily,
    total: daily.reduce((a, v) => a + v, 0),
    maxDay: daily.length ? Math.max(...daily) : null,
  }
}

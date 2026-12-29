import { get, post, request } from './http'
import type {
  AlertsResponse, ComparisonEvalResponse, ConcernResponse, EventsResponse, EvidenceRegister, FloodHistory,
  FloodLocalSummary, FloodOverview, FloodRainfallResponse, ModelsResponse, MovingAverageResponse, OsmCollection,
  ParkingDataStructure, ParkingEvents, ParkingOverview, ParkingSummary, PersistenceResponse, RainfallSeriesResponse,
  ReadinessMatrix, RoadNetworkResponse, ScenarioOptions, ScenarioResult, SessionPayload, Signal, TrafficFloodEvents,
  TrafficOverviewResponse, WeatherCurrentResponse, WeatherForecastResponse,
} from './types'
import type { ManagerSlug } from '../config/managers'

/** The GIS endpoints wrap their GeoJSON ({data} for OSM, {geojson} for flood layers); unwrap it or fail loudly. */
function unwrapGeo(success: boolean, collection: OsmCollection | undefined, error?: string): OsmCollection {
  if (!success || !collection || !Array.isArray(collection.features)) throw new Error(error ?? 'The map layer response was empty.')
  return collection
}

/** Every backend call used by the UI lives here, so the API surface is easy to audit. */
export const api = {
  health: (signal?: AbortSignal) => get<{ status: string }>('/health', { signal }),

  auth: {
    me: (signal?: AbortSignal) => get<SessionPayload>('/api/auth/me', { signal }),
    login: (manager: ManagerSlug, managerId: string, password: string) =>
      post<SessionPayload>('/api/auth/login', { manager, manager_id: managerId, password }),
    logout: () => post<{ success: boolean }>('/api/auth/logout'),
  },

  weather: {
    current: (signal?: AbortSignal) => get<WeatherCurrentResponse>('/api/weather/current', { signal }),
    forecast: (days: number, signal?: AbortSignal) => get<WeatherForecastResponse>('/api/weather/forecast', { query: { days }, signal }),
  },

  flood: {
    overview: (signal?: AbortSignal) => get<FloodOverview>('/api/flood/overview', { signal }),
    rainfall: (signal?: AbortSignal) => get<FloodRainfallResponse>('/api/flood/rainfall', { signal }),
    localSummary: (signal?: AbortSignal) => get<FloodLocalSummary>('/api/flood/local/summary', { signal }),
    localLayer: (name: string, signal?: AbortSignal) =>
      get<{ success: boolean; geojson?: OsmCollection; error?: string }>(`/api/flood/local/layer/${name}`, { signal }).then((r) => unwrapGeo(r.success, r.geojson, r.error)),
    history: (signal?: AbortSignal) => get<FloodHistory>('/api/flood/history', { signal }),
    riverLevels: (signal?: AbortSignal) => get<Record<string, unknown>>('/api/flood/river-levels', { signal }),
    evidence: (signal?: AbortSignal) => get<EvidenceRegister>('/api/flood/evidence', { signal }),
  },

  traffic: {
    overview: (signal?: AbortSignal) => get<TrafficOverviewResponse>('/api/traffic/overview', { signal }),
    roadNetwork: (signal?: AbortSignal) => get<RoadNetworkResponse>('/api/traffic/road-network', { signal }),
    floodEvents: (signal?: AbortSignal) => get<TrafficFloodEvents>('/api/traffic/flood-events', { signal }),
    liveStatus: (signal?: AbortSignal) => get<Record<string, unknown>>('/api/traffic/live-status', { signal }),
  },

  parking: {
    overview: (signal?: AbortSignal) => get<ParkingOverview>('/api/parking/overview', { signal }),
    summary: (signal?: AbortSignal) => get<ParkingSummary>('/api/parking/summary', { signal }),
    events: (signal?: AbortSignal) => get<ParkingEvents>('/api/parking/events', { signal }),
    dataStructure: (signal?: AbortSignal) => get<ParkingDataStructure>('/api/parking/data-structure', { signal }),
  },

  events: { list: (signal?: AbortSignal) => get<EventsResponse>('/api/events/', { signal }) },

  osm: {
    layer: (name: 'roads' | 'buildings' | 'points', signal?: AbortSignal) =>
      get<{ success: boolean; data?: OsmCollection; error?: string }>(`/api/osm/${name}`, { signal }).then((r) => unwrapGeo(r.success, r.data, r.error)),
  },

  prediction: {
    series: (start?: string, end?: string, signal?: AbortSignal) => get<RainfallSeriesResponse>('/api/prediction/rainfall/series', { query: { start, end }, signal }),
    persistence: (date: string, signal?: AbortSignal) => get<PersistenceResponse>('/api/prediction/rainfall/persistence', { query: { date }, signal }),
    movingAverage: (date: string, windowDays: number, signal?: AbortSignal) =>
      get<MovingAverageResponse>('/api/prediction/rainfall/moving-average', { query: { date, window_days: windowDays }, signal }),
    concern: (mm: number, signal?: AbortSignal) => get<ConcernResponse>('/api/prediction/rainfall/concern', { query: { rainfall_mm: mm }, signal }),
    evaluationComparison: (signal?: AbortSignal) => get<ComparisonEvalResponse>('/api/prediction/evaluation/comparison', { signal }),
    models: (signal?: AbortSignal) => get<ModelsResponse>('/api/prediction/models', { signal }),
  },

  scenario: {
    options: (signal?: AbortSignal) => get<ScenarioOptions>('/api/scenario/options', { signal }),
    assess: (body: unknown, signal?: AbortSignal) => request<ScenarioResult>('POST', '/api/scenario/assess', { body, signal }),
  },

  intelligence: {
    signals: (signal?: AbortSignal) => get<{ signals: Signal[]; note: string }>('/api/intelligence/signals', { signal }),
    readiness: (signal?: AbortSignal) => get<ReadinessMatrix>('/api/intelligence/readiness', { signal }),
  },

  alerts: {
    list: (signal?: AbortSignal) => get<AlertsResponse>('/api/alerts', { signal }),
    acknowledge: (id: string) => post<{ success: boolean }>(`/api/alerts/${encodeURIComponent(id)}/acknowledge`),
  },
}

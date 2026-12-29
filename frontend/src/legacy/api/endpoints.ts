import { getJson } from './client'
import type {
  EventsResponse,
  FloodOverview,
  FloodRainfall,
  HealthResponse,
  OsmLayerName,
  OsmLayerResponse,
  ParkingOverview,
  RoadNetwork,
  TrafficOverview,
  WeatherResponse,
} from '../types/api'

export const api = {
  health: (s?: AbortSignal) => getJson<HealthResponse>('/health', s),
  weatherCurrent: (s?: AbortSignal) => getJson<WeatherResponse>('/api/weather/current', s),
  floodOverview: (s?: AbortSignal) => getJson<FloodOverview>('/api/flood/overview', s),
  floodRainfall: (s?: AbortSignal) => getJson<FloodRainfall>('/api/flood/rainfall', s),
  trafficOverview: (s?: AbortSignal) => getJson<TrafficOverview>('/api/traffic/overview', s),
  trafficRoadNetwork: (s?: AbortSignal) => getJson<RoadNetwork>('/api/traffic/road-network', s),
  parkingOverview: (s?: AbortSignal) => getJson<ParkingOverview>('/api/parking/overview', s),
  events: (s?: AbortSignal) => getJson<EventsResponse>('/api/events/', s),
  osmLayer: (name: OsmLayerName, s?: AbortSignal) =>
    getJson<OsmLayerResponse>(`/api/osm/${name}`, s),
}

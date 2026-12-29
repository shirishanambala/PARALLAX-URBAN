import type { FeatureCollection } from 'geojson'

export interface DataSource {
  status: string
  description: string
  live?: boolean
  provenance?: string
  source?: string
  note?: string
}

export interface StudyArea {
  name: string
  bounding_box: { min_lon: number; min_lat: number; max_lon: number; max_lat: number }
  area_km2: number
}

export interface WeatherResponse {
  success: boolean
  source: string
  coordinates: { latitude: number; longitude: number; place_name: string }
  timezone: string
  retrieved_at: string
  data: {
    current: {
      temperature_2m: number
      relative_humidity_2m: number
      precipitation: number
      rain: number
      wind_speed_10m: number
      wind_direction_10m: number
      weather_code: number
      time: string
    }
  }
  metadata: { raw_file: string; provenance: string; attribution: string }
}

export interface FloodOverview {
  success: boolean
  timestamp: string
  study_area: StudyArea
  data_sources: Record<string, DataSource>
  limitations: string[]
}

export interface FloodRainfall {
  success: boolean
  source: string
  retrieved_at: string
  provenance: string
  data_type: string
  current: { precipitation_mm: number; rain_mm: number; timestamp: string }
  forecast: { days: number; daily_precipitation_sum: number[]; hourly_precipitation: number[] }
  limitations: string[]
}

export interface RoadStats {
  total_features: number
  road_segments: number
  railway_segments: number
  total_length_km: number
  highway_types: Record<string, number>
  named_roads: number
}

export interface TrafficProvider {
  provider: string
  pricing?: string
  update_frequency?: string
  api_access?: string
  [key: string]: unknown
}

export interface TrafficSourceGroup {
  status: string
  description: string
  sources: TrafficProvider[]
  provenance: string
  live: boolean
  note: string
}

export interface TrafficOverview {
  success: boolean
  timestamp: string
  study_area: StudyArea
  data_sources: {
    live_traffic_apis: TrafficSourceGroup
    government_traffic_sources: TrafficSourceGroup
    historical_traffic_data: TrafficSourceGroup
    osm_road_network: {
      status: string
      description: string
      statistics: RoadStats
      provenance: string
      live: boolean
      note: string
    }
  }
  limitations: string[]
}

export interface RoadNetwork {
  success: boolean
  source: string
  data_type: string
  provenance: string
  timestamp: string
  statistics: RoadStats
  data_availability: Record<string, string>
  limitations: string[]
}

export interface ParkingSource {
  provider: string
  api_access?: string
  geographic_coverage?: string
  [key: string]: unknown
}

export interface ParkingOverview {
  success: boolean
  timestamp: string
  study_area: StudyArea
  data_sources: {
    osm_parking: DataSource & { parking_features_found: number; audit_date: string }
    government_parking_sources: DataSource & { sources: ParkingSource[]; live: boolean }
    commercial_parking_apis: DataSource & { sources: ParkingSource[]; live: boolean }
    historical_parking_data: DataSource & { live: boolean }
  }
  limitations: string[]
  prediction_readiness: {
    status: string
    description: string
    required_inputs: string[]
    available_inputs: string[]
    missing_inputs: string[]
  }
}

export interface UrbanEvent {
  id: string
  event_type: string
  name: string
  description: string
  location: { name: string; latitude: number; longitude: number }
  start_time: string
  end_time: string | null
  expected_attendance: string | null
  affected_roads: string[]
  source: string
  verification_status: string
  event_status?: string
  provenance: string
  timestamp: string
}

export interface EventsResponse {
  success: boolean
  timestamp: string
  data_type: string
  provenance: string
  events: UrbanEvent[]
  total_count: number
  categories: Record<string, number>
  limitations: string[]
}

export type OsmLayerName = 'roads' | 'buildings' | 'points'

export interface OsmLayerResponse {
  success: boolean
  data: FeatureCollection
  source: string
  timestamp: string
  features_count: number
}

export interface HealthResponse {
  status: string
}

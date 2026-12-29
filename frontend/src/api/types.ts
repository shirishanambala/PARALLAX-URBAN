import type { ManagerSlug } from '../config/managers'

export type EvidenceType = 'live' | 'documented' | 'derived' | 'rule_based' | 'manual' | 'model'
export type DimStatus = 'answered' | 'analogue_only' | 'not_estimable' | 'not_applicable' | 'error'
export type Domain = 'weather' | 'flood' | 'traffic' | 'parking'

export interface ManagerProfile { manager_id: string; display_name: string; role: string; manager: ManagerSlug }
export interface SessionPayload {
  authenticated: boolean
  manager: ManagerProfile
  csrf_token: string
  session: { expires_at: string; idle_expires_at: string; idle_timeout_seconds: number }
}

// ---------------------------------------------------------------- scenario
export interface Dimension {
  id: string
  domain: Domain
  question: string
  status: DimStatus
  evidence_type: EvidenceType | null
  summary: string
  values: Record<string, unknown>
  basis: string
  data_window: string
  limitations: string[]
  sources: string[]
  reason: string
  enable_with: string
}
export interface Headline { chip: string; sentence: string; evidence_type: EvidenceType | null }
export interface DomainBlock {
  domain: Domain
  is_own: boolean
  headline: Headline
  coverage: Record<DimStatus, number>
  dimensions?: Dimension[]
}
export interface ScenarioEvent {
  mode: 'documented' | 'hypothetical'
  event_id: string | null
  name: string | null
  event_type: string | null
  latitude: number | null
  longitude: number | null
  location_name: string | null
  inside_study_area: boolean
  distance_outside_m: number | null
  event_status: string | null
  verification_status: string | null
  start_time: string | null
  end_time: string | null
  affected_roads: string[]
  attendance_text: string | null
}
export interface ComparisonRow {
  domain: Domain; metric: string; baseline: string; scenario: string; change: string; evidence_type: EvidenceType | null; note: string
}
export interface ExplanationStep {
  title: string; status?: DimStatus; outcome: string; how: string; evidence_type: EvidenceType | null
  limitations: string[]; data_window: string; enable_with?: string; sources?: string[]
}
export interface ScenarioIndicator {
  id: string; kind: string; indicator_level: string; severity: null; message: string; official_warning: false; disclaimer: string
}
export interface SpatialFeature {
  type: 'Feature'
  geometry: { type: string; coordinates: unknown }
  properties: { layer: string; domain_owner: string; label?: string; [k: string]: unknown }
}
export interface ScenarioResult {
  viewer: { role: string; domain: Domain }
  scenario: {
    rainfall_mm_per_day: number; date: string; event: ScenarioEvent | null; closed_roads: string[]
    ignored_inputs: { field: string; reason: string }[]
  }
  generated_at: string
  data_through: string | null
  labels: { explanation: string; engine: string }
  warnings: string[]
  baseline: { note: string; rainfall?: { date: string; mm: number; source: string } | null; indicator?: string | null; network_length_km?: number }
  comparison: ComparisonRow[]
  domains: Record<Domain, DomainBlock>
  spatial: { type: 'FeatureCollection'; features: SpatialFeature[] }
  explanation: Partial<Record<Domain, ExplanationStep[]>>
  indicators: ScenarioIndicator[]
}
export interface ScenarioEventOption {
  id: string; name: string; event_type: string; event_status: string; start_time: string | null; location_name: string | null
  latitude: number | null; longitude: number | null; inside_study_area: boolean; distance_outside_m: number | null; affected_roads: string[]
}
export interface ScenarioOptions {
  study_area: { name: string; bbox: { min_lon: number; min_lat: number; max_lon: number; max_lat: number }; center: { latitude: number; longitude: number } }
  rainfall: { min_exclusive: number; max: number; unit: string; presets: { label: string; value: number; kind: string }[]; thresholds_provisional: boolean; note: string }
  date: { forecast_days: number }
  event_types: string[]
  documented_events: ScenarioEventOption[]
  named_roads: { name: string; segments: number; length_m: number; highway: string }[]
  unsupported_parameters: { field: string; reason: string }[]
}

// ------------------------------------------------------------ intelligence
export interface Signal {
  id: string; domain: string; title: string; status: 'ok' | 'error' | 'info'; evidence_type: EvidenceType | null
  as_of: string; modules: string[]; is_own: boolean; detail: Record<string, unknown> | null
}
export type ReadinessStatus = 'ready' | 'partial' | 'unavailable' | 'not_applicable'
export interface ReadinessCell { status: ReadinessStatus; detail?: string; enable_with?: string }
export interface ReadinessMatrix {
  columns: { key: string; label: string }[]
  rows: { module: string; label: string; is_own: boolean; detail_visible: boolean; cells: Record<string, ReadinessCell> }[]
  generated_at: string
  note: string
}

export interface AlertItem {
  id: string; rule_id: string; kind: 'provisional_indicator' | 'data_notice' | 'event_advisory'; domains: string[]
  title: string; message: string; severity: null; indicator_level: string | null; status: string
  location?: { name: string }; triggered_at: string; official_warning: false; disclaimer: string
  evidence?: Record<string, unknown>; limitations?: string[]; source?: string
  context_only: boolean
  acknowledgement: { acknowledged: boolean; by: string | null; at: number | null } | null
}
export interface AlertsResponse { generated_at: string; alerts: AlertItem[]; thresholds_provisional: boolean; note: string; rules_evaluated: string[] }

// ----------------------------------------------------------------- weather
export interface OpenMeteoCurrent {
  time?: string; temperature_2m?: number; relative_humidity_2m?: number; precipitation?: number; rain?: number
  wind_speed_10m?: number; wind_direction_10m?: number; weather_code?: number
}
export interface WeatherCurrentResponse { success: boolean; error?: string; retrieved_at?: string; data?: { current?: OpenMeteoCurrent; current_units?: Record<string, string> } }
export interface WeatherForecastResponse {
  success: boolean; error?: string; retrieved_at?: string
  data?: {
    hourly?: { time: string[]; precipitation: (number | null)[]; temperature_2m: (number | null)[]; relative_humidity_2m: (number | null)[] }
    daily?: { time: string[]; precipitation_sum: (number | null)[]; temperature_2m_max: (number | null)[]; temperature_2m_min: (number | null)[] }
  }
}

export interface RainfallSeriesResponse {
  success: boolean
  units: string
  provenance: string
  limitations: string[]
  info: {
    source_file: string; data_from: string; data_through: string; days_present: number; days_behind_today: number
    segments: { start: string; end: string }[]; gaps: { start: string; end: string; missing_days: number }[]
    max_daily_mm: number; max_daily_date: string
  }
  daily: { date: string; mm: number }[]
}

export interface PersistenceResponse {
  success: boolean; error?: string; model: string; target_date: string; prediction_mm: number; input_date: string; input_rainfall_mm: number
  limitations: string[]; data_provenance: { source: string; data_file: string; coordinate_offset: string }
}
export interface MovingAverageResponse {
  success: boolean; error?: string; model: string; target_date: string; prediction_mm: number; window_days: number
  input_date_range: { start: string; end: string }; limitations: string[]; data_provenance: { source: string; data_file: string; coordinate_offset: string }
}
export interface ConcernResponse {
  success: boolean; concern_level: 'NONE' | 'LOW' | 'MEDIUM' | 'HIGH'; concern_description: string; rainfall_mm: number
  thresholds: Record<'LOW' | 'MEDIUM' | 'HIGH', number>; limitations: string[]; disclaimer: string
  data_provenance: { source: string; reference_event: string; reference_source: string }
}
export interface ComparisonEvalResponse {
  success: boolean
  comparison: Record<string, { mae_mm: number; rmse_mm: number }>
  better_model: string
  improvement: { mae_reduction_mm: number; mae_reduction_percent: number }
  evaluation_period: { start: string; end: string }
  limitations: string[]
}
export interface ModelsResponse {
  success: boolean
  available_models: { name?: string; model_id?: string; type?: string; description?: string; [k: string]: unknown }[]
  data_used: { dataset: string; time_range: string; total_days: number; variables: string[] }
  train_test_split: { train_end: string; test_start: string; test_end: string }
  flood_concern_thresholds: Record<string, number>
  limitations: string[]
  scientific_integrity: Record<string, string>
}

// ------------------------------------------------------------------- flood
export interface FloodRainfallResponse {
  success: boolean
  current: { precipitation_mm: number; rain_mm: number; timestamp: string | null }
  forecast: { days: number; daily_precipitation_sum: (number | null)[] }
  limitations: string[]
}
export interface FloodLocalSummary {
  success: boolean
  layers: Record<string, { available: boolean; feature_count: number; intersection_percentage: string; error: string | null }>
  total_layers: number; layers_with_data: number; spatial_validation_date: string; limitations: string[]
}
export interface FloodOverview {
  success: boolean
  data_sources: Record<string, { status: string; description: string; provenance: string; source: string; url?: string; note?: string; layers?: string[]; coverage?: string }>
}
export interface EvidenceSource {
  id: string; title: string; publisher: string; evidence_class: string; evidence_scope: string; url: string | null
  observation_date: string | null; observation_note: string; publication_date: string | null; publication_note: string
  format: string; spatial_coverage: string; status: string; georeferenced: boolean; local_file: string | null
  can_show: string[]; cannot_show: string[]; blockers: string[]; project_notes_quote?: string
}
export interface EvidenceRegister {
  success: boolean; title: string; study_area: string
  event: { name: string; rainfall_record_window: string; event_store_window: string; note: string }
  honesty_summary: Record<string, string>; date_semantics: string
  georeferencing: { performed: boolean; reason: string }
  sources: EvidenceSource[]
}
export interface FloodHistory {
  success: boolean
  september_2024_event: {
    date_range: string
    rainfall: Record<string, unknown>
    river_conditions: Record<string, unknown>
    budameru: Record<string, unknown>
    sources: string[]
  }
}

// ---------------------------------------------------------- traffic/parking
export interface RoadNetworkResponse {
  success: boolean
  statistics: { total_features: number; road_segments: number; railway_segments: number; total_length_km: number; highway_types: Record<string, number>; named_roads: number }
  data_availability: Record<string, string>
  limitations: string[]
}
export interface TrafficOverviewResponse {
  success: boolean
  data_sources: Record<string, { status?: string; description?: string; note?: string; [k: string]: unknown }>
  limitations: string[]
  flood_traffic_relationship: { status: string; description: string; data_gaps: string[] }
}
export interface TrafficFloodEvents {
  success: boolean
  september_2024_event: { date_range: string; sources: string[]; traffic_impact: Record<string, unknown>; infrastructure_impact: Record<string, unknown> }
  data_gaps: string[]; limitations: string[]
}
export interface ParkingSummary {
  success: boolean
  current_status: Record<string, string>
  prediction_readiness: { status: string; available_inputs: string[]; missing_inputs: string[]; note: string }
  recommendation: string
}
export interface ParkingOverview {
  success: boolean
  data_sources: Record<string, { status?: string; description?: string; note?: string; [k: string]: unknown }>
  limitations: string[]
  prediction_readiness: { status: string; description: string; required_inputs: string[]; available_inputs: string[]; missing_inputs: string[] }
}
export interface ParkingEvents {
  success: boolean
  dasara_2026: { event: string; date_range: string; location: string; examples_for_residents: string[]; sources: string[] }
  data_gaps: string[]; limitations: string[]
}
export interface ParkingDataStructure { success: boolean; parking_model: Record<string, { type?: string; description?: string; [k: string]: unknown }>; rules: string[] }

export interface EventRecord {
  id: string; name: string; description: string; event_type: string; event_status: string
  start_time: string; end_time: string
  location: { name: string; latitude: number; longitude: number }
  expected_attendance?: string; affected_roads?: string[]; verification_status?: string
}
export interface EventsResponse { success: boolean; events: EventRecord[]; total_count: number; categories: Record<string, number>; limitations: string[] }

export interface OsmCollection { type: 'FeatureCollection'; features: { type: 'Feature'; geometry: { type: string; coordinates: unknown }; properties: Record<string, unknown> | null }[] }

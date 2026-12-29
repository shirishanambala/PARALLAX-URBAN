import type { IconName } from '../components/ui/Icon'

export type ManagerSlug = 'weather' | 'flood' | 'traffic' | 'parking'
export type SectionSlug =
  | 'overview' | 'live-monitoring' | 'data-analysis' | 'prediction' | 'alerts' | 'ai-explanation' | 'reports'

export interface ManagerDef {
  slug: ManagerSlug
  role: string
  name: string
  accent: string       // brand colour, used for fills and decoration
  accentInk: string    // deeper variant for text and thin lines on light backgrounds (contrast checked)
  icon: IconName
  scope: string        // one-line scope on the selection card
  loginBlurb: string   // honest scope shown on the login page
  statusChip: string   // honest data status shown on the selection card
  statusLevel: 'good' | 'partial' | 'limited'
  idHint: string
}

export const MANAGERS: Record<ManagerSlug, ManagerDef> = {
  weather: {
    slug: 'weather', role: 'weather_manager', name: 'Weather Manager', accent: '#75CFF5', accentInk: '#437898', icon: 'cloud',
    scope: 'Current conditions, history and rainfall prediction',
    loginBlurb: 'Live conditions, history and rainfall prediction for the study area.',
    statusChip: 'Live and historical data', statusLevel: 'good', idHint: 'WEATHER-01',
  },
  flood: {
    slug: 'flood', role: 'flood_manager', name: 'Flood Manager', accent: '#4B8FE8', accentInk: '#3C73BE', icon: 'droplet',
    scope: 'Rainfall monitoring and flood-hazard layers',
    loginBlurb: 'Rainfall monitoring, flood-hazard layers and concern indicators.',
    statusChip: 'Partial: GIS layers and rainfall', statusLevel: 'partial', idHint: 'FLOOD-01',
  },
  traffic: {
    slug: 'traffic', role: 'traffic_manager', name: 'Traffic Manager', accent: '#F39A48', accentInk: '#99663F', icon: 'road',
    scope: 'Road network and traffic data readiness',
    loginBlurb: 'Road-network analysis and data readiness. Live traffic data is not yet available.',
    statusChip: 'Road network only, no live data', statusLevel: 'limited', idHint: 'TRAFFIC-01',
  },
  parking: {
    slug: 'parking', role: 'parking_manager', name: 'Parking Manager', accent: '#F08AB8', accentInk: '#9B5F86', icon: 'parking',
    scope: 'Parking data readiness',
    loginBlurb: 'Source catalogue and data readiness. Live occupancy data is not yet available.',
    statusChip: 'Source catalogue only, no live data', statusLevel: 'limited', idHint: 'PARKING-01',
  },
}

export const MANAGER_ORDER: ManagerSlug[] = ['weather', 'flood', 'traffic', 'parking']

export function isManagerSlug(value: string | undefined): value is ManagerSlug {
  return value === 'weather' || value === 'flood' || value === 'traffic' || value === 'parking'
}

export interface SectionDef { slug: SectionSlug; label: string; icon: IconName; purpose: string }

export const SECTIONS: SectionDef[] = [
  { slug: 'overview', label: 'Overview', icon: 'grid', purpose: 'Key figures, signals from other modules and what needs attention.' },
  { slug: 'live-monitoring', label: 'Live Monitoring', icon: 'pulse', purpose: 'What is happening now, and which feeds exist.' },
  { slug: 'data-analysis', label: 'Data Analysis', icon: 'chart', purpose: 'History, cross-module analysis and data readiness.' },
  { slug: 'prediction', label: 'Prediction', icon: 'trend', purpose: 'Forecasts, baselines and what-if scenarios.' },
  { slug: 'alerts', label: 'Alerts', icon: 'bell', purpose: 'Rule-derived alerts and data notices.' },
  { slug: 'ai-explanation', label: 'AI Explanation', icon: 'tree', purpose: 'Why a result occurred, from data, rules and limitations.' },
  { slug: 'reports', label: 'Reports', icon: 'file', purpose: 'Build a printable snapshot with sources and limitations.' },
]

export function isSectionSlug(value: string | undefined): value is SectionSlug {
  return SECTIONS.some((s) => s.slug === value)
}

/** Sections that have limited or no data for a manager (shown as a dot in the sidebar). */
export const SECTION_NOTES: Record<ManagerSlug, Partial<Record<SectionSlug, { level: 'limited' | 'unavailable'; text: string }>>> = {
  weather: { prediction: { level: 'limited', text: 'Baseline models only' } },
  flood: {
    'live-monitoring': { level: 'limited', text: 'No live river or flood feed' },
    prediction: { level: 'limited', text: 'Rainfall indicator only, no flood prediction' },
  },
  traffic: {
    'live-monitoring': { level: 'unavailable', text: 'No verified live traffic data' },
    'data-analysis': { level: 'limited', text: 'Road network and documented events only' },
    prediction: { level: 'unavailable', text: 'No traffic forecasts are possible (no data). What-if scenarios still work.' },
  },
  parking: {
    'live-monitoring': { level: 'unavailable', text: 'No verified live parking data' },
    'data-analysis': { level: 'limited', text: 'Catalogue and documented events only' },
    prediction: { level: 'unavailable', text: 'No parking forecasts are possible (no data). What-if scenarios still work.' },
  },
}

export function managerFromRole(role: string): ManagerSlug | null {
  const hit = MANAGER_ORDER.find((s) => MANAGERS[s].role === role)
  return hit ?? null
}

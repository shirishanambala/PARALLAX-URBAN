/** Application-wide constants. There is exactly ONE study area. */

export const APP_NAME = 'PARALLAX-URBAN'
export const TAGLINE = 'AI-Driven Counterfactual Digital Twin for Urban Decision Intelligence'

/**
 * Base URL of the backend. Empty (the default) means "same origin": in development the Vite
 * dev server proxies /api and /health to FastAPI, which keeps the session cookie same-site.
 * Set VITE_API_BASE_URL only when the API is served from the same site by a reverse proxy.
 */
export const API_BASE: string = ((import.meta.env.VITE_API_BASE_URL as string | undefined) ?? '').replace(/\/+$/, '')

export const STUDY_AREA = {
  name: 'Ajit Singh Nagar, Vijayawada',
  fullName: 'Ajit Singh Nagar, Vijayawada, Andhra Pradesh, India',
  bbox: { minLon: 80.6304977, minLat: 16.5294512, maxLon: 80.6504977, maxLat: 16.5494512 },
  center: [16.5394512, 80.6404977] as [number, number],
  areaKm2: 4.8,
  boundaryNote: 'OSM neighbourhood node bounding box (not an official administrative boundary)',
} as const

/** Grey "context only" margin around the study area on maps (km). Set to 0 to lock maps to the area itself. */
export const CONTEXT_MARGIN_KM: number = Number((import.meta.env.VITE_CONTEXT_MARGIN_KM as string | undefined) ?? '2')

/** Map tiles are configurable for deployment (tile providers have their own usage terms). */
export const TILE_URL: string =
  (import.meta.env.VITE_TILE_URL as string | undefined) ?? 'https://tile.openstreetmap.org/{z}/{x}/{y}.png'
export const TILE_ATTRIBUTION: string =
  (import.meta.env.VITE_TILE_ATTRIBUTION as string | undefined) ??
  '&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a> contributors'

export const RULE_BASED_LABEL = 'Rule-Based – No LLM'
export const PROVISIONAL_NOTE =
  'Thresholds are provisional (derived from a single event) and have not been validated by a domain expert. This is not an official warning.'

/** True when VITE_API_BASE_URL points at a different origin: the browser then will not send the session cookie. */
export const CROSS_ORIGIN_API: boolean = (() => {
  if (!API_BASE || typeof window === 'undefined') return false
  try { return new URL(API_BASE, window.location.href).origin !== window.location.origin } catch { return false }
})()

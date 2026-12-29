/** Backend base URL. Override with VITE_API_BASE_URL in frontend/.env */
export const API_BASE: string = (
  (import.meta.env.VITE_API_BASE_URL as string | undefined) ?? 'http://127.0.0.1:8000'
).replace(/\/+$/, '')

export const STUDY_AREA = {
  project: 'PARALLAX-URBAN',
  tagline: 'AI-Driven Counterfactual Digital Twin for Urban Decision Intelligence',
  name: 'Ajit Singh Nagar, Vijayawada, Andhra Pradesh',
  center: [16.5394512, 80.6404977] as [number, number],
}

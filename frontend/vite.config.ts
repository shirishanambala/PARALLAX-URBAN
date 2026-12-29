import react from '@vitejs/plugin-react'
import { defineConfig } from 'vite'

// PARALLAX-URBAN: the browser talks to ONE origin. During development (and `vite preview`) Vite forwards
// /api and /health to the FastAPI backend, so the session cookie is same-site and no CORS is involved.
// Override the backend address with VITE_DEV_BACKEND_URL if it does not run on 127.0.0.1:8000.
const backend = process.env.VITE_DEV_BACKEND_URL ?? 'http://127.0.0.1:8000'
const proxy = { '/api': backend, '/health': backend }

// https://vite.dev/config/
export default defineConfig({
  plugins: [react()],
  server: { proxy },
  preview: { proxy },
})

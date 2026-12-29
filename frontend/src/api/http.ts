import { API_BASE } from '../config/app'

export class ApiError extends Error {
  status: number
  code: string
  errors: { field: string; message: string }[]
  retryAfter?: number
  constructor(status: number, code: string, message: string, errors: { field: string; message: string }[] = [], retryAfter?: number) {
    super(message)
    this.name = 'ApiError'
    this.status = status
    this.code = code
    this.errors = errors
    this.retryAfter = retryAfter
  }
}

type AuthEvent = 'unauthenticated' | 'forbidden'
const listeners = new Set<(event: AuthEvent) => void>()
export function onAuthEvent(fn: (event: AuthEvent) => void): () => void {
  listeners.add(fn)
  return () => listeners.delete(fn)
}

let csrfToken: string | null = null
export function setCsrfToken(token: string | null): void {
  csrfToken = token
}

let lastActivity = Date.now()
export const getLastApiActivity = (): number => lastActivity
export const touchApiActivity = (): void => {
  lastActivity = Date.now()
}

type Query = Record<string, string | number | boolean | undefined | null>

export interface RequestOptions {
  body?: unknown
  query?: Query
  signal?: AbortSignal
}

function buildUrl(path: string, query?: Query): string {
  let url = `${API_BASE}${path}`
  if (query) {
    const params = new URLSearchParams()
    for (const [key, value] of Object.entries(query)) {
      if (value !== undefined && value !== null && value !== '') params.set(key, String(value))
    }
    const qs = params.toString()
    if (qs) url += `?${qs}`
  }
  return url
}

export async function request<T>(method: string, path: string, options: RequestOptions = {}): Promise<T> {
  const headers: Record<string, string> = { Accept: 'application/json' }
  const unsafe = method !== 'GET' && method !== 'HEAD'
  if (options.body !== undefined) headers['Content-Type'] = 'application/json'
  if (unsafe) {
    headers['X-Requested-With'] = 'PARALLAX-URBAN'
    if (csrfToken) headers['X-CSRF-Token'] = csrfToken
  }
  let response: Response
  try {
    response = await fetch(buildUrl(path, options.query), {
      method,
      headers,
      credentials: 'same-origin',
      body: options.body !== undefined ? JSON.stringify(options.body) : undefined,
      signal: options.signal,
    })
  } catch (error) {
    if (error instanceof DOMException && error.name === 'AbortError') throw error
    throw new ApiError(0, 'network', 'The server could not be reached. Check that the backend is running.')
  }

  let payload: unknown = null
  const text = await response.text()
  if (text) {
    try {
      payload = JSON.parse(text)
    } catch {
      payload = null
    }
  }

  if (!response.ok) {
    const body = (payload ?? {}) as { detail?: unknown; code?: string; errors?: { field: string; message: string }[]; error?: string }
    const message = typeof body.detail === 'string' ? body.detail : typeof body.error === 'string' ? body.error : `Request failed (HTTP ${response.status}).`
    const code = body.code ?? `http_${response.status}`
    const authFlow = path === '/api/auth/login' || path === '/api/auth/me'
    if (response.status === 401 && !authFlow) listeners.forEach((fn) => fn('unauthenticated'))
    if (response.status === 403 && code === 'forbidden') listeners.forEach((fn) => fn('forbidden'))
    const retry = Number(response.headers.get('Retry-After'))
    throw new ApiError(response.status, code, message, body.errors ?? [], Number.isFinite(retry) && retry > 0 ? retry : undefined)
  }
  if (path !== '/api/auth/me' && path !== '/health') touchApiActivity()
  return payload as T
}

export const get = <T,>(path: string, options?: RequestOptions) => request<T>('GET', path, options)
export const post = <T,>(path: string, body?: unknown, options?: RequestOptions) => request<T>('POST', path, { ...options, body })

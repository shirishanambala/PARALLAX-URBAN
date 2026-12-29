import { createContext, useCallback, useContext, useEffect, useMemo, useRef, useState } from 'react'
import type { ReactNode } from 'react'
import { api } from '../api/endpoints'
import { ApiError, getLastApiActivity, onAuthEvent, setCsrfToken, touchApiActivity } from '../api/http'
import type { ManagerProfile, SessionPayload } from '../api/types'
import type { ManagerSlug } from '../config/managers'
import { clearQueryCache } from '../data/query'
import { navigate } from '../router/router'

interface AuthState {
  status: 'checking' | 'anonymous' | 'authenticated'
  manager: ManagerProfile | null
  idleTimeoutSeconds: number
  notice: string | null
}

interface AuthApi extends AuthState {
  login: (slug: ManagerSlug, managerId: string, password: string) => Promise<void>
  logout: () => Promise<void>
  clearNotice: () => void
  /** Seconds until the idle timeout, or null when it is not close. */
  idleWarningSeconds: number | null
  staySignedIn: () => Promise<void>
}

const AuthContext = createContext<AuthApi | null>(null)

export function useAuth(): AuthApi {
  const ctx = useContext(AuthContext)
  if (!ctx) throw new Error('useAuth must be used inside <AuthProvider>')
  return ctx
}

const WARN_BEFORE_SECONDS = 120

export function AuthProvider({ children }: { children: ReactNode }) {
  const [state, setState] = useState<AuthState>({ status: 'checking', manager: null, idleTimeoutSeconds: 1800, notice: null })
  const [idleWarning, setIdleWarning] = useState<number | null>(null)
  const lastSlug = useRef<ManagerSlug | null>(null)

  const apply = useCallback((payload: SessionPayload) => {
    setCsrfToken(payload.csrf_token)
    touchApiActivity()
    lastSlug.current = payload.manager.manager
    setState({ status: 'authenticated', manager: payload.manager, idleTimeoutSeconds: payload.session.idle_timeout_seconds, notice: null })
  }, [])

  const expire = useCallback((notice: string) => {
    const slug = lastSlug.current
    setCsrfToken(null)
    clearQueryCache()
    setIdleWarning(null)
    setState({ status: 'anonymous', manager: null, idleTimeoutSeconds: 1800, notice })
    navigate(slug ? `/login/${slug}` : '/select', { replace: true })
  }, [])

  // Restore the session on page load (the cookie is HttpOnly, so only the server knows).
  useEffect(() => {
    let cancelled = false
    api.auth.me().then(
      (payload) => { if (!cancelled) apply(payload) },
      () => { if (!cancelled) setState((s) => ({ ...s, status: 'anonymous' })) },
    )
    return () => { cancelled = true }
  }, [apply])

  // Any protected call that returns 401 means the session ended on the server.
  useEffect(() => onAuthEvent((event) => {
    if (event === 'unauthenticated') expire('Your session ended. Please sign in again.')
  }), [expire])

  // Idle warning: the server expires a session after a period without API activity.
  useEffect(() => {
    if (state.status !== 'authenticated') return
    const timer = window.setInterval(() => {
      const idleFor = (Date.now() - getLastApiActivity()) / 1000
      const remaining = state.idleTimeoutSeconds - idleFor
      if (remaining <= 0) expire('You were signed out after a period of inactivity.')
      else setIdleWarning(remaining <= WARN_BEFORE_SECONDS ? Math.ceil(remaining) : null)
    }, 5000)
    return () => window.clearInterval(timer)
  }, [state.status, state.idleTimeoutSeconds, expire])

  const login = useCallback(async (slug: ManagerSlug, managerId: string, password: string) => {
    const payload = await api.auth.login(slug, managerId, password)
    clearQueryCache()
    apply(payload)
  }, [apply])

  const logout = useCallback(async () => {
    const slug = lastSlug.current
    try { await api.auth.logout() } catch (error) {
      if (!(error instanceof ApiError) || error.status !== 401) console.warn('Logout request failed', error)
    }
    setCsrfToken(null)
    clearQueryCache()
    setIdleWarning(null)
    setState({ status: 'anonymous', manager: null, idleTimeoutSeconds: 1800, notice: null })
    navigate(slug ? `/login/${slug}` : '/select', { replace: true })
  }, [])

  const staySignedIn = useCallback(async () => {
    const payload = await api.auth.me()
    apply(payload)
    touchApiActivity()
    setIdleWarning(null)
  }, [apply])

  const value = useMemo<AuthApi>(() => ({
    ...state, login, logout, staySignedIn, idleWarningSeconds: idleWarning,
    clearNotice: () => setState((s) => ({ ...s, notice: null })),
  }), [state, login, logout, staySignedIn, idleWarning])

  return <AuthContext.Provider value={value}>{children}</AuthContext.Provider>
}

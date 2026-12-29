import { useCallback, useEffect, useRef, useSyncExternalStore } from 'react'

/**
 * Small request cache: de-duplicates in-flight requests, keeps results for a while, supports
 * polling and manual refetch, and is cleared on sign-out so one manager's data never lingers
 * for the next. (No third-party library: nothing new to install or verify against React 19.)
 */

export interface QueryState<T> {
  status: 'loading' | 'success' | 'error'
  data: T | undefined
  error: Error | undefined
  updatedAt: number
  isFetching: boolean
}

interface Entry {
  snapshot: QueryState<unknown>
  listeners: Set<() => void>
  controller?: AbortController
}

const cache = new Map<string, Entry>()
const IDLE: QueryState<never> = { status: 'loading', data: undefined, error: undefined, updatedAt: 0, isFetching: false }

function entryFor(key: string): Entry {
  let entry = cache.get(key)
  if (!entry) {
    entry = { snapshot: IDLE, listeners: new Set() }
    cache.set(key, entry)
  }
  return entry
}

function publish(entry: Entry, next: QueryState<unknown>): void {
  entry.snapshot = next
  entry.listeners.forEach((fn) => fn())
}

async function run<T>(key: string, fetcher: (signal: AbortSignal) => Promise<T>): Promise<void> {
  const entry = entryFor(key)
  if (entry.snapshot.isFetching) return
  const controller = new AbortController()
  entry.controller = controller
  publish(entry, { ...entry.snapshot, isFetching: true })
  try {
    const data = await fetcher(controller.signal)
    publish(entry, { status: 'success', data, error: undefined, updatedAt: Date.now(), isFetching: false })
  } catch (error) {
    if (error instanceof DOMException && error.name === 'AbortError') {
      publish(entry, { ...entry.snapshot, isFetching: false })
      return
    }
    publish(entry, {
      status: entry.snapshot.data !== undefined ? 'success' : 'error', // keep last good data visible, but flag the error
      data: entry.snapshot.data,
      error: error instanceof Error ? error : new Error(String(error)),
      updatedAt: entry.snapshot.updatedAt,
      isFetching: false,
    })
  }
}

export function clearQueryCache(): void {
  cache.forEach((entry) => entry.controller?.abort())
  cache.clear()
}

export interface QueryOptions {
  /** Treat cached data younger than this as fresh (ms). Default 60 s. */
  staleMs?: number
  /** Re-fetch on an interval (ms). Never poll faster than the backend cache (10 minutes for weather). */
  refetchIntervalMs?: number
  enabled?: boolean
}

export interface QueryResult<T> extends QueryState<T> {
  refetch: () => void
}

export function useQuery<T>(key: string | null, fetcher: (signal: AbortSignal) => Promise<T>, options: QueryOptions = {}): QueryResult<T> {
  const { staleMs = 60_000, refetchIntervalMs, enabled = true } = options
  const fetcherRef = useRef(fetcher)
  fetcherRef.current = fetcher
  const active = enabled && key !== null

  const subscribe = useCallback(
    (onChange: () => void) => {
      if (key === null) return () => {}
      const entry = entryFor(key)
      entry.listeners.add(onChange)
      return () => entry.listeners.delete(onChange)
    },
    [key],
  )
  const getSnapshot = useCallback(() => (key === null ? (IDLE as QueryState<unknown>) : entryFor(key).snapshot), [key])
  const snapshot = useSyncExternalStore(subscribe, getSnapshot, getSnapshot) as QueryState<T>

  useEffect(() => {
    if (!active || key === null) return
    const entry = entryFor(key)
    const fresh = entry.snapshot.updatedAt > 0 && Date.now() - entry.snapshot.updatedAt < staleMs && entry.snapshot.status === 'success' && !entry.snapshot.error
    if (!fresh) void run(key, (s) => fetcherRef.current(s))
    if (!refetchIntervalMs) return
    const timer = window.setInterval(() => void run(key, (s) => fetcherRef.current(s)), refetchIntervalMs)
    return () => window.clearInterval(timer)
  }, [active, key, staleMs, refetchIntervalMs])

  const refetch = useCallback(() => {
    if (key !== null) void run(key, (s) => fetcherRef.current(s))
  }, [key])

  return { ...snapshot, refetch }
}

import { useCallback, useEffect, useState } from 'react'
import { errorMessage } from '../api/client'

interface State<T> {
  data: T | null
  error: string | null
  loading: boolean
}

/** Runs a (module-level, stable) fetcher on mount and exposes reload(). */
export function useApi<T>(fetcher: (signal: AbortSignal) => Promise<T>) {
  const [state, setState] = useState<State<T>>({ data: null, error: null, loading: true })
  const [tick, setTick] = useState(0)

  useEffect(() => {
    const ctrl = new AbortController()
    setState((s) => ({ ...s, loading: true, error: null }))
    fetcher(ctrl.signal)
      .then((data) => setState({ data, error: null, loading: false }))
      .catch((err: unknown) => {
        if (ctrl.signal.aborted) return
        setState({ data: null, error: errorMessage(err), loading: false })
      })
    return () => ctrl.abort()
  }, [fetcher, tick])

  const reload = useCallback(() => setTick((t) => t + 1), [])
  return { ...state, reload }
}

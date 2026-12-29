import { useCallback } from 'react'
import { navigate, useLocation } from '../router/router'

/** Tab state kept in the URL (?tab=...), so tabs can be bookmarked and survive reloads. */
export function useTab<T extends string>(allowed: readonly T[], fallback: T): [T, (t: T) => void] {
  const { pathname, search } = useLocation()
  const raw = new URLSearchParams(search).get('tab')
  const value = (allowed as readonly string[]).includes(raw ?? '') ? (raw as T) : fallback
  const set = useCallback((t: T) => navigate(`${pathname}?tab=${t}`, { replace: true }), [pathname])
  return [value, set]
}

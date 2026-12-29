import { createContext, useCallback, useContext, useEffect, useSyncExternalStore } from 'react'
import type { AnchorHTMLAttributes, MouseEvent, ReactNode } from 'react'

/** A very small History-API router (path params, links, redirects). No dependency to install. */

const NAV_EVENT = 'pu:navigate'

function subscribe(onChange: () => void): () => void {
  window.addEventListener('popstate', onChange)
  window.addEventListener(NAV_EVENT, onChange)
  return () => {
    window.removeEventListener('popstate', onChange)
    window.removeEventListener(NAV_EVENT, onChange)
  }
}

const getPath = (): string => window.location.pathname + window.location.search

export function navigate(to: string, options: { replace?: boolean } = {}): void {
  if (to === getPath()) return
  if (options.replace) window.history.replaceState(null, '', to)
  else window.history.pushState(null, '', to)
  window.dispatchEvent(new Event(NAV_EVENT))
  window.scrollTo(0, 0)
}

export function useLocation(): { pathname: string; search: string } {
  const full = useSyncExternalStore(subscribe, getPath, getPath)
  const q = full.indexOf('?')
  return q === -1 ? { pathname: full, search: '' } : { pathname: full.slice(0, q), search: full.slice(q) }
}

export type Params = Record<string, string>

/** Match a pattern like "/dashboard/:manager/:section?" against a pathname. */
export function matchPath(pattern: string, pathname: string): Params | null {
  const p = pattern.split('/').filter(Boolean)
  const s = pathname.split('/').filter(Boolean)
  const params: Params = {}
  for (let i = 0; i < p.length; i++) {
    const seg = p[i]
    if (seg === '*') return params
    const optional = seg.endsWith('?')
    const name = seg.startsWith(':') ? seg.slice(1).replace('?', '') : null
    if (s[i] === undefined) {
      if (optional) return params
      return null
    }
    if (name) params[name] = decodeURIComponent(s[i])
    else if (seg !== s[i]) return null
  }
  return s.length === p.length ? params : null
}

const ParamsContext = createContext<Params>({})
export const useParams = (): Params => useContext(ParamsContext)

export interface RouteDef {
  path: string
  render: (params: Params) => ReactNode
}

export function Routes({ routes, fallback }: { routes: RouteDef[]; fallback: ReactNode }) {
  const { pathname } = useLocation()
  for (const route of routes) {
    const params = matchPath(route.path, pathname)
    if (params) return <ParamsContext.Provider value={params}>{route.render(params)}</ParamsContext.Provider>
  }
  return <>{fallback}</>
}

export function Redirect({ to }: { to: string }) {
  useEffect(() => navigate(to, { replace: true }), [to])
  return null
}

interface LinkProps extends Omit<AnchorHTMLAttributes<HTMLAnchorElement>, 'href'> {
  to: string
}
export function Link({ to, onClick, children, ...rest }: LinkProps) {
  const handle = useCallback(
    (event: MouseEvent<HTMLAnchorElement>) => {
      onClick?.(event)
      if (event.defaultPrevented || event.button !== 0 || event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return
      event.preventDefault()
      navigate(to)
    },
    [onClick, to],
  )
  return (
    <a href={to} onClick={handle} {...rest}>
      {children}
    </a>
  )
}

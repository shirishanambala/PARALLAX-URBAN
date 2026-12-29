import { Suspense, lazy } from 'react'
import { AuthProvider, useAuth } from './auth/AuthContext'
import { isManagerSlug, isSectionSlug, managerFromRole } from './config/managers'
import { ErrorBoundary } from './components/ui/ErrorBoundary'
import { Loading } from './components/ui/kit'
import Forbidden from './pages/Forbidden'
import Login from './pages/Login'
import NotFound from './pages/NotFound'
import SelectManager from './pages/SelectManager'
import Welcome from './pages/Welcome'
import { Redirect, Routes, useLocation } from './router/router'
import type { RouteDef } from './router/router'

const DashboardShell = lazy(() => import('./layouts/DashboardShell'))

function Splash() {
  return <div className="public on-dark" style={{ display: 'grid', placeItems: 'center', minHeight: '100vh' }}><Loading label="Starting…" /></div>
}

function DashboardRoute({ manager, section }: { manager?: string; section?: string }) {
  const auth = useAuth()
  const { pathname } = useLocation()
  if (!isManagerSlug(manager)) return <NotFound />
  if (auth.status === 'checking') return <Splash />
  if (auth.status === 'anonymous' || !auth.manager) return <Redirect to={`/login/${manager}?next=${encodeURIComponent(pathname)}`} />
  if (managerFromRole(auth.manager.role) !== manager) return <Redirect to="/forbidden" />
  if (!isSectionSlug(section)) return <Redirect to={`/dashboard/${manager}/overview`} />
  return (
    <Suspense fallback={<Splash />}>
      <DashboardShell manager={manager} section={section} />
    </Suspense>
  )
}

function DashboardEntry() {
  const auth = useAuth()
  if (auth.status === 'checking') return <Splash />
  const own = auth.manager ? managerFromRole(auth.manager.role) : null
  return <Redirect to={own ? `/dashboard/${own}/overview` : '/select'} />
}

const routes: RouteDef[] = [
  { path: '/', render: () => <Welcome /> },
  { path: '/select', render: () => <SelectManager /> },
  { path: '/login/:manager', render: () => <Login /> },
  { path: '/dashboard', render: () => <DashboardEntry /> },
  { path: '/dashboard/:manager/:section?', render: (p) => <DashboardRoute manager={p.manager} section={p.section} /> },
  { path: '/forbidden', render: () => <ForbiddenGate /> },
]

function ForbiddenGate() {
  const auth = useAuth()
  if (auth.status === 'checking') return <Splash />
  if (auth.status === 'anonymous') return <Redirect to="/select" />
  return <Forbidden />
}

export default function App() {
  return (
    <ErrorBoundary>
      <AuthProvider>
        <a className="skip-link" href="#main">Skip to content</a>
        <Routes routes={routes} fallback={<NotFound />} />
      </AuthProvider>
    </ErrorBoundary>
  )
}

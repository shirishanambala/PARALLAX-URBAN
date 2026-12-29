import { useEffect, useState } from 'react'
import { api } from '../api/endpoints'
import { STUDY_AREA } from '../config'
import { Icon, type IconName } from './Icon'

export type PageId =
  | 'overview' | 'weather' | 'flood' | 'traffic' | 'parking'
  | 'events' | 'prediction' | 'twin' | 'scenario' | 'risk'

export const NAV: { id: PageId; label: string; icon: IconName; group: 'monitor' | 'analyse' }[] = [
  { id: 'overview', label: 'Overview', icon: 'overview', group: 'monitor' },
  { id: 'weather', label: 'Weather Intelligence', icon: 'weather', group: 'monitor' },
  { id: 'flood', label: 'Flood Monitoring', icon: 'flood', group: 'monitor' },
  { id: 'traffic', label: 'Traffic Intelligence', icon: 'traffic', group: 'monitor' },
  { id: 'parking', label: 'Smart Parking', icon: 'parking', group: 'monitor' },
  { id: 'events', label: 'Events & Incidents', icon: 'events', group: 'monitor' },
  { id: 'prediction', label: 'Rainfall Prediction', icon: 'chart', group: 'monitor' },
  { id: 'twin', label: 'Digital Twin GIS', icon: 'map', group: 'analyse' },
  { id: 'scenario', label: 'Scenario Analysis', icon: 'scenario', group: 'analyse' },
  { id: 'risk', label: 'Risk & Decision Support', icon: 'risk', group: 'analyse' },
]

type Health = 'checking' | 'online' | 'offline'

function useBackendHealth(): Health {
  const [h, setH] = useState<Health>('checking')
  useEffect(() => {
    let alive = true
    const check = () =>
      api.health().then(() => alive && setH('online')).catch(() => alive && setH('offline'))
    check()
    const id = setInterval(check, 30000)
    return () => {
      alive = false
      clearInterval(id)
    }
  }, [])
  return h
}

export function Layout({
  page,
  onNavigate,
  children,
}: {
  page: PageId
  onNavigate: (p: PageId) => void
  children: React.ReactNode
}) {
  const [open, setOpen] = useState(false)
  const health = useBackendHealth()
  const current = NAV.find((n) => n.id === page)

  const go = (p: PageId) => {
    onNavigate(p)
    setOpen(false)
  }

  const renderGroup = (group: 'monitor' | 'analyse', title: string) => (
    <div className="nav-group">
      <div className="nav-group-title">{title}</div>
      {NAV.filter((n) => n.group === group).map((n) => (
        <button
          key={n.id}
          className={page === n.id ? 'nav-item active' : 'nav-item'}
          aria-current={page === n.id ? 'page' : undefined}
          onClick={() => go(n.id)}
        >
          <Icon name={n.icon} />
          <span>{n.label}</span>
        </button>
      ))}
    </div>
  )

  return (
    <div className="shell">
      <aside className={open ? 'sidebar open' : 'sidebar'}>
        <div className="brand">
          <div className="brand-mark" aria-hidden="true">P</div>
          <div>
            <div className="brand-name">{STUDY_AREA.project}</div>
            <div className="brand-sub">Urban Intelligence</div>
          </div>
        </div>
        <nav>
          {renderGroup('monitor', 'Monitoring')}
          {renderGroup('analyse', 'Analysis')}
        </nav>
        <div className="sidebar-foot">
          <div>Study area</div>
          <strong>Ajit Singh Nagar</strong>
          <span>Vijayawada, Andhra Pradesh</span>
        </div>
      </aside>
      {open && <div className="scrim" onClick={() => setOpen(false)} />}

      <div className="main">
        <header className="topbar">
          <button className="icon-btn menu-btn" onClick={() => setOpen(true)} aria-label="Open navigation">
            <Icon name="menu" />
          </button>
          <div className="topbar-title">{current?.label}</div>
          <div className="topbar-right">
            <span className="topbar-area">{STUDY_AREA.tagline}</span>
            <span className={`status-pill status-${health}`}>
              <i /> Backend {health === 'checking' ? 'checking' : health}
            </span>
          </div>
        </header>
        <main className="content">{children}</main>
        <footer className="footer">
          Data sources: Open-Meteo, OpenStreetMap, APSDMA, CWC, NRSC/ISRO, NTR Police, research datasets.
          Model-based and documented data are labelled as such; no live feed is implied where none exists.
        </footer>
      </div>
    </div>
  )
}

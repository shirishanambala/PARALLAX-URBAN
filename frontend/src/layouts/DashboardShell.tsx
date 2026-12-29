import { Suspense, lazy, useState } from 'react'
import type { ComponentType } from 'react'
import { api } from '../api/endpoints'
import { useAuth } from '../auth/AuthContext'
import { Button, Drawer, Loading } from '../components/ui/kit'
import { ErrorBoundary } from '../components/ui/ErrorBoundary'
import { Icon } from '../components/ui/Icon'
import { LogoMark } from '../components/ui/LogoMark'
import { APP_NAME, STUDY_AREA } from '../config/app'
import { MANAGERS, SECTIONS, SECTION_NOTES } from '../config/managers'
import type { ManagerSlug, SectionSlug } from '../config/managers'
import { useQuery } from '../data/query'
import { DashboardProvider } from '../dashboard/context'
import { Link } from '../router/router'

const SECTION_VIEWS: Record<SectionSlug, ComponentType<{ manager: ManagerSlug }>> = {
  overview: lazy(() => import('../dashboard/sections/Overview')),
  'live-monitoring': lazy(() => import('../dashboard/sections/LiveMonitoring')),
  'data-analysis': lazy(() => import('../dashboard/sections/DataAnalysis')),
  prediction: lazy(() => import('../dashboard/sections/Prediction')),
  alerts: lazy(() => import('../dashboard/sections/Alerts')),
  'ai-explanation': lazy(() => import('../dashboard/sections/Explanation')),
  reports: lazy(() => import('../dashboard/sections/Reports')),
}

const BOTTOM: SectionSlug[] = ['overview', 'live-monitoring', 'prediction', 'alerts']

export default function DashboardShell({ manager, section }: { manager: ManagerSlug; section: SectionSlug }) {
  const auth = useAuth()
  const def = MANAGERS[manager]
  const [more, setMore] = useState(false)
  const health = useQuery('health', (s) => api.health(s), { staleMs: 20_000, refetchIntervalMs: 60_000 })
  const online = health.status === 'success' && !health.error
  const meta = SECTIONS.find((s) => s.slug === section)!
  const View = SECTION_VIEWS[section]
  const note = SECTION_NOTES[manager][section]

  return (
    <DashboardProvider manager={manager}>
      <div className="shell" style={{ ['--accent' as string]: def.accent, ['--accent-ink' as string]: def.accentInk }}>
        <aside className="sidebar" aria-label="Manager navigation">
          <Link to="/" className="wordmark"><LogoMark size={30} /><span>{APP_NAME}</span></Link>
          <div className="side-manager">
            <span className="tile" style={{ background: def.accent }}><Icon name={def.icon} size={20} /></span>
            <div><strong>{def.name}</strong><small>{auth.manager?.manager_id}</small></div>
          </div>
          <nav className="side-nav">
            {SECTIONS.map((s) => {
              const n = SECTION_NOTES[manager][s.slug]
              return (
                <Link key={s.slug} to={`/dashboard/${manager}/${s.slug}`} className="side-link" aria-current={s.slug === section ? 'page' : undefined} title={n ? n.text : s.label}>
                  <Icon name={s.icon} size={20} /><span className="label">{s.label}</span>
                  {n && <span className={`dot dot-${n.level}`} role="img" aria-label={n.level === 'unavailable' ? `Unavailable: ${n.text}` : `Limited data: ${n.text}`} />}
                </Link>
              )
            })}
          </nav>
          <div className="side-foot"><Button icon="logout" onClick={() => void auth.logout()}><span>Sign out</span></Button></div>
        </aside>

        <div className="main">
          {auth.idleWarningSeconds !== null && (
            <div className="idle-banner" role="alert">
              <Icon name="clock" size={18} /> Your session will end in about {auth.idleWarningSeconds} seconds because of inactivity.
              <Button small variant="primary" onClick={() => void auth.staySignedIn()}>Stay signed in</Button>
            </div>
          )}
          <header className="topbar">
            <div className="crumbs">{APP_NAME} / {def.name} / <strong>{meta.label}</strong></div>
            <span className="area-chip" title={STUDY_AREA.boundaryNote}><Icon name="pin" size={15} /> {STUDY_AREA.name}</span>
            <span className="pill-status" title="Backend health"><i className={health.status === 'loading' ? 'wait' : online ? 'ok' : 'bad'} />{health.status === 'loading' ? 'Checking' : online ? 'Backend online' : 'Backend not reachable'}</span>
            <div className="who"><span className="who-id"><Icon name="user" size={16} /> {auth.manager?.manager_id}</span><Button small icon="logout" onClick={() => void auth.logout()} className="more-btn-hide">Sign out</Button></div>
          </header>
          <main id="main" className="content">
            <div className="page-head">
              <h1>{meta.label}</h1>
              <p>{meta.purpose}</p>
              {note && <p className="small" style={{ marginTop: 8 }}><span className={`badge ${note.level === 'unavailable' ? 'ev-unavailable' : 'st-partial'}`}>{note.level === 'unavailable' ? 'Unavailable' : 'Limited data'}</span> {note.text}</p>}
            </div>
            <ErrorBoundary key={`${manager}-${section}`} label={meta.label}>
              <Suspense fallback={<Loading />}><View manager={manager} /></Suspense>
            </ErrorBoundary>
          </main>
        </div>

        <nav className="bottombar" aria-label="Sections">
          {BOTTOM.map((slug) => {
            const s = SECTIONS.find((x) => x.slug === slug)!
            return <Link key={slug} to={`/dashboard/${manager}/${slug}`} aria-current={slug === section ? 'page' : undefined}><Icon name={s.icon} size={22} />{s.label.replace('Live Monitoring', 'Live')}</Link>
          })}
          <button type="button" onClick={() => setMore(true)} aria-haspopup="dialog"><Icon name="menu" size={22} />More</button>
        </nav>
        <Drawer open={more} onClose={() => setMore(false)} title="More">
          <div className="stack">
            {SECTIONS.filter((s) => !BOTTOM.includes(s.slug)).map((s) => <Link key={s.slug} to={`/dashboard/${manager}/${s.slug}`} className="btn btn-secondary" style={{ width: '100%' }} onClick={() => setMore(false)}><Icon name={s.icon} />{s.label}</Link>)}
            <Button icon="logout" onClick={() => void auth.logout()} style={{ width: '100%' }}>Sign out</Button>
          </div>
        </Drawer>
      </div>
    </DashboardProvider>
  )
}

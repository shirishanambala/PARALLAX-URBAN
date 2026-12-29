import { api } from '../api/endpoints'
import { APP_NAME, STUDY_AREA, TAGLINE } from '../config/app'
import { useQuery } from '../data/query'
import { LogoMark } from '../components/ui/LogoMark'
import { Icon } from '../components/ui/Icon'
import { Link } from '../router/router'

export default function Welcome() {
  const health = useQuery('health', (s) => api.health(s), { staleMs: 20_000, refetchIntervalMs: 60_000 })
  const online = health.status === 'success' && !health.error
  return (
    <div className="public welcome-city">
      <div className="public-inner">
        <header className="pub-header">
          <Link to="/" className="wordmark"><LogoMark /> {APP_NAME}</Link>
          <nav className="pub-nav" aria-label="Main">
            <a className="plain" href="#how">How it works</a>
            <Link to="/select" className="btn btn-primary btn-small">Choose a manager</Link>
          </nav>
        </header>

        <section className="hero" aria-labelledby="hero-title">
          <div>
            <span className="pill"><Icon name="pin" size={16} /> {STUDY_AREA.name}</span>
            <h1 id="hero-title">A <span className="grad-text">counterfactual digital twin</span> for urban decision intelligence</h1>
            <p className="lead">{TAGLINE}. One shared intelligence layer for {STUDY_AREA.name}, seen through four manager workspaces: weather, flood, traffic and parking.</p>
            <div className="hero-actions">
              <Link to="/select" className="btn btn-primary">Enter the platform <Icon name="arrow" size={18} /></Link>
              <a href="#how" className="btn btn-secondary">How it works</a>
            </div>
          </div>
        </section>

        <section className="band" id="how" aria-labelledby="how-title">
          <h2 id="how-title">One shared intelligence, four manager lenses</h2>
          <p className="sub">Every manager works from the same data and the same rule-based engine. Each sees full detail for their own domain and a short headline for the others.</p>
          <div className="flow">
            <div className="flow-col">
              <h3>Real data sources</h3>
              <ul><li>Weather: live and historical rainfall</li><li>Flood: mapped hazard layers, documented events</li><li>Traffic and parking: road network, source catalogues</li><li>Events and GIS for the study area</li></ul>
            </div>
            <div className="flow-arrow"><Icon name="arrow" size={26} /></div>
            <div className="flow-col flow-engine">
              <h3>Shared intelligence engine</h3>
              <ul><li>Cross-module signals</li><li>What-if scenarios against a baseline</li><li>Impact assessment with evidence and limits</li><li>Explanations and alerts from stated rules</li></ul>
            </div>
            <div className="flow-arrow"><Icon name="arrow" size={26} /></div>
            <div className="flow-col">
              <h3>Four role-based lenses</h3>
              <ul><li>Weather Manager</li><li>Flood Manager</li><li>Traffic Manager</li><li>Parking Manager</li></ul>
            </div>
          </div>
        </section>

        <section className="band" aria-labelledby="trust-title">
          <h2 id="trust-title">Honest by design</h2>
          <div className="trust">
            <div><h3>Real data only</h3><p>Where verified traffic or parking data does not exist, the platform says so and shows what would unlock it. It never invents live figures.</p></div>
            <div><h3>Evidence on every result</h3><p>Each figure is marked live, documented, derived or rule-based, with its data window and limitations. Confidence is an evidence grade, not a made-up percentage.</p></div>
            <div><h3>Rule-based explanations</h3><p>Explanations come from stated rules and data. This platform does not use a large language model.</p></div>
          </div>
        </section>

        <footer className="pub-footer">
          <span>Study area: {STUDY_AREA.fullName}. One area only.</span>
          <span className="pill-status" style={{ marginLeft: 'auto' }}>
            <i className={health.status === 'loading' ? 'wait' : online ? 'ok' : 'bad'} />
            {health.status === 'loading' ? 'Checking backend…' : online ? 'Backend online' : 'Backend not reachable'}
          </span>
        </footer>
      </div>
    </div>
  )
}

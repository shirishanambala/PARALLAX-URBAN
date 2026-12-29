import { APP_NAME, STUDY_AREA } from '../config/app'
import { MANAGERS, MANAGER_ORDER } from '../config/managers'
import { Icon } from '../components/ui/Icon'
import { LogoMark } from '../components/ui/LogoMark'
import { Link } from '../router/router'

export default function SelectManager() {
  return (
    <div className="public on-dark">
      <div className="aurora" aria-hidden="true"><i /><i /></div>
      <div className="public-inner">
        <header className="pub-header">
          <Link to="/" className="wordmark"><LogoMark /> {APP_NAME}</Link>
        </header>
        <main className="select-wrap">
          <span className="pill"><Icon name="pin" size={16} /> {STUDY_AREA.name}</span>
          <h1>Choose your manager workspace</h1>
          <p style={{ color: 'var(--slate-300)', maxWidth: 620 }}>Each workspace has its own sign-in and sees only what its role is permitted to see. The chips show honestly what data each one has today.</p>
          <div className="cards">
            {MANAGER_ORDER.map((slug) => {
              const m = MANAGERS[slug]
              return (
                <Link key={slug} to={`/login/${slug}`} className={`mcard mcard-art m-${slug}`} aria-label={`${m.name}: ${m.scope}. ${m.statusChip}.`}>
                  <img className="mart" src={`/${slug}-manager.webp`} alt="" />
                  <span className="mtile" style={{ background: m.accent }}><Icon name={m.icon} size={28} /></span>
                  <span>
                    <h2>{m.name}</h2>
                    <p>{m.scope}</p>
                    <span className="mchip"><i className={m.statusLevel} />{m.statusChip}</span>
                  </span>
                  <Icon name="chevron" size={22} className="go" />
                </Link>
              )
            })}
          </div>
        </main>
      </div>
    </div>
  )
}

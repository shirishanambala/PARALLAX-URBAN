import { useAuth } from '../auth/AuthContext'
import { MANAGERS, managerFromRole } from '../config/managers'
import { Button } from '../components/ui/kit'
import { Link } from '../router/router'

export default function Forbidden() {
  const { manager, logout } = useAuth()
  const own = manager ? managerFromRole(manager.role) : null
  return (
    <div className="public on-dark" style={{ display: 'grid', placeItems: 'center', minHeight: '100vh' }}>
      <div style={{ textAlign: 'center', position: 'relative', padding: 24, maxWidth: 520 }}>
        <h1>This workspace belongs to another role</h1>
        <p style={{ color: 'var(--slate-300)' }}>Your account can only open its own manager dashboard. Access is checked on the server, not just in this page.</p>
        <div className="row" style={{ justifyContent: 'center' }}>
          {own && <Link to={`/dashboard/${own}/overview`} className="btn btn-primary">Open {MANAGERS[own].name}</Link>}
          <Button variant="secondary" onClick={() => void logout()}>Sign out</Button>
        </div>
      </div>
    </div>
  )
}

import { Link } from '../router/router'

export default function NotFound() {
  return (
    <div className="public on-dark" style={{ display: 'grid', placeItems: 'center', minHeight: '100vh' }}>
      <div style={{ textAlign: 'center', position: 'relative', padding: 24 }}>
        <h1>Page not found</h1>
        <p style={{ color: 'var(--slate-300)' }}>The address you opened does not exist in PARALLAX-URBAN.</p>
        <Link to="/" className="btn btn-primary">Back to the start</Link>
      </div>
    </div>
  )
}

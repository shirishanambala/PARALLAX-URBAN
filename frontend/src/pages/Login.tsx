import { useEffect, useState } from 'react'
import type { FormEvent } from 'react'
import { ApiError } from '../api/http'
import { useAuth } from '../auth/AuthContext'
import { APP_NAME, CROSS_ORIGIN_API } from '../config/app'
import { MANAGERS, MANAGER_ORDER, isManagerSlug } from '../config/managers'
import { Button, Field, Notice } from '../components/ui/kit'
import { Icon } from '../components/ui/Icon'
import { LogoMark } from '../components/ui/LogoMark'
import { Link, Redirect, navigate, useLocation, useParams } from '../router/router'
import NotFound from './NotFound'
import LensScene, { LENS } from './LensScene'

export default function Login() {
  const { manager: raw } = useParams()
  const slug = isManagerSlug(raw) ? raw : null
  const auth = useAuth()
  const { search } = useLocation()
  const [managerId, setManagerId] = useState('')
  const [password, setPassword] = useState('')
  const [show, setShow] = useState(false)
  const [busy, setBusy] = useState(false)
  const [error, setError] = useState<{ message: string; locked: boolean } | null>(null)

  // switching manager must never carry typed credentials across
  useEffect(() => { setManagerId(''); setPassword(''); setShow(false); setError(null) }, [slug])

  if (!slug) return <NotFound />
  const def = MANAGERS[slug]

  if (auth.status === 'authenticated' && auth.manager) {
    if (auth.manager.manager === slug) return <Redirect to={`/dashboard/${slug}/overview`} />
  }

  async function submit(event: FormEvent) {
    event.preventDefault()
    if (!slug) return
    setError(null)
    if (!managerId.trim() || !password) {
      setError({ message: 'Enter your Manager ID and password.', locked: false })
      return
    }
    setBusy(true)
    try {
      await auth.login(slug, managerId.trim(), password)
      const next = new URLSearchParams(search).get('next')
      const safe = next && next.startsWith(`/dashboard/${slug}/`) && !next.includes('//') ? next : `/dashboard/${slug}/overview`
      navigate(safe, { replace: true })
    } catch (e) {
      setPassword('')
      if (e instanceof ApiError) setError({ message: e.message, locked: e.status === 429 })
      else setError({ message: 'Sign-in failed. Please try again.', locked: false })
    } finally {
      setBusy(false)
    }
  }

  const other = auth.status === 'authenticated' && auth.manager && auth.manager.manager !== slug ? auth.manager : null

  return (
    <div className={`login lx m-${slug} ${LENS[slug].side}`}>
      <LensScene key={slug} slug={slug} />
      <header className="lx-head">
        <Link to="/" className="wordmark"><LogoMark /> {APP_NAME}</Link>
      </header>
      <main className="lx-panel">
        <div className="login-card">
          <span className="role-chip"><i style={{ background: def.accent }} />Signing in as {def.name}</span>
          <h1>{def.name}</h1>
          <p className="lx-blurb">{def.loginBlurb}</p>
          <h2>Sign in</h2>
          <p className="muted">Accounts are issued by the project administrator. There is no self-registration.</p>
          {CROSS_ORIGIN_API && <Notice tone="error" title="Configuration problem.">VITE_API_BASE_URL points to a different origin, so the browser will not keep your session. Leave it empty and use the Vite proxy (see frontend/env.example).</Notice>}
          {auth.notice && <Notice tone="warn">{auth.notice}</Notice>}
          {other && <Notice>You are signed in as {other.display_name}. Signing in here replaces that session.</Notice>}
          <form onSubmit={submit} className="stack" style={{ marginTop: 16 }} noValidate>
            <Field label="Manager ID" htmlFor="manager-id" help={`Example: ${def.idHint}`}>
              <input id="manager-id" className="input" value={managerId} onChange={(e) => setManagerId(e.target.value)} autoComplete="username" autoCapitalize="off" spellCheck={false} maxLength={64} aria-invalid={!!error} />
            </Field>
            <Field label="Password" htmlFor="password">
              <div className="pw-wrap">
                <input id="password" className="input" type={show ? 'text' : 'password'} value={password} onChange={(e) => setPassword(e.target.value)} autoComplete="current-password" maxLength={256} aria-invalid={!!error} />
                <button type="button" className="pw-toggle" onClick={() => setShow((s) => !s)} aria-label={show ? 'Hide password' : 'Show password'} aria-pressed={show}><Icon name={show ? 'eyeoff' : 'eye'} /></button>
              </div>
            </Field>
            {error && <Notice tone={error.locked ? 'warn' : 'error'}>{error.message}</Notice>}
            <Button variant="primary" type="submit" loading={busy} style={{ width: '100%' }}>Sign in</Button>
          </form>
        </div>
      </main>
      <nav className="lx-dock" aria-label="Choose a different manager">
        {MANAGER_ORDER.map((m) => (
          <Link key={m} to={`/login/${m}`} className={`m-${m}`} aria-current={m === slug ? 'page' : undefined}>
            <img src={`/${m}-manager.webp`} alt="" />
            <span>{MANAGERS[m].name.replace(' Manager', '')}</span>
          </Link>
        ))}
        <Link to="/select" className="lx-all">All managers</Link>
      </nav>
    </div>
  )
}

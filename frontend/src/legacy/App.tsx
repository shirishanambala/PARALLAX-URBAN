import { useCallback, useEffect, useState } from 'react'
import { Layout, NAV, type PageId } from './components/Layout'
import Overview from './pages/Overview'
import Weather from './pages/Weather'
import Flood from './pages/Flood'
import Traffic from './pages/Traffic'
import Parking from './pages/Parking'
import Events from './pages/Events'
import Prediction from './pages/Prediction'
import DigitalTwin from './pages/DigitalTwin'
import { Scenario, Risk } from './pages/Planned'

const readHash = (): PageId => {
  const h = window.location.hash.replace('#', '') as PageId
  return NAV.some((n) => n.id === h) ? h : 'overview'
}

export default function App() {
  const [page, setPage] = useState<PageId>(readHash)

  useEffect(() => {
    const onHash = () => setPage(readHash())
    window.addEventListener('hashchange', onHash)
    return () => window.removeEventListener('hashchange', onHash)
  }, [])

  const navigate = useCallback((p: PageId) => {
    window.location.hash = p
    setPage(p)
    window.scrollTo({ top: 0 })
  }, [])

  return (
    <Layout page={page} onNavigate={navigate}>
      {page === 'overview' && <Overview onNavigate={navigate} />}
      {page === 'weather' && <Weather />}
      {page === 'flood' && <Flood />}
      {page === 'traffic' && <Traffic />}
      {page === 'parking' && <Parking />}
      {page === 'events' && <Events />}
      {page === 'prediction' && <Prediction />}
      {page === 'twin' && <DigitalTwin />}
      {page === 'scenario' && <Scenario />}
      {page === 'risk' && <Risk />}
    </Layout>
  )
}

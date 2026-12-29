import { createContext, useCallback, useContext, useMemo, useState } from 'react'
import type { ReactNode } from 'react'
import type { ScenarioResult } from '../api/types'
import { MANAGERS } from '../config/managers'
import type { ManagerDef, ManagerSlug } from '../config/managers'

export interface SavedScenario { id: string; savedAt: string; result: ScenarioResult }

interface DashboardCtx {
  manager: ManagerSlug
  def: ManagerDef
  latest: ScenarioResult | null
  setLatest: (r: ScenarioResult | null) => void
  saved: SavedScenario[]
  saveLatest: () => void
  removeSaved: (id: string) => void
}

const Ctx = createContext<DashboardCtx | null>(null)

export function useDashboard(): DashboardCtx {
  const ctx = useContext(Ctx)
  if (!ctx) throw new Error('useDashboard must be used inside the dashboard shell')
  return ctx
}

/** Scenario runs live only in this browser session (nothing is stored on the server in this version). */
export function DashboardProvider({ manager, children }: { manager: ManagerSlug; children: ReactNode }) {
  const [latest, setLatest] = useState<ScenarioResult | null>(null)
  const [saved, setSaved] = useState<SavedScenario[]>([])
  const saveLatest = useCallback(() => {
    if (!latest) return
    setSaved((list) => (list.some((s) => s.result.generated_at === latest.generated_at) ? list : [...list, { id: `${Date.now()}`, savedAt: new Date().toISOString(), result: latest }]))
  }, [latest])
  const removeSaved = useCallback((id: string) => setSaved((list) => list.filter((s) => s.id !== id)), [])
  const value = useMemo(() => ({ manager, def: MANAGERS[manager], latest, setLatest, saved, saveLatest, removeSaved }), [manager, latest, saved, saveLatest, removeSaved])
  return <Ctx.Provider value={value}>{children}</Ctx.Provider>
}

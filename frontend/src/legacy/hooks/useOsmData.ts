import { useCallback, useEffect, useState } from 'react'
import type { FeatureCollection } from 'geojson'
import { api } from '../api/endpoints'
import { errorMessage } from '../api/client'
import type { OsmLayerName } from '../types/api'

export interface LayerState {
  status: 'loading' | 'ready' | 'error'
  data: FeatureCollection | null
  error: string | null
}

export type OsmState = Record<OsmLayerName, LayerState>

const NAMES: OsmLayerName[] = ['roads', 'buildings', 'points']
const cache: Partial<Record<OsmLayerName, FeatureCollection>> = {}

const layerInit = (name: OsmLayerName): LayerState => {
  const hit = cache[name]
  return hit ? { status: 'ready', data: hit, error: null } : { status: 'loading', data: null, error: null }
}

const initial = (): OsmState => ({
  roads: layerInit('roads'),
  buildings: layerInit('buildings'),
  points: layerInit('points'),
})

function validate(fc: unknown): FeatureCollection {
  const x = fc as Partial<FeatureCollection> | null
  if (!x || x.type !== 'FeatureCollection' || !Array.isArray(x.features)) {
    throw new Error('Response is not a valid GeoJSON FeatureCollection.')
  }
  return x as FeatureCollection
}

/** Loads each OSM layer independently, so one failing file never blanks the map. */
export function useOsmData() {
  const [state, setState] = useState<OsmState>(initial)

  const load = useCallback((names: OsmLayerName[], signal?: AbortSignal) => {
    for (const name of names) {
      if (cache[name]) continue
      setState((s) => ({ ...s, [name]: { status: 'loading', data: null, error: null } }))
      api
        .osmLayer(name, signal)
        .then((res) => {
          const fc = validate(res.data)
          cache[name] = fc
          setState((s) => ({ ...s, [name]: { status: 'ready', data: fc, error: null } }))
        })
        .catch((err: unknown) => {
          if (signal?.aborted) return
          setState((s) => ({ ...s, [name]: { status: 'error', data: null, error: errorMessage(err) } }))
        })
    }
  }, [])

  useEffect(() => {
    const ctrl = new AbortController()
    load(NAMES, ctrl.signal)
    return () => ctrl.abort()
  }, [load])

  const retry = useCallback((name?: OsmLayerName) => load(name ? [name] : NAMES), [load])
  return { state, retry }
}

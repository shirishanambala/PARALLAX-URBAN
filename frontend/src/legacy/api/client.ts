import { API_BASE } from '../config'

export class ApiError extends Error {
  status?: number
  constructor(message: string, status?: number) {
    super(message)
    this.name = 'ApiError'
    this.status = status
  }
}

/** GET a JSON endpoint and turn every failure mode into a readable ApiError. */
export async function getJson<T>(path: string, signal?: AbortSignal): Promise<T> {
  const url = `${API_BASE}${path}`
  let res: Response
  try {
    res = await fetch(url, { signal })
  } catch (err) {
    if (signal?.aborted) throw err
    throw new ApiError(
      `Cannot reach the backend at ${API_BASE}. Check that uvicorn is running and that CORS allows this page's origin (${window.location.origin}).`,
    )
  }

  if (!res.ok) {
    let detail = res.statusText
    try {
      const body = (await res.json()) as { detail?: unknown }
      if (typeof body.detail === 'string') detail = body.detail
    } catch {
      /* body was not JSON */
    }
    throw new ApiError(`${res.status} from ${path}: ${detail}`, res.status)
  }

  try {
    return (await res.json()) as T
  } catch {
    throw new ApiError(`${path} returned a response that is not valid JSON.`, res.status)
  }
}

export function errorMessage(err: unknown): string {
  return err instanceof Error ? err.message : 'Unknown error'
}

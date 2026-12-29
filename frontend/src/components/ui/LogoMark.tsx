import { useId } from 'react'

/** Three offset layers (a parallax stack) filled with the signature gradient. */
export function LogoMark({ size = 34 }: { size?: number }) {
  const id = useId()
  return (
    <svg width={size} height={size} viewBox="0 0 40 40" role="img" aria-label="PARALLAX-URBAN">
      <defs>
        <linearGradient id={id} x1="0" y1="0" x2="1" y2="1">
          <stop offset="0" stopColor="#F39A48" /><stop offset=".34" stopColor="#F08AB8" />
          <stop offset=".68" stopColor="#4B8FE8" /><stop offset="1" stopColor="#75CFF5" />
        </linearGradient>
      </defs>
      <rect x="2" y="20" width="24" height="16" rx="4" fill={`url(#${id})`} opacity=".45" />
      <rect x="8" y="11" width="24" height="16" rx="4" fill={`url(#${id})`} opacity=".75" />
      <rect x="14" y="2" width="24" height="16" rx="4" fill={`url(#${id})`} />
    </svg>
  )
}

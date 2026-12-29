import type { ManagerSlug } from '../config/managers'

/* Coordinates are in city-bg.jpg space (1918 x 1000). */
export const LENS: Record<ManagerSlug, { x: number; y: number; r: number; view: string; side: 'card-right' | 'card-left' }> = {
  weather: { x: 290, y: 230, r: 280, view: '0 0 1400 760', side: 'card-right' },
  flood: { x: 540, y: 620, r: 290, view: '0 240 1300 760', side: 'card-right' },
  traffic: { x: 740, y: 210, r: 290, view: '300 0 1400 800', side: 'card-right' },
  parking: { x: 1620, y: 770, r: 270, view: '518 240 1400 760', side: 'card-left' },
}

function Effect({ slug }: { slug: ManagerSlug }) {
  const { x, y } = LENS[slug]
  if (slug === 'weather') return <g className="fx-rain">{Array.from({ length: 46 }, (_, i) => {
    const px = x - 260 + ((i * 97) % 520), py = y - 200 + ((i * 61) % 340)
    return <line key={i} x1={px} y1={py} x2={px - 7} y2={py + 28} style={{ animationDelay: `${-(i % 9) / 9}s` }} />
  })}</g>
  if (slug === 'flood') return <g className="fx-ripple">{[[x - 90, y + 60], [x + 60, y - 10], [x + 180, y - 70]].map(([cx, cy], i) =>
    <ellipse key={i} cx={cx} cy={cy} rx="56" ry="26" style={{ animationDelay: `${-i}s` }} />)}</g>
  if (slug === 'traffic') return <path className="fx-road" d="M430 75 L560 125 L700 165 L850 208 L1000 262 L1100 310" />
  return <g className="fx-bays">{[[1530, 720], [1605, 752], [1690, 735], [1575, 812], [1660, 830], [1745, 790]].map(([cx, cy], i) =>
    <circle key={i} cx={cx} cy={cy} r="9" style={{ animationDelay: `${-i * 0.4}s` }} />)}</g>
}

function Scene({ slug, view, className }: { slug: ManagerSlug; view: string; className: string }) {
  const { x, y, r } = LENS[slug]
  const id = `${className}-${slug}`
  const city = <image href="/city-bg.jpg" width="1918" height="1000" preserveAspectRatio="none" />
  return (
    <svg className={`lx-scene ${className}`} viewBox={view} preserveAspectRatio="xMidYMid slice" aria-hidden="true">
      <defs>
        <clipPath id={`clip-${id}`}><circle className="lx-grow" cx={x} cy={y} r={r} /></clipPath>
        <linearGradient id={`ring-${id}`} x1="0" y1="0" x2="1" y2="1">
          <stop offset="0" style={{ stopColor: 'var(--a)' }} /><stop offset="1" style={{ stopColor: 'var(--b)' }} />
        </linearGradient>
      </defs>
      <g className="lx-faded">{city}</g>
      <rect width="1918" height="1000" fill="#F7F9FC" opacity=".5" />
      <g clipPath={`url(#clip-${id})`}>{city}<Effect slug={slug} /></g>
      <circle className="lx-grow" cx={x} cy={y} r={r} fill="none" stroke={`url(#ring-${id})`} strokeWidth="12" />
      <circle className="lx-grow" cx={x} cy={y} r={r + 22} fill="none" stroke="#fff" strokeWidth="3" strokeDasharray="3 12" />
    </svg>
  )
}

export default function LensScene({ slug }: { slug: ManagerSlug }) {
  const { x, y } = LENS[slug]
  return (<>
    <Scene slug={slug} view={LENS[slug].view} className="lx-wide" />
    <Scene slug={slug} view={`${x - 330} ${y - 210} 660 420`} className="lx-small" />
  </>)
}

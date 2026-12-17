export function nearestSharedSection(
  locations: readonly { id: string; top: number }[],
  shared: readonly string[],
  threshold = 110,
) {
  return locations.filter(({ id, top }) => top <= threshold && shared.includes(id)).at(-1)?.id
}

export function currentClassicLocation(shared: readonly string[], preferHash: boolean) {
  const markers = [...document.querySelectorAll<HTMLElement>('.vp-doc .classic-location')]
  if (preferHash && window.location.hash) {
    let id = window.location.hash.slice(1)
    try {
      id = decodeURIComponent(id)
    } catch {
      // A malformed fragment still allows reading-position fallback.
    }
    const target = document.getElementById(id)
    const marker = target?.matches('.classic-location')
      ? target
      : target?.querySelector('.classic-location')
    if (marker && shared.includes(marker.id)) return `#${marker.id}`
  }
  const switchBottom =
    document.querySelector('.classic-language-switch')?.getBoundingClientRect().bottom ?? 0
  const active = nearestSharedSection(
    markers.map((marker) => ({ id: marker.id, top: marker.getBoundingClientRect().top })),
    shared,
    Math.max(180, switchBottom + 64),
  )
  return active ? `#${active}` : ''
}

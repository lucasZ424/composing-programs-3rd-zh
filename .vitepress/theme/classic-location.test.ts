import { expect, test } from 'bun:test'
import { nearestSharedSection } from './classic-location'

test('switches from an unmatched reading position to the previous shared subsection', () => {
  const locations = [
    { id: 'section-1-2', top: -900 },
    { id: 'section-1-2-1', top: -300 },
    { id: 'section-1-2-2', top: 88 },
    { id: 'section-1-2-3', top: 560 },
  ]
  expect(nearestSharedSection(locations, ['section-1-2-1', 'section-1-2-3'])).toBe('section-1-2-1')
  expect(nearestSharedSection(locations, ['section-1-2-3'])).toBeUndefined()
})

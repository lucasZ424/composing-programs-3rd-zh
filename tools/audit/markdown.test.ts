import { expect, test } from 'bun:test'
import { scanMarkdown } from './markdown'

test('counts real assets and formulas without scanning example text inside code', () => {
  const page = scanMarkdown(
    [
      '---',
      'source: https://composingprograms.com/3ed/',
      '---',
      '# A section',
      '',
      'Actual prose with $x$ and ![diagram](/img/a.svg).',
      '',
      '$$',
      'x^2',
      '$$',
      '',
      '````text',
      '![pretend](/bad.png) and `$y$`',
      '````',
    ].join('\r\n'),
  )
  expect(page.images.map(({ line, url }) => [line, url])).toEqual([[6, '/img/a.svg']])
  expect(page.math.map(({ kind }) => kind)).toEqual(['inline', 'block'])
  expect(page.code).toHaveLength(1)
  expect(page.content_hash).toBe(
    scanMarkdown(
      [
        '---',
        'source: https://composingprograms.com/3ed/',
        '---',
        '# A section',
        '',
        'Actual prose with $x$ and ![diagram](/img/a.svg).',
        '',
        '$$',
        'x^2',
        '$$',
        '',
        '````text',
        '![pretend](/bad.png) and `$y$`',
        '````',
      ].join('\n'),
    ).content_hash,
  )
})

test('uses the site parameters for Tutor while leaving ordinary Python and Scheme static', () => {
  const page = scanMarkdown(
    [
      '```py tutor step=2 cumulative=false height=480 review=x',
      'print(1)',
      '```',
      '',
      '```python',
      '>>> 2 + 2',
      '```',
      '',
      '```scheme run',
      '(+ 2 2)',
      '```',
      '',
      '```scheme',
      '(+ 2 2)',
      '```',
    ].join('\n'),
  )
  expect(page.code.map((block) => block.interactive)).toEqual([
    'python_tutor',
    null,
    'scheme_run',
    null,
  ])
  expect(page.code[0]).toMatchObject({
    line: 1,
    step: 2,
    cumulative: false,
    height: 480,
    flags: ['tutor', 'step=2', 'cumulative=false', 'height=480', 'review=x'],
  })
  expect(page.code[1].repl).toBe(true)
})

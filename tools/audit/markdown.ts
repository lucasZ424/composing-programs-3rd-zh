import { mkdir, readFile, readdir, writeFile } from 'node:fs/promises'
import { join } from 'node:path'
import { createHash } from 'node:crypto'
import { createMarkdownRenderer } from 'vitepress'
import footnotes from 'markdown-it-footnote'
import config from '../../.vitepress/config'
import { parseTutorFlags } from '../../.vitepress/markdown/pytutor-fence'
import { hashTutorCode } from '../../.vitepress/pytutor/utils'

export const sha = (text: string) => createHash('sha256').update(text).digest('hex')
const md = await createMarkdownRenderer(process.cwd(), {
  ...config.markdown,
  config(renderer) {
    renderer.use(footnotes)
  },
})

export function scanMarkdown(input: string) {
  const text = input.replace(/^\uFEFF/, '').replace(/\r\n?/g, '\n')
  const front = /^---\n([\s\S]*?)\n---(?:\n|$)/.exec(text)
  const meta = front ? (Bun.YAML.parse(front[1]) as Record<string, unknown>) : {}
  const offset = front ? front[0].split('\n').length - 1 : 0
  const tokens = md.parse(text.slice(front?.[0].length ?? 0), {})
  const headings = []
  const prose = []
  const code = []
  const images = []
  const links = []
  const math = []
  const html = []
  let line = offset + 1
  let section = ''
  let paragraph = 0
  for (const [index, token] of tokens.entries()) {
    if (token.map) line = offset + token.map[0] + 1
    if (token.type === 'fence' || token.type === 'code_block') {
      const [language = '', ...flags] = token.info.trim().split(/\s+/)
      const source = token.content.replace(/\n$/, '')
      const python = ['py', 'python', 'python3', 'pycon', 'python-repl'].includes(language)
      const interactive =
        python && ['py', 'python'].includes(language) && flags.includes('tutor')
          ? 'python_tutor'
          : language === 'scheme' && flags.includes('run')
            ? 'scheme_run'
            : null
      code.push({
        line,
        section,
        language: language || 'unlabeled',
        flags,
        interactive,
        repl: (python || !language) && /^\s*>>> /m.test(source),
        code_sha256: sha(source),
        compare_sha256: sha(source.trim().replace(/\s+/g, ' ')),
        ...(interactive === 'python_tutor'
          ? { ...parseTutorFlags(flags, source), trace_key: hashTutorCode(source) }
          : {}),
      })
    }
    if (token.type.startsWith('math_block')) {
      math.push({ line, section, kind: 'block', latex: token.content })
    }
    if (token.type === 'html_block') html.push({ line, section, paragraph, html: token.content })
    if (token.type !== 'inline') continue
    const previous = tokens[index - 1]
    const children = token.children ?? []
    const visible = children
      .filter((child) => child.type === 'text' || child.type === 'code_inline')
      .map((child) => child.content)
      .join('')
    if (previous.type === 'heading_open') {
      section = visible
      headings.push({
        line,
        title: visible,
        id: previous.attrGet('id'),
        level: Number(previous.tag[1]),
      })
    } else if (previous.type === 'paragraph_open') {
      paragraph += 1
      prose.push({
        line,
        section,
        paragraph,
        text: visible,
        language_text: children
          .filter((c) => c.type === 'text')
          .map((c) => c.content)
          .join(' '),
      })
    }
    const at = { line, section, paragraph }
    children.forEach((child, i) => {
      if (child.type === 'image')
        images.push({
          ...at,
          url: child.attrGet('src'),
          alt: child.content,
          presentation: 'markdown_image',
        })
      if (child.type === 'math_inline')
        math.push({ line, section, kind: 'inline', latex: child.content })
      if (child.type === 'html_inline') html.push({ ...at, html: child.content })
      if (child.type === 'link_open') {
        const end = children.findIndex((c, j) => j > i && c.type === 'link_close')
        const title = children
          .slice(i + 1, end)
          .map((c) => c.content)
          .join('')
        links.push({ ...at, url: child.attrGet('href'), title, presentation: 'hyperlink' })
      }
    })
  }
  return { meta, content_hash: sha(text), headings, prose, code, images, links, math, html }
}

async function pages(directory: string): Promise<string[]> {
  const entries = await readdir(directory, { withFileTypes: true })
  const files: string[] = []
  for (const entry of entries) {
    const path = directory + '/' + entry.name
    if (entry.isDirectory() && !['docs/public', 'docs/en', 'docs/appendices'].includes(path)) {
      files.push(...(await pages(path)))
    } else if (entry.isFile() && path.endsWith('.md')) files.push(path)
  }
  return files.sort()
}

if (import.meta.main) {
  const cache = process.argv[2]
  await mkdir(cache, { recursive: true })
  const version = sha(
    (
      await Promise.all(
        [
          'tools/audit/markdown.ts',
          'bun.lock',
          '.vitepress/config.ts',
          '.vitepress/markdown/pytutor-fence.ts',
          '.vitepress/pytutor/utils.ts',
        ].map((path) => readFile(path, 'utf8')),
      )
    ).join('\n'),
  )
  const result = []
  for (const path of await pages('docs')) {
    const bytes = await readFile(path)
    const file = join(cache, sha(path) + '.json')
    const key = version + ':' + createHash('sha256').update(bytes).digest('hex')
    try {
      const cached = JSON.parse(await readFile(file, 'utf8'))
      if (cached.key === key) {
        result.push(cached.page)
        continue
      }
    } catch (error) {
      if (!(error instanceof SyntaxError) && (error as NodeJS.ErrnoException).code !== 'ENOENT')
        throw error
    }
    try {
      const page = { path, ...scanMarkdown(bytes.toString('utf8')) }
      await writeFile(file, JSON.stringify({ key, page }))
      result.push(page)
    } catch (error) {
      result.push({ path, error: String(error) })
    }
  }
  console.log(JSON.stringify(result))
}

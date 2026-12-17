import type { MarkdownRenderer } from 'vitepress'
import { readFileSync } from 'node:fs'
import additions from '../data/classic-additions.json'

const supplementById = new Map(
  Object.values(additions)
    .flat()
    .map((item) => [item.id, item]),
)

export function classicSourcePlugin(md: MarkdownRenderer) {
  const htmlBlock = md.renderer.rules.html_block
  md.renderer.rules.html_block = (tokens, index, options, env, self) => {
    const content = htmlBlock?.(tokens, index, options, env, self) ?? tokens[index].content
    const rendered = !content.includes('classic-source')
      ? content
      : content
          .replace(/<span class="rawlatex">([\s\S]*?)<\/span>/g, (_, escaped: string) => {
            const tex = md.utils.unescapeAll(escaped.replace(/&amp;/g, '&'))
            return md.renderInline(tex, env)
          })
          .replace(
            /\\begin&#123;(align\*|equation\*)}([\s\S]*?)\\end&#123;\1}/g,
            (_, environment: string, escaped: string) => {
              const tex = md.utils.unescapeAll(escaped.replace(/&amp;/g, '&'))
              const body = environment === 'align*' ? `\\begin{aligned}${tex}\\end{aligned}` : tex
              return md.render(`$$\n${body.trim()}\n$$\n`, env)
            },
          )
    if (!rendered.includes('data-classic-addition')) return rendered
    const path = String(env.realPath ?? env.path ?? '').replaceAll('\\', '/')
    const language = /(?:^|\/)en\/(?:\d\/\d+|appendices\/gleam)\.md$/.test(path) ? 'en' : 'zh'
    return rendered.replace(/<div data-classic-addition="([a-z-]+)"><\/div>/g, (_, id: string) => {
      const supplement = supplementById.get(id)
      if (!supplement) throw new Error(`Unknown Classic addition: ${id}`)
      const source = new URL(
        `../../content/classic-additions/${id}.${language}.md`,
        import.meta.url,
      )
      const body = md.render(readFileSync(source, 'utf8'), {
        path: env.path,
        realPath: env.realPath,
        relativePath: env.relativePath,
        cleanUrls: env.cleanUrls,
      })
      const editorial = 'editorial' in supplement && supplement.editorial
      const label =
        language === 'en'
          ? editorial
            ? 'Editorial revision · source'
            : 'Third Edition · source'
          : editorial
            ? '编者补订 · 来源'
            : '第三版增补 · 来源'
      const credit =
        id.endsWith('-todo') || !supplement.source
          ? ''
          : `<p class="classic-addition-source"><a href="${supplement.source}">${label}</a></p>`
      return `<section id="addition-${id}" class="classic-addition classic-location">${credit}${body}</section>`
    })
  }

  const headingOpen = md.renderer.rules.heading_open
  md.renderer.rules.heading_open = (tokens, index, options, env, self) => {
    const original =
      headingOpen?.(tokens, index, options, env, self) ?? self.renderToken(tokens, index, options)
    const path = String(env.realPath ?? env.path ?? '').replaceAll('\\', '/')
    const section = tokens[index + 1]?.content.match(/^(\d+\.\d+(?:\.\d+)?)\s/u)?.[1]
    return /(?:^|\/)classic\/\d\/\d+\.md$/.test(path) && section
      ? original +
          `<span id="section-${section.replaceAll('.', '-')}" class="classic-location"></span>`
      : original
  }
}

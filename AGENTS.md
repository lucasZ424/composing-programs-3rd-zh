# Composing Programs — Extended Edition

This is a personal bilingual computer science learning resource based on the complete Classic Edition (Second Edition), selectively enriched with valuable Third Edition material. The fork may retain its repository name for compatibility. Preserve the existing Third Edition English material as an independent reference. Public deployment, GitHub Pages, and upstream contributions require a separate user decision.

## Session protocol and precedence

- Read [STATUS.md](project-docs/STATUS.md) before any development task. Use the [roadmap](project-docs/04-project-roadmap.md) for scope. Update STATUS.md after phase milestones with decisions, validation, and unresolved issues.
- Read task-relevant files, reuse prior audit evidence, and prefer targeted searches and summaries. Keep progress reports concise. Avoid printing full chapters, large generated files, or repeating whole-repository scans.
- Phase 0.3 governs project direction. Earlier environment, Git, dependencies, tests, audits, tools, and reports remain valid evidence. The Third Edition-first route, complete Third Edition translation, complex translation memory, automatic release tracking, public collaboration, and release-only engineering are superseded. Treat the design proposals in Phase 0.2 as historical and apply the scope in the roadmap.

## Source of truth

1. [Classic Edition English](https://composingprograms.com/pages/) is authoritative for curriculum structure, technical meaning, and teaching progression.
2. The existing Classic Edition Chinese translation is the primary reusable translation and terminology foundation.
3. [Third Edition English](https://composingprograms.com/3ed/) supplies selected new concepts, explanations, modern examples, development practices, and assets.
4. Official CS 61A materials supplement the curriculum when relevant and explicitly selected.
5. Protect human-reviewed content from unintended automatic replacement. Review status protects edits and does not override primary-source technical evidence.

Record conflicting sources and their versions explicitly. Judge educational value against the prerequisites and reader needs. Publication date alone does not establish that a treatment is better.

## Curriculum and integration

Preserve the four Classic chapters, original numbering, prerequisite order, valid explanations and examples, and the complete Scheme, exceptions, interpreters, and Chapter 4 tracks. Avoid restructuring, duplicating adequately taught material, or creating an independent curriculum. Label editorial or supplementary material and explain where it fits.

| Operation  | Use                                                                               |
| ---------- | --------------------------------------------------------------------------------- |
| REPLACE    | Update demonstrably obsolete instructions, development environments, or examples. |
| SUPPLEMENT | Add useful material after its prerequisites are in place.                         |
| APPEND     | Place alternative or standalone material in optional sections or appendices.      |

Record the source edition and section, target location, inclusion rationale, prerequisite analysis, and expected educational benefit for each proposal. Keep a versioned pointer or other recoverable reference to the original. Obtain user review of the integration list before broad textbook edits.

## Translation and teaching assets

- Reuse reliable existing Chinese and translate selected additions and necessary revisions. Follow [TRANSLATION.md](TRANSLATION.md) and [GLOSSARY.md](GLOSSARY.md) as applicable. Preserve definitions, conditions, relationships, technical precision, and useful English terms. Write natural technical Chinese and avoid unsolicited summarization, simplification, or expansion.
- Distinguish source text, translations, and editorial additions. Protect reviewed translations and inspect prose language directly. Keep Markdown semantics, source links, cross-references, and stable chapter and section locations.
- Preserve and validate Python, Python REPL, Scheme, Gleam and SQL, executable code and expected output, equations and notation, Python Tutor parameters and environment diagrams, code screenshots, and PNG/SVG illustrations.
- Inspect code embedded in images and retain the original when automatic conversion cannot preserve accuracy. Keep YouTube IDs, placement, and fallback links. Plan optional embedding with fallback links and prohibit video downloads or redistribution.

## Engineering and Git

- Reuse upstream VitePress, Vue, TypeScript and Bun. Keep changes incremental and reversible. Maintain Windows support, isolate added Python dependencies, and avoid machine-specific paths.
- Use deterministic scripts for deterministic work and AI assistance for semantic judgment. Keep code readable. Introduce frameworks, databases, abstractions, or large dependencies only for a demonstrated need. Paid APIs and external AI services require explicit authorization. Preserve upstream features unless an approved requirement supersedes them.
- Work on the existing `dev/3ed-bilingual` branch. Preserve history and the `origin` and `upstream` remotes. Preserve user edits. Never force-push, discard changes, or include credentials, virtual environments, caches, or unnecessary build output in commits.
- Upstream synchronization, pushes, publication, merges, and pull requests require explicit authorization. Keep upstream contribution workflows optional. `CONTRIBUTING.md` remains a reference for local conventions.

## Quality checks

Run from the repository root with dependencies installed. See the [environment baseline](project-docs/00-environment-baseline.md) for the local Bun executable and the CRLF checkout issue. Record commands actually executed and the outcome of each.

| Check                   | Current command or procedure                                                                                                                                                                                                                                                                                       |
| ----------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Type checking           | `bun run typecheck`                                                                                                                                                                                                                                                                                                |
| Lint                    | `bun run lint`                                                                                                                                                                                                                                                                                                     |
| Formatting              | `bun run format:check` for the repository or `bun run oxfmt --check <changed-files>` for scoped checks. The baseline records the Windows CRLF failure and a passing LF snapshot.                                                                                                                                   |
| Unit tests              | `bun run test`; audit tests use `bun test tools/audit/markdown.test.ts` and `python -B -m unittest discover -s tools/audit`.                                                                                                                                                                                       |
| Production build        | `bun run build`, output in `.vitepress/dist/`.                                                                                                                                                                                                                                                                     |
| Content and asset audit | `python -B tools/audit/audit.py` uses existing caches to write the reports. Build first to verify generated pages and assets; add `--ocr tesseract` if installed. Use `python -B tools/audit/upstream.py --image-headers` only for a task requiring source verification. See [audit tools](tools/audit/README.md). |
| Browser                 | Start `bun run dev` and open the printed URL, normally `http://localhost:5173/`. Check page and section links, code, equations, images, Python Tutor and Scheme interactions as applicable, and console errors and missing resources.                                                                              |

Translation validation, bilingual navigation validation, and integration tests are planned. Report unexecuted checks as unexecuted.

## Licensing and attribution

Keep John DeNero's attribution, SICP author credits, existing translator and contributor credits, copyright notices, resource credits, and relevant content and software licenses. Record the original source and version for personal-use edits and additions. Retain the existing translation notices. The repository identifies existing Classic Chinese text as CC BY-NC-SA 3.0, Third Edition text as CC BY-NC-SA 4.0, and website code under the [MIT license](LICENSE). The Classic English index displays CC BY-SA 3.0 Unported, while its 1.1 body describes noncommercial terms and the fork documents CC BY-NC-SA 3.0. Preserve these notices and flag the discrepancy before importing English text or publishing. [Classic English index](https://composingprograms.com/pages/) · [Classic English 1.1](https://www.composingprograms.com/pages/11-getting-started.html) · [Third Edition notice](https://composingprograms.com/3ed/)

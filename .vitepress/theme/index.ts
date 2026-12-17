import type { Theme } from 'vitepress'
import DefaultTheme from 'vitepress/theme-without-fonts'
import { h } from 'vue'
import '@fontsource-variable/jetbrains-mono'
import './fonts/misans/fonts.css'
import './fonts/alimama-fangyuanti/result.css'
import './styles.css'
import './scheme.css'
import './pytutor.css'
import './classic.css'
import NavActions from './components/NavActions.vue'
import PythonTutorBlock from './components/PythonTutorBlock.vue'
import SchemeRunBlock from './components/SchemeRunBlock.vue'
import SourceLink from './components/SourceLink.vue'
import ClassicLanguageSwitch from './components/ClassicLanguageSwitch.vue'
import ClassicVideo from './components/ClassicVideo.vue'

const theme: Theme = {
  extends: DefaultTheme,
  Layout: () => {
    return h(DefaultTheme.Layout, null, {
      'doc-before': () => [h(ClassicLanguageSwitch), h(SourceLink)],
      'nav-bar-content-after': () => h(NavActions),
    })
  },
  enhanceApp(ctx) {
    DefaultTheme.enhanceApp?.(ctx)
    ctx.app.component('PythonTutorBlock', PythonTutorBlock)
    ctx.app.component('SchemeRunBlock', SchemeRunBlock)
    ctx.app.component('ClassicVideo', ClassicVideo)
  },
}

export default theme

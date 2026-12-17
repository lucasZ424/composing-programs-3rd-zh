<script setup lang="ts">
import { computed, onMounted, onUnmounted, ref, watch } from 'vue'
import { useRoute, useRouter, withBase } from 'vitepress'
import chapters from '../../data/classic-bilingual.json'
import { currentClassicLocation } from '../classic-location'

const route = useRoute()
const router = useRouter()
const preferenceKey = 'cp-classic-language'
const preference = ref<'zh' | 'en'>('zh')
const ready = ref(false)
const path = computed(() => route.path.replace(/\.html$/, '').replace(/\/$/, '') || '/')
const homeEnglish = computed(() => path.value === '/en')
const english = computed(() => homeEnglish.value || path.value.startsWith('/en/'))
const page = computed(() =>
  chapters.find((item) => path.value === item.zh || path.value === item.en),
)
const destination = computed(() =>
  page.value ? (english.value ? page.value.zh : page.value.en) : homeEnglish.value ? '/' : '/en/',
)
const home = computed(() => path.value === '/' || homeEnglish.value)
let userScrollHash: string | undefined

const recordScrollIntent = () => {
  userScrollHash = window.location.hash
}

const recordScrollKey = (event: KeyboardEvent) => {
  if (['ArrowDown', 'ArrowUp', 'PageDown', 'PageUp', 'Home', 'End'].includes(event.key)) {
    recordScrollIntent()
  }
}

watch(
  () => route.path,
  () => {
    userScrollHash = undefined
  },
)

onMounted(() => {
  try {
    if (localStorage.getItem(preferenceKey) === 'en') preference.value = 'en'
  } catch {
    // Explicit links still work when storage is unavailable.
  }
  window.addEventListener('wheel', recordScrollIntent, { passive: true })
  window.addEventListener('touchmove', recordScrollIntent, { passive: true })
  window.addEventListener('keydown', recordScrollKey)
  ready.value = true
})

onUnmounted(() => {
  window.removeEventListener('wheel', recordScrollIntent)
  window.removeEventListener('touchmove', recordScrollIntent)
  window.removeEventListener('keydown', recordScrollKey)
})

function changeLanguage(event: MouseEvent) {
  if (event.metaKey || event.ctrlKey || event.altKey || event.shiftKey) return
  event.preventDefault()
  const language = english.value ? 'zh' : 'en'
  preference.value = language
  try {
    localStorage.setItem(preferenceKey, language)
  } catch {
    // URLs remain authoritative for explicit visits and history.
  }
  const available = page.value?.shared ?? []
  const hash = page.value
    ? currentClassicLocation(available, userScrollHash !== window.location.hash)
    : ''
  void router.go(withBase(destination.value) + hash)
}
</script>

<template>
  <div v-if="page || home" class="classic-language-switch" :data-ready="ready">
    <span>{{ english ? 'Reading in English' : '中文阅读' }}</span>
    <a :href="withBase(destination)" target="_self" @click="changeLanguage">
      {{ english ? '简体中文' : home && preference === 'en' ? 'Continue in English' : 'English' }}
    </a>
  </div>
</template>

<style scoped>
.classic-language-switch {
  position: sticky;
  top: calc(var(--vp-nav-height) + var(--vp-local-nav-height, 0px));
  z-index: 2;
  display: flex;
  flex-wrap: wrap;
  gap: 0.4rem 0.85rem;
  width: fit-content;
  margin: 0 0 0.75rem;
  padding: 0.25rem 0.45rem;
  border: 1px solid var(--vp-c-divider);
  border-radius: 6px;
  background: var(--vp-c-bg);
  font-size: 0.875rem;
  color: var(--vp-c-text-2);
}

a {
  color: var(--vp-c-brand-1);
  font-weight: 600;
}
</style>

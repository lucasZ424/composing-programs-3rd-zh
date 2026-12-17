<script setup lang="ts">
import { computed, ref } from 'vue'
import { useRoute } from 'vitepress'

const props = defineProps<{ videoId: string; title?: string }>()
const route = useRoute()
const english = computed(() => route.path.startsWith('/en/'))
const shown = ref(false)
const valid = computed(() => /^[A-Za-z0-9_-]{11}$/.test(props.videoId))
const label = computed(() => props.title || (english.value ? 'Teaching video' : '教学视频'))
const watchUrl = computed(() => `https://www.youtube.com/watch?v=${props.videoId}`)
const embedUrl = computed(() => `https://www.youtube-nocookie.com/embed/${props.videoId}`)
</script>

<template>
  <div v-if="valid" class="classic-video" :data-video-id="videoId">
    <button type="button" :aria-expanded="shown" @click="shown = !shown">
      {{ shown ? (english ? 'Hide video' : '收起视频') : english ? 'Show video' : '展开视频' }}
    </button>
    <a :href="watchUrl" target="_blank" rel="noopener noreferrer">
      {{ english ? 'Watch on YouTube' : '在 YouTube 打开' }}
    </a>
    <iframe
      v-if="shown"
      :src="embedUrl"
      :title="label"
      allowfullscreen
      referrerpolicy="strict-origin-when-cross-origin"
    />
  </div>
</template>

<style scoped>
.classic-video {
  margin: 1rem 0;
  padding: 0.6rem 0.85rem;
  border: 1px solid var(--vp-c-divider);
  border-radius: 8px;
  font-size: 0.875rem;
}

button {
  margin-inline-end: 1rem;
  font-weight: 600;
  color: var(--vp-c-brand-1);
}

iframe {
  display: block;
  width: 100%;
  aspect-ratio: 16 / 9;
  margin-top: 0.6rem;
  border: 0;
}
</style>

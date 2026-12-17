<script setup lang="ts">
import { computed } from 'vue'
import { useData, useRoute } from 'vitepress'

const { frontmatter } = useData()
const route = useRoute()

const source = computed(() =>
  typeof frontmatter.value.source === 'string' ? frontmatter.value.source : '',
)

const sourceTitle = computed(() =>
  typeof frontmatter.value.sourceTitle === 'string' && frontmatter.value.sourceTitle
    ? frontmatter.value.sourceTitle
    : source.value,
)
</script>

<template>
  <p v-if="source" class="cp-source-link">
    {{ route.path.startsWith('/en/') ? 'Original source: ' : '原文：' }}
    <a :href="source" target="_blank" rel="noreferrer">{{ sourceTitle }}</a>
  </p>
</template>

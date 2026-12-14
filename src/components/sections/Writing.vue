<script setup>
import { onMounted, ref } from 'vue'

const posts = ref([])
const blog = import.meta.env.DEV ? 'https://shiml20.github.io/myblog/' : '/myblog/'
const date = new Intl.DateTimeFormat('en', { month: 'short', year: 'numeric', timeZone: 'UTC' })

onMounted(async () => {
  try {
    const response = await fetch(`${blog}writing.json`)
    if (!response.ok || !response.headers.get('content-type')?.includes('application/json')) return
    const items = await response.json()
    posts.value = items.slice(0, 3).map(item => ({
      ...item, month: date.format(new Date(item.date)),
    }))
  } catch {
    // The blog deploys separately. Keep the direct link available offline.
  }
})
</script>

<template>
  <div class="writing-head">
    <h2>Writing</h2>
    <a :href="blog">All writing ↗</a>
  </div>
  <ul v-if="posts.length">
    <li v-for="post in posts" :key="post.slug">
      <a :href="`${blog}blog/${post.slug}/`" :lang="post.lang">{{ post.title }}</a>
      <time :datetime="post.date">{{ post.month }}</time>
    </li>
  </ul>
  <p v-else>Essays, experiments and notes on AI, attention and how we work.</p>
</template>

<style scoped>
.writing-head, li {
  display: flex;
  gap: 1rem;
  align-items: baseline;
  justify-content: space-between;
}
.writing-head a, time { font-size: var(--text-base); white-space: nowrap; }
li { padding-block: .7rem; border-bottom: 1px solid var(--border-medium); }
li:first-child { padding-top: 0; }
li a { font: 600 1.2rem/1.4 var(--font-serif); color: var(--text-primary); overflow-wrap: anywhere; }
li a:hover { color: var(--primary-color); }
time { color: var(--text-secondary); font-variant-numeric: tabular-nums; }
</style>

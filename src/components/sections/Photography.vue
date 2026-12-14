<script setup>
import { computed, onMounted, ref } from 'vue'
import { photos } from '../../content/photography.js'
import sizes from '../../content/photo-sizes.json'

const root = '/images/photography/'
const props = defineProps({ standalone: Boolean })
const featured = photos.filter(photo => photo.featured).sort((a, b) => a.featured - b.featured)
const expanded = ref(false)
const collapsed = computed(() => !props.standalone && !expanded.value)
const visiblePhotos = computed(() => collapsed.value ? featured : photos)
const viewer = ref(null)
const index = ref(null)
const current = computed(() => photos[index.value])

function openPhoto(i) {
  index.value = i
  viewer.value.showModal()
}

function step(offset) {
  index.value = (index.value + offset + photos.length) % photos.length
}

onMounted(() => {
  if (!props.standalone) return
  const selected = photos.find(photo => location.hash === `#photo-${encodeURIComponent(photo.file)}`)
  if (selected) {
    const target = document.getElementById(`photo-${selected.file}`)
    target.focus({ preventScroll: true })
    target.scrollIntoView({ block: 'center', behavior: 'instant' })
  }
})
</script>

<template>
  <section id="photography" aria-labelledby="photo-title">
    <div v-if="standalone" class="gallery-heading">
      <h1 id="photo-title">Photography</h1>
      <span>{{ photos.length }} photographs</span>
    </div>
    <div v-else class="preview-heading">
      <h2 id="photo-title"><a href="/photography/">Photography</a></h2>
      <a href="/photography/">View all {{ photos.length }} ↗</a>
    </div>
    <div id="photo-list" :class="collapsed ? 'strip' : 'masonry'">
      <component
        :is="standalone ? 'button' : 'a'"
        v-for="(photo, i) in visiblePhotos" :key="photo.file"
        class="print"
        v-bind="standalone
          ? { type: 'button', id: `photo-${photo.file}`, 'aria-haspopup': 'dialog' }
          : { href: `/photography/#photo-${encodeURIComponent(photo.file)}` }"
        :aria-label="`${standalone ? 'Enlarge' : 'View in gallery'}: ${photo.alt} (${i + 1})`"
        @click="standalone && openPhoto(i)"
      >
        <img
          :src="sizes[photo.file] ? `${root}previews/${photo.file}.webp` : root + photo.file"
          :width="sizes[photo.file]?.[0]" :height="sizes[photo.file]?.[1]"
          :alt="photo.alt" loading="lazy" decoding="async"
        />
      </component>
    </div>
    <button
      v-if="!standalone && photos.length > featured.length"
      class="toggle" type="button" aria-controls="photo-list"
      :aria-expanded="expanded" @click="expanded = !expanded"
    >
      {{ expanded ? 'Show less' : 'Show more' }}
      <span aria-hidden="true">{{ expanded ? '↑' : '↓' }}</span>
    </button>
    <dialog
      v-if="standalone"
      ref="viewer" aria-label="Photo viewer" @close="index = null"
      @click.self="viewer.close()"
      @keydown.left.prevent="step(-1)" @keydown.right.prevent="step(1)"
    >
      <button class="close" type="button" aria-label="Close photo" autofocus @click="viewer.close()">×</button>
      <figure v-if="current">
        <img :key="current.file" :src="root + current.file" :alt="current.alt" />
        <figcaption>
          <button type="button" aria-label="Previous photo" @click="step(-1)">←</button>
          <span aria-live="polite">{{ current.caption }} {{ index + 1 }} / {{ photos.length }}</span>
          <button type="button" aria-label="Next photo" @click="step(1)">→</button>
        </figcaption>
      </figure>
    </dialog>
  </section>
</template>

<style scoped>
#photography {
  --gap: clamp(6px, 1vw, 12px);
}

.preview-heading, .gallery-heading {
  display: flex;
  align-items: baseline;
  justify-content: space-between;
  flex-wrap: wrap;
  gap: .5rem;
  font-size: var(--text-base);
  color: var(--text-secondary);
}

.gallery-heading { margin: clamp(1.5rem, 5vw, 3rem) 0 1.5rem; }
h1 { font: 500 clamp(2.2rem, 5vw, 3.5rem)/1.15 var(--font-serif); margin: 0; color: var(--text-primary); }
.preview-heading h2 { font-size: clamp(1.3rem, 3vw, 1.55rem); }
h2 a { color: inherit; }
.preview-heading a:hover, .toggle:hover { text-decoration: underline; text-underline-offset: .2em; }

.strip {
  display: grid;
  grid-template-columns: repeat(4, minmax(0, 1fr));
  gap: var(--gap);
}

.strip .print { margin: 0; }
.strip .print img { aspect-ratio: 1; object-fit: cover; }

.masonry {
  columns: 3;
  column-gap: var(--gap);
}

button {
  cursor: pointer;
  border: 0;
  background: none;
  color: inherit;
  padding: 0;
}

.toggle {
  display: block;
  margin: .5rem auto 0;
  min-height: 44px;
  font: 500 var(--text-base) var(--font-sans);
  color: var(--primary-color);
}

.print {
  display: block;
  width: 100%;
  break-inside: avoid;
  margin-bottom: var(--gap);
  background: var(--bg-surface);
}

button.print { cursor: zoom-in; }
button.print:target { outline: 2px solid var(--primary-color); outline-offset: 2px; }

.print img {
  display: block;
  width: 100%;
  height: auto;
  border-radius: 3px;
}

dialog {
  position: fixed;
  margin: auto;
  padding: 0;
  max-width: 100%;
  max-height: 100%;
  border: 0;
  background: transparent;
  color: var(--bg-primary);
}

dialog::backdrop { background: rgb(16 14 24 / 94%); }
:global(body:has(#photography dialog[open])) { overflow: hidden; }
dialog img {
  display: block;
  max-width: 96vw;
  max-height: calc(100dvh - 8rem);
  margin: auto;
}

dialog button {
  min-width: 48px;
  min-height: 48px;
  font-size: 1.5rem;
}

dialog button:focus-visible { outline: 2px solid currentColor; outline-offset: -4px; }
.close { display: block; margin-left: auto; }
figcaption {
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 1rem;
  text-align: center;
  font-variant-numeric: tabular-nums;
}

@media (max-width: 680px) {
  .masonry { columns: 2; }
}

@media (max-width: 480px) {
  .strip { grid-template-columns: repeat(2, minmax(0, 1fr)); }
  .strip .print img { aspect-ratio: 4 / 3; }
}
</style>

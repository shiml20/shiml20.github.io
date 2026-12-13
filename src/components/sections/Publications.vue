<template>
  <div class="publications-section">
    <h2>Publications</h2>
    <p class="equal-contribution">* equal contribution</p>
    
    <div class="publication-item" v-for="(pub, index) in publications" :key="index">
      <button
        type="button"
        class="pub-image"
        :aria-label="`Enlarge figure: ${pub.title}`"
        aria-haspopup="dialog"
        @click="figure = pub.image"
      >
        <img :src="pub.image" :alt="pub.title" loading="lazy" />
      </button>
      <div class="pub-details">
        <a :href="pub.projectPage" class="pub-title" target="_blank">
          {{ pub.title }}
        </a>
        <p class="pub-authors" v-html="pub.authors"></p>
        <p class="pub-venue"><em>{{ pub.venue }}</em></p>
        <div class="pub-links">
          <a v-for="(link, linkIndex) in pub.links" :key="linkIndex" 
             :href="link.url" target="_blank" class="pub-link">
            {{ link.text }}
          </a>
        </div>
        <p class="pub-description">{{ pub.description }}</p>
      </div>
    </div>
    <el-image-viewer
      v-if="figure"
      :url-list="[figure]"
      teleported
      hide-on-click-modal
      @close="figure = null"
    />
  </div>
</template>

<script setup>
import { ref } from 'vue'
import { publications } from '../../content/publications.js'

const figure = ref(null)
</script>

<style scoped>
.publications-section {
  margin-bottom: 0.5rem;
}

.equal-contribution {
  color: var(--text-secondary);
  margin: -0.4rem 0 1.4rem;
  font-style: italic;
  font-size: var(--text-base);
}

.publication-item {
  display: flex;
  gap: 1.35rem;
  margin: 0;
  padding: 1.35rem 0;
  background: transparent;
  border: none;
  border-top: 1px solid var(--border-medium);
  box-shadow: none;
}

.publication-item:first-of-type {
  border-top: none;
  padding-top: 0.2rem;
}

.pub-image {
  flex: none;
  align-self: center;
  width: min(34%, 280px);
  padding: 0;
  border: 1px solid var(--border-medium);
  border-radius: var(--radius-sm);
  background: white;
  cursor: zoom-in;
  transition: border-color 160ms var(--ease-out);
}

.pub-image:is(:hover, :focus-visible) {
  border-color: var(--primary-color);
}

.pub-image img {
  /* Keep the same frame for panoramic diagrams and near-square figures. */
  display: block;
  width: 100%;
  aspect-ratio: 8 / 5;
  max-height: 200px;
  object-fit: contain;
  padding: 6px;
  border-radius: inherit;
}

.pub-details {
  flex: 1;
  min-width: 0;
}

.pub-title {
  font-family: var(--font-serif);
  font-size: 1.12em;
  font-weight: 650;
  color: var(--text-primary);
  text-decoration: none;
  display: block;
  margin-bottom: 0.35rem;
  line-height: 1.35;
  transition: color 160ms var(--ease-out);
}

.pub-title:hover {
  color: var(--primary-color);
}

.pub-authors {
  color: var(--text-body);
  line-height: 1.55;
  margin-bottom: 0.25rem;
  font-size: var(--text-base);
}

.pub-authors :deep(strong) {
  color: var(--primary-color);
  font-weight: 600;
}

.pub-venue {
  color: var(--text-secondary);
  font-style: italic;
  margin-bottom: 0.55rem;
  font-size: var(--text-base);
}

.pub-links {
  display: flex;
  flex-wrap: wrap;
  gap: 0.45rem;
  margin-bottom: 0.55rem;
}

.pub-link {
  display: inline-flex;
  align-items: center;
  padding: 0.2rem 0.65rem;
  border-radius: 999px;
  border: 1px solid var(--border-medium);
  color: var(--primary-hover);
  background: var(--bg-surface);
  font-size: var(--text-sm);
  font-weight: 550;
  text-decoration: none;
  transition: color 160ms var(--ease-out), border-color 160ms var(--ease-out), background 160ms var(--ease-out);
}

.pub-link:hover {
  color: var(--primary-color);
  border-color: var(--primary-color);
  background: var(--bg-hover);
}

.pub-description {
  color: var(--text-body);
  line-height: 1.65;
  font-size: var(--text-base);
  margin: 0;
}

@media (max-width: 768px) {
  .publication-item {
    flex-direction: column;
    gap: 0.85rem;
  }

  .pub-image {
    width: min(100%, 360px);
  }
}

@media (max-width: 480px) {
  .pub-title {
    font-size: 1.05em;
  }
}
</style>
